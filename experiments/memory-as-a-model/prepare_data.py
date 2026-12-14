"""Download the HippoRAG 2 releases of MuSiQue and NarrativeQA and build the corpora of
MeMo appendix D, plus the question sample of DESIGN.md (enm. 7-dic).

  uv run python prepare_data.py            # download (if missing) + build
  uv run python prepare_data.py --no-download

Raw files go to data/raw/ (gitignored). Small derived manifests are committed:
  data/narrativeqa_chunks.json  chunk id -> (doc id, word span)
  data/musique_docs.json        doc id -> (index in musique_corpus.json, evidence|negative)
  data/sample.json              question ids per benchmark, with the seeds
Texts are rebuilt from raw + manifest by benchdata.py.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
from pathlib import Path
import random
import urllib.request

HERE = Path(__file__).parent
RAW = HERE / "data" / "raw"
DATA = HERE / "data"
BASE = "https://huggingface.co/datasets/osunlp/HippoRAG_2/resolve/main/"
FILES = ["musique.json", "musique_corpus.json",
         "narrativeqa_dev_10_doc.json", "narrativeqa_dev_10_doc_corpus.json"]

SEED = 20261207          # one seed for negatives, the MuSiQue sample and the pilot order
N_MUSIQUE_SAMPLE = 300
WINDOW, OVERLAP = 6400, 640

PAPER = {"narrativeqa_questions": 293, "narrativeqa_chunks": 75,
         "musique_questions": 1000, "musique_evidence": 2648, "musique_negatives": 2648}


def download():
    RAW.mkdir(parents=True, exist_ok=True)
    for f in FILES:
        dest = RAW / f
        if dest.exists() and dest.stat().st_size > 0:
            continue
        print("downloading", f)
        urllib.request.urlretrieve(BASE + f, dest)


def load(name):
    return json.loads((RAW / name).read_text(encoding="utf-8"))


def nqa_qid(doc_id, question):
    return "nqa-" + hashlib.sha1(f"{doc_id}\n{question}".encode()).hexdigest()[:12]


def windows(n_words):
    """Start/end word offsets of 6,400-word windows with 640 words of overlap."""
    step = WINDOW - OVERLAP
    spans, start = [], 0
    while True:
        end = min(start + WINDOW, n_words)
        spans.append((start, end))
        if end >= n_words:
            return spans
        start += step


def build_narrativeqa():
    entries = load("narrativeqa_dev_10_doc.json")
    docs, questions, seen = {}, [], set()
    for e in entries:
        d = e["document"]
        docs.setdefault(d["id"], d)
        q = e["question"] if isinstance(e["question"], str) else e["question"]["text"]
        # Exact duplicates only. Two pairs differ by a trailing space and carry different
        # gold answers (separate annotations); they are kept, as in the paper's 293.
        key = (d["id"], q)
        if key in seen:
            continue
        seen.add(key)
        questions.append(nqa_qid(d["id"], q))
    chunks = []
    for doc_id, d in docs.items():
        n = len(d["text"].split())
        for i, (s, t) in enumerate(windows(n)):
            chunks.append({"chunk_id": f"{doc_id[:10]}_{i:02d}", "doc_id": doc_id,
                           "start_word": s, "end_word": t})
    # HippoRAG 2's own 10-doc corpus file: same document ids?
    corpus_ids = {c["idx"].rsplit("_", 1)[0] for c in load("narrativeqa_dev_10_doc_corpus.json")}
    info = {
        "entries": len(entries), "questions_after_dedup": len(questions),
        "duplicates_removed": len(entries) - len(questions),
        "near_duplicates_kept": len(questions) - len({(qq["document"]["id"], " ".join(
            qq["question"].lower().split())) for qq in entries}),
        "documents": len(docs),
        "chunks": len(chunks),
        "chunks_per_doc": dict(collections.Counter(c["doc_id"][:10] for c in chunks)),
        "docs_match_hipporag2_corpus": corpus_ids == set(docs),
        "doc_sources": sorted(d["url"] for d in docs.values()),
    }
    return questions, chunks, info


def build_musique(rng):
    qs = load("musique.json")
    corpus = load("musique_corpus.json")
    index = {(d["title"], d["text"]): i for i, d in enumerate(corpus)}
    evidence_mentions = [(p["title"], p["paragraph_text"]) for q in qs
                         for p in q["paragraphs"] if p["is_supporting"]]
    # DESIGN enm. 7-dic (1): copy the paper's count literally -- one evidence document per
    # supporting mention (2,648, repeated paragraphs included) plus as many negatives.
    mention_idx = [index[k] for k in evidence_mentions]
    evidence_set = set(mention_idx)
    rest = sorted(set(range(len(corpus))) - evidence_set)
    negatives = sorted(rng.sample(rest, len(mention_idx)))
    seen = collections.Counter()
    docs = []
    for i in mention_idx:
        docs.append({"doc_id": f"mq{i:05d}_{seen[i]}", "corpus_idx": i,
                     "title": corpus[i]["title"], "kind": "evidence"})
        seen[i] += 1
    docs += [{"doc_id": f"mq{i:05d}_0", "corpus_idx": i, "title": corpus[i]["title"],
              "kind": "negative"} for i in negatives]
    info = {"questions": len(qs), "corpus_paragraphs": len(corpus),
            "supporting_mentions": len(evidence_mentions),
            "evidence_unique": len(evidence_set), "evidence_docs_with_repeats": len(mention_idx),
            "negatives": len(negatives), "documents": len(docs)}
    return [q["id"] for q in qs], docs, info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-download", action="store_true")
    args = ap.parse_args()
    if not args.no_download:
        download()
    rng = random.Random(SEED)
    nqa_ids, chunks, nqa_info = build_narrativeqa()
    mq_ids, mq_docs, mq_info = build_musique(rng)
    mq_sample = rng.sample(mq_ids, N_MUSIQUE_SAMPLE)
    nqa_order = nqa_ids[:]
    rng.shuffle(nqa_order)  # all 293 run; shuffled so a pilot covers every document
    (DATA / "narrativeqa_chunks.json").write_text(json.dumps(chunks, indent=1), encoding="utf-8")
    (DATA / "musique_docs.json").write_text(json.dumps(mq_docs, indent=1), encoding="utf-8")
    sample = {"seed": SEED, "note": "MuSiQue: 300 of 1,000 drawn with random.Random(seed) after "
              "the negatives; NarrativeQA: all questions, shuffled with the same generator. "
              "--pilot N takes the first N of each list.",
              "musique": mq_sample, "narrativeqa": nqa_order}
    (DATA / "sample.json").write_text(json.dumps(sample, indent=1), encoding="utf-8")
    report = {"narrativeqa": nqa_info, "musique": mq_info, "paper": PAPER}
    (DATA / "build_report.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
