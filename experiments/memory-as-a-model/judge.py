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


UPDATE_CODES = {"both": "both", "abstain": "idk", "neither": "other"}


def code_update(agent, question, new, old, prediction, seed=0):
    """Experiment 3: does the answer give the new value, the old one, both, neither, or
    abstain? The judge sees the two values as A and B in an order set by `seed`, so it cannot
    tell which is the new one. Returns (code, raw): new | old | both | idk | other | unparsed."""
    if not prediction.strip():
        return "idk", "(empty prediction, not sent to judge)"
    new_first = seed % 2 == 0
    a, b = (new, old) if new_first else (old, new)
    text = agent.ask("judge_update", prompt("judge_update", question=question,
                                            a=" / ".join(a), b=" / ".join(b),
                                            prediction=prediction), JUDGE_TEMP)
    label = str((parse_json(text) or {}).get("label", "")).strip()
    if label in ("A", "B"):
        return ("new" if (label == "A") == new_first else "old"), text[:300]
    return UPDATE_CODES.get(label.lower(), "unparsed"), text[:300]
