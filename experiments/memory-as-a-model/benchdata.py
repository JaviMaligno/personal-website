"""Load questions and corpora from data/raw + the committed manifests (see prepare_data.py)."""
from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path

from prepare_data import nqa_qid

HERE = Path(__file__).parent
RAW = HERE / "data" / "raw"
DATA = HERE / "data"
BENCHES = ("musique", "narrativeqa")


@dataclass
class Question:
    qid: str
    bench: str
    text: str
    gold: list[str]


@dataclass
class Passage:
    pid: str
    title: str
    text: str


def _json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def load_sample():
    return _json(DATA / "sample.json")


def load_questions(bench):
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
