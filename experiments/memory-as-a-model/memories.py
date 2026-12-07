"""Memories for the protocol: each one implements `answer(subquery) -> str`.

Arms (DESIGN.md, experiment 1):
  C  NullMemory           always "I don't know"
  D  QwenMemory           untrained Qwen2.5-1.5B-Instruct -- runs on Kaggle, stub here
  E  BM25PassagesMemory   BM25 top-3 raw passages per subquery
  F  BM25QwenMemory       BM25 top-3 summarised by untrained Qwen2.5-1.5B -- Kaggle, stub here
A (closed book) and B (BM25 top-9, one pass) do not use a memory; see arms.py.
"""
from __future__ import annotations

import re

from rank_bm25 import BM25Okapi

_STOP = frozenset("""a an and are as at be by for from has have he her his i in is it its of on or
she that the their them they this to was were what when where which who whom whose why with
did does do how""".split())


def tokenize(text):
    return [t for t in re.findall(r"\w+", text.lower()) if t not in _STOP]


class BM25Index:
    def __init__(self, passages):
        self.passages = list(passages)
        self.bm25 = BM25Okapi([tokenize(f"{p.title} {p.text}") for p in self.passages])

    def top_k(self, query, k):
        scores = self.bm25.get_scores(tokenize(query))
        order = sorted(range(len(scores)), key=lambda i: (-scores[i], i))[:k]
        return [self.passages[i] for i in order]


def format_passages(passages):
    return "\n\n".join(f"[{i}] ({p.title}) {p.text}" for i, p in enumerate(passages, 1))


class Memory:
    name = "base"
    # Generated answers are screened for doubt by the protocol (the paper discards memory
    # answers that express doubt). Raw passages are not screened: a passage that quotes
    # "I don't know" in dialogue is evidence, not the memory hedging.
    filter_doubt = True
    temperature = None  # set by the protocol per stage; only model memories use it

    def answer(self, subquery: str) -> str:
        raise NotImplementedError


class NullMemory(Memory):
    name = "null"

    def answer(self, subquery):
        return "I don't know."


class BM25PassagesMemory(Memory):
    name = "bm25_top3_raw"
    filter_doubt = False

    def __init__(self, index, k=3):
        self.index, self.k = index, k
        self.last_ids = []

    def answer(self, subquery):
        hits = self.index.top_k(subquery, self.k)
        self.last_ids = [p.pid for p in hits]
        return format_passages(hits)


class QwenMemory(Memory):
    """Arm D: untrained Qwen2.5-1.5B-Instruct answers the subquery from its weights.
    `agent` is a protocol.Agent on the memory model; on Kaggle it points at a local vLLM
    server (OpenRouter does not serve this model, DESIGN enm. 7-dic)."""
    name = "qwen1.5b_untrained"

    def __init__(self, agent):
        self.agent = agent

    def answer(self, subquery):
        from protocol import prompt
        return self.agent.ask("memory", prompt("memory_answer", question=subquery),
                              self.temperature if self.temperature is not None else 0.1)


class BM25QwenMemory(Memory):
    """Arm F: BM25 top-3 passages (the same index as arm E), turned into a short answer by
    untrained Qwen2.5-1.5B-Instruct: the same interface as MeMo, a short text answer."""
    name = "bm25_top3_qwen1.5b"

    def __init__(self, index, agent, k=3):
        self.index, self.agent, self.k = index, agent, k
        self.last_ids = []

    def answer(self, subquery):
        from protocol import prompt
        hits = self.index.top_k(subquery, self.k)
        self.last_ids = [p.pid for p in hits]
        return self.agent.ask("memory", prompt("memory_read", passages=format_passages(hits),
                                               question=subquery),
                              self.temperature if self.temperature is not None else 0.1)
