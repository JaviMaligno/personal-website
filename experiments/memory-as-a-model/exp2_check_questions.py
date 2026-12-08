"""Check the experiment 2 question set against the frozen blog corpus (DESIGN enm. 8-dic).

  uv run python exp2_check_questions.py data/exp2_questions.json

Every quote must be an exact substring of its article (whitespace runs collapsed, since
quotes may span a line break). Each type has its required fields; "unanswerable" questions
list the terms searched, and the script reports any article that contains all of them,
unless "absence_checked" records why the hit does not answer the question.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).parent
BLOG = HERE.parent.parent / "src" / "content" / "blog" / "en"
TYPES = ("single", "multi", "corrected", "unanswerable")


def norm(text):
    return re.sub(r"\s+", " ", text).strip()


def load_corpus():
    return {p.stem: norm(p.read_text(encoding="utf-8")) for p in sorted(BLOG.glob("*.md"))}


def check(items, corpus):
    problems = []
    for i, q in enumerate(items):
        tag = q.get("id", f"#{i}")
        t = q.get("type")
        if t not in TYPES:
            problems.append(f"{tag}: unknown type {t!r}")
            continue
        if not q.get("question") or not q.get("answer"):
            problems.append(f"{tag}: question and answer are required")
        sources = q.get("sources", [])
        if t != "unanswerable" and not sources:
            problems.append(f"{tag}: no sources")
        if t == "multi" and len({s["slug"] for s in sources}) < 2:
            problems.append(f"{tag}: multi needs two or more articles")
        if t == "corrected" and not q.get("old_value"):
            problems.append(f"{tag}: corrected needs old_value")
        for s in sources:
            text = corpus.get(s["slug"])
            if text is None:
                problems.append(f"{tag}: unknown article {s['slug']}")
            elif norm(s["quote"]) not in text:
                problems.append(f"{tag}: quote not found in {s['slug']}: {s['quote'][:60]!r}")
        if t == "unanswerable":
            terms = [x.lower() for x in q.get("searched_terms", [])]
            if not terms:
                problems.append(f"{tag}: unanswerable needs searched_terms")
            hits = [slug for slug, text in corpus.items() if terms and all(x in text.lower() for x in terms)]
            if hits and not q.get("absence_checked"):
                problems.append(f"{tag}: all searched terms appear in {hits[:5]} -- check by hand")
    return problems


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    data = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
    items = data["questions"] if "questions" in data else data["candidates"]
    corpus = load_corpus()
    problems = check(items, corpus)
    counts = {t: sum(q.get("type") == t for q in items) for t in TYPES}
    print(json.dumps({"articles": len(corpus), "questions": len(items), **counts}))
    for p in problems:
        print(p)
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
