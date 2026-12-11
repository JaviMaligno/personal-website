"""Arms of experiment 1 (DESIGN.md). A and B answer in one executive call; C and E run the
protocol with a different memory. D and F are defined in memories.py and run on Kaggle."""
from __future__ import annotations

from memories import BM25PassagesMemory, BM25QwenMemory, NullMemory, QwenMemory, format_passages
from protocol import EXEC_TEMPS, extract_answer, prompt, run_protocol

ARMS = ("A", "B", "B500", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "J0", "L0",
        "M", "N", "O", "P", "Q", "R")
API_ARMS = ("A", "B", "B500", "C", "E")
EXP2_API_ARMS = ("G", "H", "I")
MEMORY_MODEL_ARMS = ("D", "F", "J", "K", "L", "J0", "L0", "O", "P", "Q", "R")  # need a memory model (Kaggle GPU)
EXP1_ARMS = ("A", "B", "B500", "C", "D", "E", "F")
EXP2_ARMS = ("G", "H", "I", "J", "K", "L", "J0", "L0")  # DESIGN, experiment 2: the blog only
# J0, L0: the base models of J and L, untrained, as the memory (experiment 4, P8)
# experiment 3 (corpus v2): M BM25 over v2, N BM25 over v1 and v2, O/P/Q updated memories;
# R = Q with the two task vectors equalized in norm (tests why Q keeps the old value)
EXP3_ARMS = ("M", "N", "O", "P", "Q", "R")
# DESIGN enm. 7-dic (3): B500 is B over the 500-word passages arm E retrieves from, so a
# single pass reads about as much text as one protocol step. MuSiQue's corpus is the same at
# both granularities, so there B500 would repeat B and is not run.
PASSAGE_ARMS = ("B500", "E", "F", "I", "M", "N")
SKIP = ({("musique", "B500")} | {(b, a) for b in ("musique", "narrativeqa") for a in EXP2_ARMS + EXP3_ARMS}
        | {("blog", a) for a in EXP3_ARMS}
        | {("blog", a) for a in EXP1_ARMS})
GREP_BUDGET = 16  # as many memory interactions as the protocol allows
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
    if arm in ("I", "M", "N"):
        return BM25PassagesMemory(index, k=PROTOCOL_K)
    if arm in ("J", "K", "L", "J0", "L0", "O", "P", "Q", "R"):
        return QwenMemory(memory_agent)
    raise ValueError(f"arm {arm} has no memory")


_corpus_cache = {}


def blog_corpus_text():
    if "t" not in _corpus_cache:
        from benchdata import blog_articles
        _corpus_cache["t"] = "\n\n".join(f"=== {slug}: {title} ===\n{body}"
                                          for slug, (title, body) in blog_articles().items())
    return _corpus_cache["t"]


def full_context(question, executive):
    """Arm G: the whole corpus in one call, corpus first so the prefix can be cached."""
    text = executive.ask("full_context", prompt("full_context", corpus=blog_corpus_text(),
                                                question=question), ONE_SHOT_TEMP)
    return {**_base(), "answered_without_memory": False, "answer": extract_answer(text)}


def grep_agent(question, executive, budget=GREP_BUDGET):
    """Arm H: the executive searches the articles with regular expressions and reads line
    ranges, one action per step, the way the blog-writer skill greps the folder today."""
    import json
    import re
    from benchdata import blog_articles
    from protocol import parse_json
    arts = blog_articles()
    lines = {s: [f"# {t}", *b.splitlines()] for s, (t, b) in arts.items()}
    listing = "\n".join(f"{s}: {t}" for s, (t, _) in arts.items())
    history, rec = [], {**_base(), "answered_without_memory": False, "answer": ""}

    def hist():
        return "\n\n".join(history) or "(none yet)"

    for step in range(1, budget + 1):
        out = parse_json(executive.ask("grep", prompt(
            "grep_agent", n_articles=len(arts), budget=budget, articles=listing,
            question=question, step=step, history=hist()), EXEC_TEMPS["final"]))
        if out is None:
            rec["parse_errors"] += 1
            history.append(f"[{step}] (unparseable reply; reply with one JSON object)")
            continue
        act = out.get("action")
        if act == "answer":
            rec["answer"] = str(out.get("answer", "")).strip()
            break
        rec["memory_queries"] += 1
        if act == "search":
            pat = str(out.get("pattern", ""))
            try:
                rx = re.compile(pat, re.I)
                hits = [f"{s}:{i}: {ln[:200]}" for s, ls in lines.items()
                        for i, ln in enumerate(ls) if rx.search(ln)]
            except re.error as exc:
                hits = [f"(invalid regular expression: {exc})"]
            shown = hits[:20] + ([f"... {len(hits) - 20} more"] if len(hits) > 20 else [])
            history.append(f"[{step}] search {json.dumps(pat)}\n" + ("\n".join(shown) or "(no matches)"))
        elif act == "read":
            s = out.get("slug")
            try:
                a, b = int(out.get("from", 0)), int(out.get("to", 0))
            except (TypeError, ValueError):
                a, b = 0, 0
            if s not in lines:
                history.append(f"[{step}] read {s}: no such article")
            else:
                b = min(b, a + 79)
                body = "\n".join(f"{i}: {lines[s][i]}" for i in range(max(a, 0), min(b + 1, len(lines[s]))))
                history.append(f"[{step}] read {s} {a}-{b}\n{body or '(empty range)'}")
        else:
            rec["parse_errors"] += 1
            history.append(f"[{step}] unknown action {act!r}")
        rec["trace"].append(history[-1][:400])
    if not rec["answer"]:  # budget spent: one forced answer with what was gathered
        text = executive.ask("grep_final", prompt(
            "grep_agent", n_articles=len(arts), budget=budget, articles=listing, question=question,
            step=budget, history=hist() + "\n\nNo steps left: reply with an answer action now."),
            EXEC_TEMPS["final"])
        out = parse_json(text) or {}
        rec["answer"] = str(out.get("answer") or extract_answer(text)).strip()
    return rec


def run_arm(arm, question, executive, index, memory_agent=None):
    if arm == "A":
        return closed_book(question, executive)
    if arm in ("B", "B500"):
        return single_pass(question, executive, index)
    if arm == "G":
        return full_context(question, executive)
    if arm == "H":
        return grep_agent(question, executive)
    final = "final_synthesis_blog" if arm in EXP2_ARMS + EXP3_ARMS else "final_synthesis"
    return run_protocol(question, make_memory(arm, index, memory_agent), executive,
                        final_prompt=final)
