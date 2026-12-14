"""Run arms x benchmarks x repetitions over data/sample.json. One JSONL record per
question-arm-rep is appended to runs/; cells already recorded with status ok are skipped.

  uv run python run.py --fake --pilot 5                     # no API calls
  uv run python run.py --pilot 30 --arms A,B,C,E --max-calls 6000 --workers 8
"""
from __future__ import annotations

import argparse
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
import json
from pathlib import Path
import threading
import time

from arms import API_ARMS, ARMS, MEMORY_MODEL_ARMS, PASSAGE_ARMS, SKIP, run_arm
from benchdata import BENCHES, E_PASSAGE_WORDS, load_corpus, load_questions, load_sample
import zlib

from judge import code_update, judge
from memories import BM25Index
from protocol import Agent, BudgetStop, CallCounter, CallError
from transport import FakeTransport, OpenRouterTransport, load_models

HERE = Path(__file__).parent
MAX_CONSECUTIVE_ERRORS = 5


def params_tag(cfg):
    return json.dumps(cfg.get("params", {}), sort_keys=True)


def cell_key(rec):
    return (rec["bench"], rec["qid"], rec["arm"], rec["rep"], rec["executive_model"],
            rec.get("executive_params", "{}"), rec["judge_model"])


def done_cells(path):
    done = set()
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rec = json.loads(line)
                if rec.get("status") == "ok":
                    done.add(cell_key(rec))
    return done


def memory_cfg(models, arm):
    """Experiment 2's trained memories have one entry each (memory_J, memory_K, memory_L);
    experiment 1's D and F share "memory"."""
    return models.get(f"memory_{arm}") or models["memory"]


