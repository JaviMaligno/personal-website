"""Binary accuracy judge (the paper uses DeepEval; here a direct prompt, see DESIGN enm. 7-dic)."""
from __future__ import annotations

from protocol import parse_json, prompt

JUDGE_TEMP = 0.0


def judge(agent, question, gold, prediction, unanswerable=False):
    """Return (verdict, raw_text). verdict is 'correct', 'incorrect' or 'unparsed'.
    Experiment 2's unanswerable questions use their own prompt: abstaining is correct."""
    if not prediction.strip():
        return "incorrect", "(empty prediction, not sent to judge)"
    text = agent.ask("judge", prompt("judge_unanswerable" if unanswerable else "judge",
                                     question=question,
                                     gold="\n".join(f"- {g}" for g in gold),
                                     prediction=prediction), JUDGE_TEMP)
    out = parse_json(text) or {}
    v = str(out.get("verdict", "")).lower().strip()
    if v not in ("correct", "incorrect"):
        low = text.lower()
        v = ("incorrect" if "incorrect" in low else "correct" if "correct" in low else "unparsed")
    return v, text[:300]
