"""Where the experiments 2-4 read their corpus and data and write their runs.

Defaults: the blog (frozen copy in the site's content folder), data/ and runs/ next to this file.
A replica on a private corpus sets MEMO_CORPUS (a folder of .md files, one per document),
MEMO_DATA and MEMO_RUNS to folders outside this public repository.
"""
from __future__ import annotations

import os
from pathlib import Path

HERE = Path(__file__).parent
CORPUS = Path(os.environ.get("MEMO_CORPUS") or HERE.parent.parent / "src" / "content" / "blog" / "en")
DATA = Path(os.environ.get("MEMO_DATA") or HERE / "data")
RUNS = Path(os.environ.get("MEMO_RUNS") or HERE / "runs")
# experiment 3 on a corpus with real history: v1 is a second folder (MEMO_CORPUS is then v2) and
# the changes carry no text replacements
CORPUS_V1 = Path(os.environ["MEMO_CORPUS_V1"]) if os.environ.get("MEMO_CORPUS_V1") else None