def run_cell(base, q, index, models, fake, counter):
    """One question-arm-rep. Each cell gets its own transport and agents, so per-question
    accounting is never shared between threads; only the call counter is."""
    transport = FakeTransport() if fake else OpenRouterTransport()
    executive = Agent(transport, models["executive"], counter)
    judge_agent = Agent(transport, models["judge"], counter)
    # The memory model is not an API call against the spending cap: its own counter.
    memory_agent = None
    if base["arm"] in MEMORY_MODEL_ARMS:
        mcfg = memory_cfg(models, base["arm"])
        mtransport = transport
        if mcfg.get("transport") == "local_hf" and not fake:
            from local_transport import shared_local_transport
            mtransport = shared_local_transport(mcfg)
        memory_agent = Agent(mtransport, mcfg, CallCounter())
    t0 = time.time()
    try:
        res = run_arm(base["arm"], q.text, executive, index, memory_agent)
        verdict, judge_raw = judge(judge_agent, q.text, q.gold, res["answer"],
                                   unanswerable=q.kind == "unanswerable")
        rec = {**base, "status": "ok", "question": q.text, "gold": q.gold, "kind": q.kind, **res,
               "verdict": verdict, "judge_raw": judge_raw, "executive": executive.stats,
               "executive_calls_by_stage": executive.by_tag, "judge": judge_agent.stats}
        if q.alt:  # experiment 3: new value, old value, both, abstain or other (blind order)
            seed = zlib.crc32(f"{base['qid']}|{base['arm']}|{base['rep']}".encode())
            code, code_raw = code_update(judge_agent, q.text, q.gold, q.alt, res["answer"], seed)
            rec.update({"alt": q.alt, "update_code": code, "update_raw": code_raw,
                        "judge": judge_agent.stats})
        if memory_agent:
            rec["memory_model"] = {**memory_agent.stats, "model": mcfg["model"]}
    except CallError as exc:
        rec = {**base, "status": "error", "error": str(exc)[:500], "executive": executive.stats}
    rec["wall_s"] = round(time.time() - t0, 2)
    rec["ts"] = time.strftime("%Y-%m-%dT%H:%M:%S")
    return rec


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--arms", default=",".join(API_ARMS))
    ap.add_argument("--bench", default=",".join(BENCHES))
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--pilot", type=int, default=None, help="first N questions of each bench")
    ap.add_argument("--fake", action="store_true", help="FakeTransport, no API calls")
    ap.add_argument("--max-calls", type=int, default=None, help="stop before exceeding N calls")
    ap.add_argument("--workers", type=int, default=1, help="cells run in parallel")
    ap.add_argument("--out", default=None)
    ap.add_argument("--models", default=str(HERE / "models.json"))
    args = ap.parse_args(argv)

    models = load_models(args.models)
    arms = [a.strip() for a in args.arms.split(",") if a.strip()]
    benches = [b.strip() for b in args.bench.split(",") if b.strip()]
    for a in arms:
        if a not in ARMS:
            ap.error(f"unknown arm {a}")
        if a in MEMORY_MODEL_ARMS and "memory" not in models and f"memory_{a}" not in models:
            ap.error(f"arm {a} needs a memory model: run it on Kaggle with models_kaggle.json")
    out = Path(args.out) if args.out else HERE / "runs" / ("fake.jsonl" if args.fake else "exp1.jsonl")
    out.parent.mkdir(parents=True, exist_ok=True)

    counter = CallCounter(args.max_calls)
    done = done_cells(out)
    sample = load_sample()
    stats = {"written": 0, "skipped": 0, "errors": 0}

    tasks = []  # (base, question, index) in bench, rep, question, arm order
    for bench in benches:
        questions = load_questions(bench)
        order = sample.get(bench) or list(questions)  # the blog runs all 80 questions
        qids = order[: args.pilot] if args.pilot else order
        index = BM25Index(load_corpus(bench)) if "B" in arms else None
        index_p = (BM25Index(load_corpus(bench, passage_words=E_PASSAGE_WORDS))
                   if any(a in arms for a in PASSAGE_ARMS) else None)
        # experiment 3, arm N: an archive that adds v2 and keeps v1
        index_n = (BM25Index(load_corpus("exp3_v1v2", passage_words=E_PASSAGE_WORDS))
                   if bench == "exp3" and "N" in arms else None)
        for rep in range(1, args.reps + 1):
            for qid in qids:
                for arm in arms:
                    if (bench, arm) in SKIP:
                        continue
                    base = {"bench": bench, "qid": qid, "arm": arm, "rep": rep,
                            "executive_model": models["executive"]["model"],
                            "executive_params": params_tag(models["executive"]),
                            "judge_model": models["judge"]["model"],
                            "transport": "fake" if args.fake else "openrouter"}
                    if cell_key(base) in done:
                        stats["skipped"] += 1
                        continue
                    idx = index_n if arm == "N" else index_p if arm in PASSAGE_ARMS else index
                    tasks.append((base, questions[qid], idx))

    lock, stop = threading.Lock(), threading.Event()
    consecutive_errors = 0
    stop_reason = None

    def record(rec):
        nonlocal consecutive_errors, stop_reason
        with lock:
            with out.open("a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            stats["written"] += 1
            if rec["status"] == "ok":
                consecutive_errors = 0
            else:
                stats["errors"] += 1
                consecutive_errors += 1
                if consecutive_errors >= MAX_CONSECUTIVE_ERRORS:
                    stop_reason = f"{consecutive_errors} consecutive errors; last: {rec['error']}"
                    stop.set()

    def work(task):
        if stop.is_set():
            return
        try:
            record(run_cell(*task, models, args.fake, counter))
        except BudgetStop as exc:  # the interrupted cell is not recorded
            nonlocal stop_reason
            with lock:
                stop_reason = stop_reason or f"stopped: {exc}"
            stop.set()

    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        pending, it = set(), iter(tasks)
        for task in it:  # keep at most 2 x workers queued so a stop takes effect quickly
            pending.add(pool.submit(work, task))
            if len(pending) >= 2 * max(1, args.workers):
                finished, pending = wait(pending, return_when=FIRST_COMPLETED)
                for fut in finished:
                    fut.result()
            if stop.is_set():
                break
        for fut in pending:
            fut.result()

    if stop_reason:
        print(stop_reason)
    print(json.dumps({**stats, "calls": counter.n, "out": str(out)}))
    if stop_reason and "consecutive errors" in stop_reason:
        raise SystemExit(2)
    return stats


if __name__ == "__main__":
    main()
