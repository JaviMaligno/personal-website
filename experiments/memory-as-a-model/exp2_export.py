"""Export experiment 2's training set: Q_final = verified (step 3) + entity (step 4) +
cross-document (step 5) pairs, as in MeMo's algorithm 1, from runs/exp2_gen/.

  uv run python exp2_export.py --groups data/exp2_groups.json --out data/exp2_pairs.jsonl

Exact duplicate questions (after collapsing case and whitespace) keep their first answer.
Each line: {"q", "a", "step", "slugs"}.
"""
from __future__ import annotations

import argparse
import collections
import json
from pathlib import Path
import re

HERE = Path(__file__).parent
from memo_paths import DATA, RUNS  # noqa: E402

GEN = RUNS / "exp2_gen"


def norm(q):
    return re.sub(r"\s+", " ", q.lower()).strip()


def collect(groups, ungrouped):
    rows = []
    for slug in [s for g in groups.values() for s in g] + ungrouped:
        ver = json.loads((GEN / slug / "step3_verified.json").read_text(encoding="utf-8"))["pairs"]
        ent = json.loads((GEN / slug / "step4_entities.json").read_text(encoding="utf-8"))
        rows += [{"q": p["q"], "a": p["a"], "step": 3, "slugs": [slug]} for p in ver]
        rows += [{"q": p["q"], "a": p["a"], "step": 4, "slugs": [slug]} for p in ent]
    for name in groups:
        for f in sorted((GEN / "_groups" / name).glob("step5_*.json")):
            rows += [{"q": p["q"], "a": p["a"], "step": 5, "slugs": p.get("slugs", [])}
                     for p in json.loads(f.read_text(encoding="utf-8"))]
    return rows


def dedup(rows):
    seen, out = set(), []
    for r in rows:
        k = norm(r["q"])
        if k and k not in seen and r["a"].strip():
            seen.add(k)
            out.append(r)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--groups", default=str(DATA / "exp2_groups.json"))
    ap.add_argument("--out", default=str(DATA / "exp2_pairs.jsonl"))
    ap.add_argument("--gen", default=None,
                    help="generation folder (default runs/exp2_gen; experiment 3: runs/exp3_gen_v2)")
    args = ap.parse_args(argv)
    if args.gen:
        global GEN
        GEN = Path(args.gen)
    spec = json.loads(Path(args.groups).read_text(encoding="utf-8"))
    rows = collect(spec["groups"], spec.get("ungrouped", []))
    kept = dedup(rows)
    Path(args.out).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in kept),
                              encoding="utf-8")
    by_step = collections.Counter(r["step"] for r in kept)
    print(json.dumps({"collected": len(rows), "kept": len(kept),
                      "by_step": {str(k): v for k, v in sorted(by_step.items())}}))


if __name__ == "__main__":
    main()
