"""Experiment 3: corpus v2 = v1 with the controlled edits of data/exp3_edits.json applied.

Every replacement (and extra replacement) must occur exactly once in its article, so v2 is
deterministic and an edit that no longer matches the article fails loudly.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).parent
from memo_paths import DATA  # noqa: E402

EDITS = DATA / "exp3_edits.json"


def load_edits(path=EDITS):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _replacements(edits):
    for e in edits["edits"]:
        yield from e.get("replacements", [])
        yield from e.get("extra_replacements", []) or []


def edited_slugs(edits):
    """Documents an update touches: the slugs of the replacements, plus, for a corpus with real
    history, the documents new or changed since v1 ("touched_docs")."""
    return {r["slug"] for r in _replacements(edits)} | set(edits.get("touched_docs", []))


def apply_edits(slug, text, edits):
    for r in _replacements(edits):
        if r["slug"] != slug:
            continue
        n = text.count(r["old"])
        if n != 1:
            raise ValueError(f"{slug}: {r['old']!r} occurs {n} times")
        text = text.replace(r["old"], r["new"])
    return text
