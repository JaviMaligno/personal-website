"""How close each eval question is to the training pairs of the memories (experiment 2).

Replaces the marked/unmarked control of the design: for every question of
data/exp2_questions.json, the nearest training question of data/exp2_pairs.jsonl by TF-IDF
cosine over content words, and whether the gold answer appears in the answers of the k
nearest pairs (or of any pair). Then the accuracy of each arm of a run split by those two
measures, to see whether the memories answer what they were trained on and nothing else.

  uv run python exp2_overlap.py runs/exp2_jkl.jsonl [--k 5]
"""
from __future__ import annotations

import argparse
import collections
import json
import math
from pathlib import Path
import re
import sys

HERE = Path(__file__).parent
from memo_paths import DATA, RUNS  # noqa: E402
STOPWORDS = set("""
a an the of in on at to for from by with about into over after before and or but not no
is are was were be been being has have had do does did done it its this that these those
there their they them he his she her we our you your i me my what which who whom whose
when where why how many much than then so as if per each any all some one ones
""".split())


def tokens(text):
    return [t for t in re.findall(r"[a-z0-9]+", text.lower()) if t not in STOPWORDS]


class Index:
    """TF-IDF vectors (smoothed idf, unit length) of the training questions."""

    def __init__(self, pairs):
        docs = [collections.Counter(tokens(p["q"])) for p in pairs]
        df = collections.Counter(t for d in docs for t in d)
        n = len(docs)
        self.idf = {t: math.log((1 + n) / (1 + c)) + 1 for t, c in df.items()}
        self.vecs = [self._unit(d) for d in docs]
        self.postings = collections.defaultdict(list)
        for i, v in enumerate(self.vecs):
            for t in v:
                self.postings[t].append(i)

    def _unit(self, counts):
        v = {t: c * self.idf[t] for t, c in counts.items() if t in self.idf}
        norm = math.sqrt(sum(x * x for x in v.values()))
        return {t: x / norm for t, x in v.items()} if norm else {}

    def nearest(self, text, k=5):
        q = self._unit(collections.Counter(tokens(text)))
        scores = collections.defaultdict(float)
        for t, w in q.items():
            for i in self.postings[t]:
                scores[i] += w * self.vecs[i][t]
        ranked = sorted(scores.items(), key=lambda x: (-x[1], x[0]))[:k]
        return ranked or [(0, 0.0)]


def _norm(s):
    return " " + " ".join(re.findall(r"[a-z0-9]+", str(s).lower())) + " "


def gold_in(golds, answers):
    """Some gold string appears in some answer as whole words (case and punctuation aside)."""
    gs = [_norm(g) for g in golds if g and _norm(g).strip()]
    return any(g in _norm(a) for g in gs for a in answers)


def overlap(questions, pairs, k=5):
    index = Index(pairs)
    rows = {}
    for q in questions:
        hits = index.nearest(q["question"], k)
        # an unanswerable question's "answer" describes the abstention, not a gold string
        golds = ([q["answer"], *q.get("aliases", [])]
                 if q.get("answer") and q["type"] != "unanswerable" else [])
        rows[q["id"]] = {
            "kind": q["type"], "sim": round(hits[0][1], 3), "nearest": hits[0][0],
            "nearest_q": pairs[hits[0][0]]["q"],
            "gold_in_top": gold_in(golds, [pairs[i]["a"] for i, _ in hits]) if golds else None,
            "gold_anywhere": gold_in(golds, [p["a"] for p in pairs]) if golds else None,
        }
    return rows


def accuracy_by(recs, rows, key):
    """{(arm, key(row)): (accuracy %, cells)} over the ok records of a run."""
    cells = collections.defaultdict(list)
    for r in recs:
        cells[(r["arm"], key(rows[r["qid"]]))].append(r["verdict"] == "correct")
    return {k: (100 * sum(v) / len(v), len(v)) for k, v in cells.items()}


def _sim_bin(row):
    return "≥ 0.6" if row["sim"] >= 0.6 else "0.4–0.6" if row["sim"] >= 0.4 else "< 0.4"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("run", type=Path)
    ap.add_argument("--k", type=int, default=5)
    ap.add_argument("--questions", type=Path, default=DATA / "exp2_questions.json")
    ap.add_argument("--pairs", type=Path, default=DATA / "exp2_pairs.jsonl")
    ap.add_argument("--out", type=Path, help="write the per-question rows as JSON")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    questions = json.loads(a.questions.read_text(encoding="utf-8"))["questions"]
    pairs = [json.loads(line) for line in a.pairs.read_text(encoding="utf-8").splitlines()
             if line.strip()]
    rows = overlap(questions, pairs, a.k)
    if a.out:
        a.out.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    import analyze
    recs, _ = analyze.load(a.run)
    recs = [r for r in recs if r["qid"] in rows]
    arms = sorted({r["arm"] for r in recs})

    answerable = [r for r in rows.values() if r["gold_in_top"] is not None]
    sims = sorted(r["sim"] for r in rows.values())
    print(f"{len(rows)} questions, {len(pairs)} training pairs, k={a.k}")
    print(f"nearest-question cosine: median {sims[len(sims) // 2]:.2f}, "
          f"min {sims[0]:.2f}, max {sims[-1]:.2f}")
    print(f"answerable questions with the gold answer among the {a.k} nearest pairs: "
          f"{sum(r['gold_in_top'] for r in answerable)}/{len(answerable)}; "
          f"in some pair: {sum(r['gold_anywhere'] for r in answerable)}/{len(answerable)}\n")

    def table(title, key, order):
        acc = accuracy_by(recs, rows, key)
        print(f"Accuracy by {title} (% correct, cells):")
        print("| arm | " + " | ".join(str(o) for o in order) + " |")
        print("|---|" + "---|" * len(order))
        for arm in arms:
            cells = [acc.get((arm, o)) for o in order]
            print(f"| {arm} | " + " | ".join(f"{c[0]:.1f} ({c[1]})" if c else "-"
                                             for c in cells) + " |")
        print()

    table(f"gold answer among the {a.k} nearest pairs (answerable questions)",
          lambda r: r["gold_in_top"], [True, False])
    table("cosine to the nearest training question", _sim_bin, ["≥ 0.6", "0.4–0.6", "< 0.4"])
    return rows


if __name__ == "__main__":
    main()
