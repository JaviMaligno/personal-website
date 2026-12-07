"""Run arms x benchmarks x repetitions over data/sample.json. One JSONL record per
question-arm-rep is appended to runs/; cells already recorded with status ok are skipped.

  uv run python run.py --fake --pilot 5                     # no API calls
  uv run python run.py --pilot 30 --arms A,B,C,E --max-calls 6000
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import time

from arms import API_ARMS, ARMS, run_arm
from benchdata import BENCHES, E_PASSAGE_WORDS, load_corpus, load_questions, load_sample
from judge import judge
from memories import BM25Index
from protocol import Agent, BudgetStop, CallCounter, CallError
from transport import FakeTransport, OpenRouterTransport, load_models

HERE = Path(__file__).parent
MAX_CONSECUTIVE_ERRORS = 5


def cell_key(rec):
    return (rec["bench"], rec["qid"], rec["arm"], rec["rep"], rec["executive_model"],
            rec["judge_model"])


def done_cells(path):
    done = set()
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rec = json.loads(line)
                if rec.get("status") == "ok":
                    done.add(cell_key(rec))
    return done


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--arms", default=",".join(API_ARMS))
    ap.add_argument("--bench", default=",".join(BENCHES))
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--pilot", type=int, default=None, help="first N questions of each bench")
    ap.add_argument("--fake", action="store_true", help="FakeTransport, no API calls")
    ap.add_argument("--max-calls", type=int, default=None, help="stop before exceeding N calls")
    ap.add_argument("--out", default=None)
    ap.add_argument("--models", default=str(HERE / "models.json"))
    args = ap.parse_args(argv)

    arms = [a.strip() for a in args.arms.split(",") if a.strip()]
    benches = [b.strip() for b in args.bench.split(",") if b.strip()]
    for a in arms:
        if a not in ARMS:
            ap.error(f"unknown arm {a}")
        if a not in API_ARMS:
            ap.error(f"arm {a} runs on Kaggle (DESIGN enm. 7-dic), not in this harness")
    out = Path(args.out) if args.out else HERE / "runs" / ("fake.jsonl" if args.fake else "exp1.jsonl")
    out.parent.mkdir(parents=True, exist_ok=True)

    models = load_models(args.models)
    transport = FakeTransport() if args.fake else OpenRouterTransport()
    counter = CallCounter(args.max_calls)
    executive = Agent(transport, models["executive"], counter)
    judge_agent = Agent(transport, models["judge"], counter)
    done = done_cells(out)
    sample = load_sample()
    stats = {"written": 0, "skipped": 0, "errors": 0}
    consecutive_errors = 0

    try:
        for bench in benches:
            qids = sample[bench][: args.pilot] if args.pilot else sample[bench]
            questions = load_questions(bench)
            index = BM25Index(load_corpus(bench)) if "B" in arms else None
            index_e = (BM25Index(load_corpus(bench, passage_words=E_PASSAGE_WORDS))
                       if "E" in arms else None)
            for rep in range(1, args.reps + 1):
                for qid in qids:
                    q = questions[qid]
                    for arm in arms:
                        base = {"bench": bench, "qid": qid, "arm": arm, "rep": rep,
                                "executive_model": models["executive"]["model"],
                                "judge_model": models["judge"]["model"],
                                "transport": "fake" if args.fake else "openrouter"}
                        if cell_key(base) in done:
                            stats["skipped"] += 1
                            continue
                        if hasattr(transport, "reset"):
                            transport.reset()
                        executive.reset()
                        judge_agent.reset()
                        t0 = time.time()
                        try:
                            res = run_arm(arm, q.text, executive,
                                          index_e if arm == "E" else index)
                            verdict, judge_raw = judge(judge_agent, q.text, q.gold, res["answer"])
                            rec = {**base, "status": "ok", "question": q.text, "gold": q.gold,
                                   **res, "verdict": verdict, "judge_raw": judge_raw,
                                   "executive": executive.stats, "executive_calls_by_stage":
                                   executive.by_tag, "judge": judge_agent.stats}
                            consecutive_errors = 0
                        except CallError as exc:
                            rec = {**base, "status": "error", "error": str(exc)[:500],
                                   "executive": executive.stats}
                            stats["errors"] += 1
                            consecutive_errors += 1
                        rec["wall_s"] = round(time.time() - t0, 2)
                        rec["ts"] = time.strftime("%Y-%m-%dT%H:%M:%S")
                        with out.open("a", encoding="utf-8") as f:
                            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                        stats["written"] += 1
                        if rec["status"] == "ok":
                            done.add(cell_key(base))
                        if consecutive_errors >= MAX_CONSECUTIVE_ERRORS:
                            print(f"stopping: {consecutive_errors} consecutive errors; last: {rec['error']}")
                            raise SystemExit(2)
    except BudgetStop as exc:
        print(f"stopped: {exc} (the interrupted cell was not recorded)")
    print(json.dumps({**stats, "calls": counter.n, "out": str(out)}))
    return stats


if __name__ == "__main__":
    main()
