"""Experiment 3, step 0: which training facts does the v1 memory actually recall?

L recalls about one trained fact in three (NOTES, overlap of experiment 2), so edits picked
at random would mostly hit facts it never knew, and "gives the old value" could not be told
from "gets it wrong anyway". This asks the memory every short-answer training question
(the same `memory_answer` prompt the protocol uses, greedy) and keeps the pairs whose reply
carries the answer: every number of it, or, for answers without numbers, the whole answer.
The 40 edits of experiment 3 are picked among the recalled pairs.

  python exp3_probe.py --model <path to mem_L/epoch3> --out exp3_probe.jsonl   (Kaggle GPU)
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re

HERE = Path(__file__).parent
from memo_paths import DATA, RUNS  # noqa: E402
MAX_ANSWER_WORDS = 8
NUM = re.compile(r"\d+(?:[.,]\d+)*")


def _norm(s):
    return " " + " ".join(re.findall(r"[a-z0-9]+", str(s).lower())) + " "


def candidate(pair):
    return 0 < len(pair["a"].split()) <= MAX_ANSWER_WORDS


def recalled(answer, reply):
    nums = NUM.findall(answer)
    if nums:
        got = set(NUM.findall(reply))
        return all(n in got for n in nums)
    return _norm(answer) in _norm(reply)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--pairs", type=Path, default=DATA / "exp2_pairs.jsonl")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--batch", type=int, default=64)
    ap.add_argument("--limit", type=int)
    a = ap.parse_args(argv)
    from local_transport import HFGenerator
    from protocol import prompt
    pairs = [json.loads(line) for line in a.pairs.read_text(encoding="utf-8").splitlines()
             if line.strip()]
    todo = [(i, p) for i, p in enumerate(pairs) if candidate(p)][:a.limit]
    print(f"{len(todo)} short-answer pairs of {len(pairs)}", flush=True)
    gen = HFGenerator(a.model)
    hits = 0
    with a.out.open("w", encoding="utf-8") as f:
        for s in range(0, len(todo), a.batch):
            chunk = todo[s:s + a.batch]
            outs = gen([[{"role": "user", "content": prompt("memory_answer", question=p["q"])}]
                        for _, p in chunk], 0, 64)
            for (i, p), (reply, _) in zip(chunk, outs):
                ok = recalled(p["a"], reply)
                hits += ok
                f.write(json.dumps({"i": i, "q": p["q"], "a": p["a"], "reply": reply,
                                    "recalled": ok, "step": p.get("step"),
                                    "slugs": p.get("slugs")}, ensure_ascii=False) + "\n")
            print(f"{s + len(chunk)}/{len(todo)} recalled {hits}", flush=True)


if __name__ == "__main__":
    main()
