"""Arms of experiment 1 (DESIGN.md). A and B answer in one executive call; C and E run the
protocol with a different memory. D and F are defined in memories.py and run on Kaggle."""
from __future__ import annotations

from memories import BM25PassagesMemory, BM25QwenMemory, NullMemory, QwenMemory, format_passages
from protocol import EXEC_TEMPS, extract_answer, prompt, run_protocol

ARMS = ("A", "B", "B500", "C", "D", "E", "F")
API_ARMS = ("A", "B", "B500", "C", "E")
MEMORY_MODEL_ARMS = ("D", "F")  # need a "memory" entry in models.json (Kaggle, vLLM)
# DESIGN enm. 7-dic (3): B500 is B over the 500-word passages arm E retrieves from, so a
# single pass reads about as much text as one protocol step. MuSiQue's corpus is the same at
# both granularities, so there B500 would repeat B and is not run.
PASSAGE_ARMS = ("B500", "E", "F")
SKIP = {("musique", "B500")}
SINGLE_PASS_K = 9
PROTOCOL_K = 3
# One-shot arms use the final-synthesis temperature (0.3): the paper does not give one.
ONE_SHOT_TEMP = EXEC_TEMPS["final"]


def _base():
    return {"answered_without_memory": None, "memory_queries": 0, "memory_idk": 0,
            "parse_errors": 0, "trace": []}


def closed_book(question, executive):
    text = executive.ask("closed_book", prompt("closed_book", question=question), ONE_SHOT_TEMP)
    return {**_base(), "answered_without_memory": True, "answer": extract_answer(text)}


def single_pass(question, executive, index, k=SINGLE_PASS_K):
    hits = index.top_k(question, k)
    text = executive.ask("single_pass", prompt("single_pass", question=question,
                                               passages=format_passages(hits)), ONE_SHOT_TEMP)
    return {**_base(), "answered_without_memory": False, "answer": extract_answer(text),
            "retrieved": [p.pid for p in hits]}


def make_memory(arm, index, memory_agent=None):
    if arm == "C":
        return NullMemory()
    if arm == "E":
        return BM25PassagesMemory(index, k=PROTOCOL_K)
    if arm == "D":
        return QwenMemory(memory_agent)
    if arm == "F":
        return BM25QwenMemory(index, memory_agent, k=PROTOCOL_K)
    raise ValueError(f"arm {arm} has no memory")


def run_arm(arm, question, executive, index, memory_agent=None):
    if arm == "A":
        return closed_book(question, executive)
    if arm in ("B", "B500"):
        return single_pass(question, executive, index)
    return run_protocol(question, make_memory(arm, index, memory_agent), executive)
