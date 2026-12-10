"""Accuracy per arm and benchmark (mean of reps +- std across reps), executive calls and
tokens per question, memory "I don't know" fraction, answers without memory, and the
calibration gate of DESIGN.md (enm. 7-dic).

  uv run python analyze.py [runs/exp1.jsonl]
"""
from __future__ import annotations

import collections
import json
from pathlib import Path
import statistics
import sys

HERE = Path(__file__).parent
# Published Gemini-3-Flash figures: closed book (table 13) and BM25 one pass (table 2).
PUBLISHED = {("musique", "A"): 41.80, ("musique", "B"): 23.20,
             ("narrativeqa", "A"): 26.62, ("narrativeqa", "B"): 14.33}
TOLERANCE = {"musique": 6.0, "narrativeqa": 5.0}
GATE_MIN_QUESTIONS = 100


def load(path):
    recs = [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines()
            if line.strip()]
    ok = {}
    for r in recs:  # last ok record per cell wins
        if r.get("status") == "ok":
            ok[(r["bench"], r["qid"], r["arm"], r["rep"], r["executive_model"])] = r
    return list(ok.values()), sum(r.get("status") != "ok" for r in recs)


def mean(xs):
    return statistics.fmean(xs) if xs else float("nan")


def summarize(recs):
    groups = collections.defaultdict(list)
    for r in recs:
        groups[(r["bench"], r["arm"])].append(r)
    rows = []
    for (bench, arm), rs in sorted(groups.items()):
        by_rep = collections.defaultdict(list)
        for r in rs:
            by_rep[r["rep"]].append(r["verdict"] == "correct")
        accs = [100 * mean(v) for _, v in sorted(by_rep.items())]
        mq = sum(r["memory_queries"] for r in rs)
        rows.append({
            "bench": bench, "arm": arm, "questions": len({r["qid"] for r in rs}),
            "reps": len(by_rep), "acc_mean": mean(accs),
            "acc_std": statistics.stdev(accs) if len(accs) > 1 else 0.0,
            "acc_by_rep": accs,
            "exec_calls": mean([r["executive"]["calls"] for r in rs]),
            "exec_tokens": mean([r["executive"]["total_tokens"] for r in rs]),
            "exec_prompt_tokens": mean([r["executive"]["prompt_tokens"] for r in rs]),
            "exec_completion_tokens": mean([r["executive"]["completion_tokens"] for r in rs]),
            "judge_tokens": mean([r["judge"]["total_tokens"] for r in rs]),
            "memory_queries": mean([r["memory_queries"] for r in rs]),
            "idk_fraction": (sum(r["memory_idk"] for r in rs) / mq) if mq else None,
            "no_memory_fraction": mean([bool(r.get("answered_without_memory")) for r in rs]),
            "unparsed_verdicts": sum(r["verdict"] == "unparsed" for r in rs),
            "parse_errors": sum(r.get("parse_errors", 0) for r in rs),
            "providers": sorted({p for r in rs for p in r["executive"].get("providers", [])}),
        })
    return rows


KINDS = ["single", "multi", "corrected", "unanswerable"]


def by_kind(recs):
    """{(bench, arm): {kind: (accuracy %, cells)}} for the records that carry a question kind
    (experiment 2's blog questions); pooled over reps."""
    cells = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in recs:
        if r.get("kind"):
            cells[(r["bench"], r["arm"])][r["kind"]].append(r["verdict"] == "correct")
    return {g: {k: (100 * mean(v), len(v)) for k, v in kinds.items()}
            for g, kinds in cells.items()}


def gate(rows):
    out = []
    for row in rows:
        pub = PUBLISHED.get((row["bench"], row["arm"]))
        if pub is None:
            continue
        tol = TOLERANCE[row["bench"]]
        diff = row["acc_mean"] - pub
        if row["questions"] < GATE_MIN_QUESTIONS:
            status = f"not applied (n={row['questions']} < {GATE_MIN_QUESTIONS})"
        else:
            status = "PASS" if abs(diff) <= tol else "FAIL"
        out.append({"bench": row["bench"], "arm": row["arm"], "ours": row["acc_mean"],
                    "published": pub, "diff": diff, "tolerance": tol, "status": status})
    return out


def fmt(x, nd=1):
    return "-" if x is None or x != x else f"{x:.{nd}f}"


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    path = Path(argv[0]) if argv else HERE / "runs" / "exp1.jsonl"
    recs, n_err = load(path)
    rows = summarize(recs)
    print(f"{path}: {len(recs)} ok records, {n_err} non-ok lines\n")
    print("| bench | arm | n | reps | acc (mean ± std) | exec calls/q | exec tokens/q "
          "(prompt / completion) | judge tok/q | mem queries/q | idk frac | no-memory frac |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        print(f"| {r['bench']} | {r['arm']} | {r['questions']} | {r['reps']} | "
              f"{fmt(r['acc_mean'])} ± {fmt(r['acc_std'])} | {fmt(r['exec_calls'])} | "
              f"{fmt(r['exec_tokens'], 0)} ({fmt(r['exec_prompt_tokens'], 0)} / "
              f"{fmt(r['exec_completion_tokens'], 0)}) | {fmt(r['judge_tokens'], 0)} | "
              f"{fmt(r['memory_queries'])} | {fmt(r['idk_fraction'], 2)} | "
              f"{fmt(r['no_memory_fraction'], 2)} |")
    kinds = by_kind(recs)
    if kinds:
        print("\nAccuracy by question kind (% correct, pooled over reps; cells):")
        cols = [k for k in KINDS if any(k in ks for ks in kinds.values())]
        cols += sorted({k for ks in kinds.values() for k in ks} - set(cols))
        print("| bench | arm | " + " | ".join(cols) + " |")
        print("|---|---|" + "---|" * len(cols))
        for (bench, arm), ks in sorted(kinds.items()):
            print(f"| {bench} | {arm} | " + " | ".join(
                f"{ks[k][0]:.1f} ({ks[k][1]})" if k in ks else "-" for k in cols) + " |")
    print("\nCalibration gate (A, B vs published; mean of reps):")
    print("| bench | arm | ours | published | diff | tol | status |")
    print("|---|---|---|---|---|---|---|")
    for g in gate(rows):
        print(f"| {g['bench']} | {g['arm']} | {fmt(g['ours'])} | {g['published']:.2f} | "
              f"{g['diff']:+.1f} | ±{g['tolerance']:.0f} | {g['status']} |")
    issues = [(r["bench"], r["arm"], r["unparsed_verdicts"], r["parse_errors"]) for r in rows
              if r["unparsed_verdicts"] or r["parse_errors"]]
    if issues:
        print("\nParsing issues (bench, arm, unparsed verdicts, executive parse errors):", issues)
    return rows


if __name__ == "__main__":
    main()
