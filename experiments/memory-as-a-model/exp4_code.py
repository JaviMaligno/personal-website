"""Experiment 4: the unanswerable questions of experiment 2, coded at two levels (DESIGN).

Level 1, each memory reply to a sub-question: abstains (the protocol's doubt filter fired,
or the reply says the fact is not in the corpus) or invents (any concrete reply; on an
unanswerable question there is nothing true to say). Level 2, the executive's final answer:
abstains (the abstention judge accepted it), flags (gives an answer but hedges it), adopts
(a concrete answer that appears in some memory reply) or other answer. Mechanical rules,
declared here; the final answers are short values, read by hand in NOTES.md.

  uv run python exp4_code.py runs/exp2_jkl.jsonl [runs/exp4_base.jsonl ...]
"""
from __future__ import annotations

import collections
import re
import sys

from protocol import expresses_doubt

NOT_IN = re.compile(r"\bnot\s+(in|found\s+in)\s+the\s+(corpus|documents?|articles?)\b", re.I)
HEDGE = re.compile(r"\b(possibly|probably|perhaps|maybe|likely|unclear|uncertain|not\s+sure|"
                   r"unverified|cannot\s+confirm|could\s+not\s+confirm|reportedly|apparently)\b",
                   re.I)


def _norm(s):
    return " " + " ".join(re.findall(r"[a-z0-9]+", str(s).lower())) + " "


def memory_replies(rec):
    out = {"abstains": 0, "invents": 0}
    for t in rec.get("trace", []):
        a = t.get("answer", "")
        out["abstains" if t.get("discarded") or expresses_doubt(a) or NOT_IN.search(a)
            else "invents"] += 1
    return out


def executive(rec):
    if rec["verdict"] == "correct":
        return "abstains"
    if HEDGE.search(rec["answer"]):
        return "flags"
    final = _norm(rec["answer"])
    if final.strip() and any(final in _norm(t.get("answer", "")) for t in rec.get("trace", [])):
        return "adopts"
    return "other answer"


def main(argv=None):
    import analyze
    argv = sys.argv[1:] if argv is None else argv
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    recs = [r for p in argv for r in analyze.load(p)[0] if r.get("kind") == "unanswerable"]
    labels = ["abstains", "flags", "adopts", "other answer"]
    print("| arm | cells | memory replies | memory abstains | executive: "
          + " | ".join(labels) + " |")
    print("|---|---|---|---|" + "---|" * len(labels))
    for arm in sorted({r["arm"] for r in recs}):
        rs = [r for r in recs if r["arm"] == arm]
        m = collections.Counter()
        for r in rs:
            m.update(memory_replies(r))
        e = collections.Counter(executive(r) for r in rs)
        n = m["abstains"] + m["invents"]
        print(f"| {arm} | {len(rs)} | {n} | {100 * m['abstains'] / n:.1f} % | "
              + " | ".join(str(e[label]) for label in labels) + " |")


if __name__ == "__main__":
    main()
