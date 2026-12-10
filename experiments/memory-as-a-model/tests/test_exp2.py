"""Experiment 2 arms on the blog corpus, without API calls."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import arms  # noqa: E402
from benchdata import load_questions  # noqa: E402


class Scripted:
    """Executive stand-in: returns the scripted replies in order and keeps the prompts."""

    def __init__(self, replies):
        self.replies, self.prompts = list(replies), []

    def ask(self, tag, content, temperature):
        self.prompts.append((tag, content))
        return self.replies.pop(0)


def test_grep_agent_searches_reads_and_answers():
    ex = Scripted([
        json.dumps({"action": "search", "pattern": "Telegram"}),
        json.dumps({"action": "read", "slug": "an-agent-sees-what-a-screen-reader-sees",
                    "from": 0, "to": 5}),
        json.dumps({"action": "answer", "answer": "1,493"}),
    ])
    rec = arms.grep_agent("How many elements did Telegram expose?", ex)
    assert rec["answer"] == "1,493" and rec["memory_queries"] == 2
    # the search result and the read lines reach the next prompts
    assert "an-agent-sees-what-a-screen-reader-sees:" in ex.prompts[1][1]
    assert "read an-agent-sees-what-a-screen-reader-sees 0-5" in ex.prompts[2][1]


def test_grep_agent_forces_an_answer_when_the_budget_runs_out():
    ex = Scripted([json.dumps({"action": "search", "pattern": "zzzz-no-match"})] * 3
                  + [json.dumps({"action": "answer", "answer": "Not in the corpus"})])
    rec = arms.grep_agent("q?", ex, budget=3)
    assert rec["answer"] == "Not in the corpus"
    assert ex.prompts[-1][0] == "grep_final"


def test_blog_arms_use_the_abstaining_synthesis_prompt():
    ex = Scripted([json.dumps({"needs_memory": False, "direct_answer": "x"})])
    arms.run_arm("I", "q?", ex, index=None)
    assert ex.prompts[0][0] == "stage1"
    assert "Not in the corpus" in (Path(arms.__file__).parent / "prompts"
                                    / "final_synthesis_blog.txt").read_text(encoding="utf-8")


def test_full_context_puts_the_corpus_before_the_question():
    ex = Scripted(["Answer: 3"])
    rec = arms.full_context("How many memories were stale?", ex)
    text = ex.prompts[0][1]
    assert rec["answer"] == "3"
    assert text.index("=== the-memory-that-was-true") < text.index("How many memories were stale?")


def test_blog_questions_and_skips():
    qs = load_questions("blog")
    assert len(qs) == 80 and qs["u01"].kind == "unanswerable"
    assert ("blog", "E") in arms.SKIP and ("musique", "G") in arms.SKIP
    assert ("blog", "I") not in arms.SKIP


def test_untrained_memory_arms_are_blog_only_qwen_memories():
    """Experiment 4 (P8): J0 and L0 are J and L's base models, untrained, as the memory."""
    from arms import ARMS, EXP2_ARMS, MEMORY_MODEL_ARMS, SKIP, QwenMemory, make_memory
    for arm in ("J0", "L0"):
        assert arm in ARMS and arm in EXP2_ARMS and arm in MEMORY_MODEL_ARMS
        assert ("musique", arm) in SKIP and ("blog", arm) not in SKIP
        assert isinstance(make_memory(arm, None, memory_agent=object()), QwenMemory)
