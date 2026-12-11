"""Experiment 3: what each update arm answers about the edited facts, and what it breaks.

For the direct and derived questions of the kept edits (data/exp3_kept.json): the share of
cells coded new value / old value / both / abstain / other (judge_update, blind to which value
is new). For the controls (facts no edit touches): accuracy.

  uv run python exp3_analyze.py runs/exp3_eval.jsonl
"""
from __future__ import annotations

import collections
import json
from pathlib import Path
import sys

HERE = Path(__file__).parent
from memo_paths import DATA, RUNS  # noqa: E402
CODES = ["new", "old", "both", "idk", "other", "unparsed"]


def shares(recs, kept):
    cells = collections.defaultdict(collections.Counter)
    for r in recs:
        if r["kind"] in ("direct", "derived") and r["qid"][:-1] in kept:
            cells[(r["arm"], r["kind"])][r.get("update_code", "unparsed")] += 1
    out = {}
    for key, c in cells.items():
        n = sum(c.values())
        out[key] = {**{k: 100 * c[k] / n for k in CODES}, "n": n}
    return out


def control_accuracy(recs):
    cells = collections.defaultdict(list)
    for r in recs:
        if r["kind"] == "control":
            cells[r["arm"]].append(r["verdict"] == "correct")
    return {a: (100 * sum(v) / len(v), len(v)) for a, v in cells.items()}


def main(argv=None):
    import analyze
    argv = sys.argv[1:] if argv is None else argv
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    recs, n_err = analyze.load(argv[0] if argv else RUNS / "exp3_eval.jsonl")
    kept = set(json.loads((DATA / "exp3_kept.json").read_text(encoding="utf-8"))["kept"])
    edits = {e["id"] for e in json.loads((DATA / "exp3_edits.json").read_text(
        encoding="utf-8"))["edits"]}
    print(f"{len(recs)} ok cells, {n_err} non-ok; {len(kept)} kept edits of {len(edits)}\n")
    for title, ids in (("kept edits", kept), ("the other edits", edits - kept)):
        t = shares(recs, ids)
        print(f"Edited facts, {title} (% of cells):")
        print("| arm | question | n | " + " | ".join(CODES) + " |")
        print("|---|---|---|" + "---|" * len(CODES))
        for (arm, kind), row in sorted(t.items()):
            print(f"| {arm} | {kind} | {row['n']} | "
                  + " | ".join(f"{row[k]:.1f}" for k in CODES) + " |")
        print()
    print("Controls, facts no edit touches (% correct, cells):")
    for arm, (acc, n) in sorted(control_accuracy(recs).items()):
        print(f"| {arm} | {acc:.1f} | {n} |")


if __name__ == "__main__":
    main()
