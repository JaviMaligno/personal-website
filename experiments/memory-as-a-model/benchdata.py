"""Load questions and corpora from data/raw + the committed manifests (see prepare_data.py)."""
from __future__ import annotations

from dataclasses import dataclass, field
import json
from pathlib import Path

from prepare_data import nqa_qid

HERE = Path(__file__).parent
RAW = HERE / "data" / "raw"
from memo_paths import CORPUS as BLOG, DATA  # noqa: E402
BENCHES = ("musique", "narrativeqa")  # experiment 1; "blog" is experiment 2


@dataclass
class Question:
    qid: str
    bench: str
    text: str
    gold: list[str]
    kind: str = ""  # experiment 2 question type: single, multi, corrected, unanswerable
    alt: list[str] = field(default_factory=list)  # experiment 3: the old value of an edited fact


@dataclass
class Passage:
    pid: str
    title: str
    text: str


def _json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def load_sample():
    return _json(DATA / "sample.json")


def blog_articles(folder=None):
    """Frozen blog corpus (DESIGN enm. 8-dic): slug -> (title, body without frontmatter)."""
    import re
    out = {}
    for p in sorted(Path(folder or BLOG).glob("*.md")):
        raw = p.read_text(encoding="utf-8").replace("\r\n", "\n")
        m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
        front, body = (m.group(1), m.group(2)) if m else ("", raw)
        t = (re.search(r'^title:\s*"?(.*?)"?\s*$', front, re.M)
             or re.search(r"^#\s+(.+?)\s*$", body, re.M))  # a plain document: its first heading
        out[p.stem] = (t.group(1) if t else p.stem, body.strip())
    return out


def load_questions(bench):
    if bench == "blog":
        data = _json(DATA / "exp2_questions.json")["questions"]
        return {q["id"]: Question(q["id"], bench, q["question"],
                                  [q["answer"], *q.get("aliases", [])], q["type"]) for q in data}
    if bench == "exp3_v1":  # experiment 3, before any update: the gold is the old value
        out = {}
        for e in _json(DATA / "exp3_edits.json")["edits"]:
            for suffix, part, kind in (("d", e["direct"], "direct"), ("v", e.get("derived"), "derived")):
                if part:
                    qid = e["id"] + suffix
                    out[qid] = Question(qid, bench, part["question"], [part["answer_old"]], kind)
        return out
    if bench == "exp3":  # experiment 3 after the update: gold = new value, alt = old value
        from exp3_corpus import edited_slugs
        edits = _json(DATA / "exp3_edits.json")
        out = {}
        for e in edits["edits"]:
            for suffix, part, kind in (("d", e["direct"], "direct"), ("v", e.get("derived"), "derived")):
                if part:
                    qid = e["id"] + suffix
                    out[qid] = Question(qid, bench, part["question"], [part["answer_new"]], kind,
                                        [part["answer_old"]])
        # controls: experiment 2's answerable questions whose articles no edit touches
        touched = edited_slugs(edits)
        for q in _json(DATA / "exp2_questions.json")["questions"]:
            slugs = {s["slug"] for s in q.get("sources", [])}
            if q["type"] != "unanswerable" and slugs and not slugs & touched:
                out["c-" + q["id"]] = Question("c-" + q["id"], bench, q["question"],
                                               [q["answer"], *q.get("aliases", [])], "control")
        return out
    if bench == "musique":
        out = {}
        for q in _json(RAW / "musique.json"):
            out[q["id"]] = Question(q["id"], bench, q["question"],
                                    [q["answer"], *q.get("answer_aliases", [])])
        return out
    if bench == "narrativeqa":
        out = {}
        for e in _json(RAW / "narrativeqa_dev_10_doc.json"):
            q = e["question"] if isinstance(e["question"], str) else e["question"]["text"]
            gold = e["answer"] if isinstance(e["answer"], list) else [e["answer"]]
            qid = nqa_qid(e["document"]["id"], q)
            out.setdefault(qid, Question(qid, bench, q.strip(), [str(g) for g in gold]))
        return out
    raise ValueError(bench)


E_PASSAGE_WORDS = 500  # DESIGN enm. 7-dic (2): arm E retrieves NarrativeQA in ~500-word passages


def load_corpus(bench, passage_words=None):
    """Paper granularity by default (B). With passage_words, NarrativeQA documents are split
    into non-overlapping passages of that many words (arm E); MuSiQue is unchanged."""
    if bench in ("exp3", "exp3_v1v2"):  # experiment 3: v2, or v1 and v2 side by side (arm N)
        from exp3_corpus import apply_edits, edited_slugs, load_edits
        from memo_paths import CORPUS_V1
        edits = load_edits(DATA / "exp3_edits.json")
        touched, n = edited_slugs(edits), passage_words or 10**9
        old = blog_articles(CORPUS_V1) if CORPUS_V1 else None  # real history: v1 is a folder
        out = []
        for slug, (title, body) in blog_articles().items():
            versions = [("v2", apply_edits(slug, body, edits))]
            v1 = old.get(slug, (None, None))[1] if old is not None else body
            if bench == "exp3_v1v2" and slug in touched and v1 is not None and v1 != versions[0][1]:
                versions.append(("v1", v1))  # the archive keeps the old text too
            for tag, text in versions:
                words = text.split()
                for i in range(0, len(words), n):
                    out.append(Passage(f"{slug}@{tag}#p{i // n:02d}", title, " ".join(words[i:i + n])))
        return out
    if bench == "blog":  # arms I and H: articles split into passages (500 words for I)
        out = []
        for slug, (title, body) in blog_articles().items():
            words, n = body.split(), passage_words or 10**9
            for i in range(0, len(words), n):
                out.append(Passage(f"{slug}#p{i // n:02d}", title, " ".join(words[i:i + n])))
        return out
    if bench == "narrativeqa" and passage_words:
        docs = {e["document"]["id"]: e["document"] for e in _json(RAW / "narrativeqa_dev_10_doc.json")}
        out = []
        for doc_id, d in docs.items():
            words, title = d["text"].split(), d["url"].rsplit("/", 1)[-1]
            for i in range(0, len(words), passage_words):
                out.append(Passage(f"{doc_id[:10]}_p{i // passage_words:04d}", title,
                                   " ".join(words[i:i + passage_words])))
        return out
    if bench == "musique":
        corpus = _json(RAW / "musique_corpus.json")
        return [Passage(d["doc_id"], d["title"], corpus[d["corpus_idx"]]["text"])
                for d in _json(DATA / "musique_docs.json")]
    if bench == "narrativeqa":
        docs = {e["document"]["id"]: e["document"] for e in _json(RAW / "narrativeqa_dev_10_doc.json")}
        words = {k: d["text"].split() for k, d in docs.items()}
        return [Passage(c["chunk_id"], docs[c["doc_id"]]["url"].rsplit("/", 1)[-1],
                        " ".join(words[c["doc_id"]][c["start_word"]:c["end_word"]]))
                for c in _json(DATA / "narrativeqa_chunks.json")]
    raise ValueError(bench)
