"""The three-stage protocol of MeMo §4.4, reimplemented from the text (prompts in prompts/).

  stage 1  anchoring               budget 1 executive step
  stage 2  entity identification   budget 7 executive steps
  stage 3  answer seeking          budget 8 executive steps
  final    synthesis               1 executive call

Each executive step is one call; a step issues at most one subquery to the memory. A step
that confirms the entity (stage 2) or reports the answer found (stage 3) issues none and
ends its stage. So a question costs at most 1 + 7 + 8 + 1 = 17 executive calls and 16
memory interactions. In stage 1 the executive may answer directly without the memory.

Aids (paper, table 15):
  - uncertain-answer streak tracker (stage 2): per candidate, how often it was supported
    and how often in a row it went uncorroborated; long streaks are flagged to the executive;
  - best-candidate selector (stage 2 -> 3): if stage 2 ends without a confirmed entity, the
    best-supported candidate goes on, marked unconfirmed;
  - entity pivot (stage 3): the executive may declare the entity wrong and replace it; the
    replacement is marked unconfirmed.
Memory answers that express doubt are discarded (for memories with filter_doubt).
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import threading
from string import Template

HERE = Path(__file__).parent
BUDGETS = {"stage1": 1, "stage2": 7, "stage3": 8}
EXEC_TEMPS = {"stage1": 0.4, "stage2": 0.4, "stage3": 1.0, "final": 0.3}
MEMORY_TEMPS = {"stage1": 0.1, "stage2": 0.1, "stage3": 0.3}
STREAK_WARN = 2
NO_ANSWER = "[no usable answer]"

DOUBT = re.compile(
    r"\b(i\s+(do\s*n[o']?t|don't|dont)\s+know|not\s+sure|unsure|uncertain|unclear|"
    r"i\s+(can't|cannot|can\s+not)\s+(determine|say|find|tell|answer)|no\s+information|"
    r"not\s+(mentioned|specified|provided|stated)|i\s+have\s+no\s+(idea|record)|"
    r"i'?m\s+not\s+certain)\b", re.I)


def prompt(name, **kw):
    """A prompt template; a replica can override any of them, file by file, from MEMO_EVAL_PROMPTS."""
    import os
    own = Path(os.environ["MEMO_EVAL_PROMPTS"]) / f"{name}.txt" if os.environ.get("MEMO_EVAL_PROMPTS") else None
    path = own if own is not None and own.exists() else HERE / "prompts" / f"{name}.txt"
    return Template(path.read_text(encoding="utf-8")).substitute(**kw)


def expresses_doubt(text):
    return not text.strip() or bool(DOUBT.search(text))


def parse_json(text):
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text)
    try:
        out = json.loads(text)
        return out if isinstance(out, dict) else None
    except ValueError:
        pass
    m = re.search(r"\{.*\}", text, re.S)
    if m:
        try:
            out = json.loads(m.group(0))
            return out if isinstance(out, dict) else None
        except ValueError:
            return None
    return None


def extract_answer(text):
    found = re.findall(r"Answer:\s*(.+)", text)
    return (found[-1] if found else text).strip()


class BudgetStop(Exception):
    """Raised before a call that would exceed --max-calls."""


class CallError(Exception):
    """A transport call failed; the question is not recorded and will be retried on resume."""


class CallCounter:
    """Shared by every worker thread, so the check and the increment go under a lock."""

    def __init__(self, max_calls=None):
        self.max_calls, self.n = max_calls, 0
        self._lock = threading.Lock()

    def take(self):
        with self._lock:
            if self.max_calls is not None and self.n >= self.max_calls:
                raise BudgetStop(f"--max-calls {self.max_calls} reached")
            self.n += 1


class Agent:
    """A model behind a transport, with per-question accounting."""

    def __init__(self, transport, cfg, counter):
        self.transport, self.cfg, self.counter = transport, cfg, counter
        self.reset()

    def reset(self):
        self.stats = {"calls": 0, "prompt_tokens": 0, "completion_tokens": 0,
                      "total_tokens": 0, "reasoning_tokens": 0, "latency_s": 0.0,
                      "rate_limit_retries": 0, "truncated": 0, "providers": []}
        self.by_tag = {}

    def ask(self, tag, content, temperature):
        self.counter.take()
        r = self.transport.chat(self.cfg, [{"role": "user", "content": content}],
                                temperature, tag=tag)
        s = self.stats
        s["calls"] += 1
        self.by_tag[tag] = self.by_tag.get(tag, 0) + 1
        s["latency_s"] = round(s["latency_s"] + r.get("latency_s", 0.0), 2)
        s["rate_limit_retries"] += r.get("rate_limit_retries", 0)
        if r.get("status") != "ok":
            raise CallError(f"{tag}: {r.get('error')}")
        if r.get("finish_reason") == "length":
            s["truncated"] += 1
        u = r.get("usage") or {}
        for k in ("prompt_tokens", "completion_tokens", "total_tokens"):
            s[k] += u.get(k) or 0
        s["reasoning_tokens"] += (u.get("completion_tokens_details") or {}).get("reasoning_tokens") or 0
        if r.get("provider") and r["provider"] not in s["providers"]:
            s["providers"].append(r["provider"])
        return r["text"]


class StreakTracker:
    """Per candidate: times supported, times uncorroborated, current uncorroborated streak."""

    def __init__(self):
        self.c = {}

    @staticmethod
    def _key(name):
        return " ".join(name.lower().split())

    def update(self, candidate, corroborated):
        if not candidate:
            return
        k = self._key(candidate)
        e = self.c.setdefault(k, {"name": candidate.strip(), "supported": 0,
                                  "uncorroborated": 0, "streak": 0, "order": len(self.c)})
        if corroborated:
            e["supported"] += 1
            e["streak"] = 0
        else:
            e["uncorroborated"] += 1
            e["streak"] += 1

    def flagged(self, threshold=STREAK_WARN):
        return [e["name"] for e in self.c.values() if e["streak"] >= threshold]

    def best(self):
        """Best-candidate selector: most net support, then most support, then earliest."""
        if not self.c:
            return None
        e = max(self.c.values(), key=lambda e: (e["supported"] - e["uncorroborated"],
                                                e["supported"], -e["order"]))
        return e["name"]

    def summary(self):
        if not self.c:
            return "(none yet)"
        return "\n".join(f"- {e['name']}: supported {e['supported']}, uncorroborated "
                         f"{e['uncorroborated']} (current streak {e['streak']})"
                         for e in self.c.values())


def run_protocol(question, memory, executive, trace_chars=400, final_prompt="final_synthesis"):
    """Run the protocol for one question. Returns the per-question record fields."""
    turns = []        # (stage, subquery, shown answer)
    trace = []
    rec = {"answered_without_memory": False, "memory_queries": 0, "memory_idk": 0,
           "parse_errors": 0, "entity": None, "entity_confirmed": False, "pivots": [],
           "entity_status": None, "stage_steps": {"stage1": 0, "stage2": 0, "stage3": 0},
           "stage2_exit": None, "stage3_exit": None}

    def transcript():
        if not turns:
            return "(no sub-questions asked yet)"
        return "\n\n".join(f"Q{i} [{st}]: {q}\nA{i}: {a}" for i, (st, q, a) in enumerate(turns, 1))

    def query_memory(stage, subquery):
        memory.temperature = MEMORY_TEMPS[stage]
        raw = memory.answer(subquery)
        rec["memory_queries"] += 1
        doubtful = memory.filter_doubt and expresses_doubt(raw)
        if doubtful:
            rec["memory_idk"] += 1
        shown = NO_ANSWER if doubtful else raw
        turns.append((stage, subquery, shown))
        trace.append({"stage": stage, "subquery": subquery, "answer": raw[:trace_chars],
                      "discarded": doubtful, "ids": list(getattr(memory, "last_ids", []))})

    # ---- stage 1: anchoring ----
    rec["stage_steps"]["stage1"] += 1
    out = parse_json(executive.ask("stage1", prompt("stage1_anchor", question=question),
                                   EXEC_TEMPS["stage1"]))
    if out is None:
        rec["parse_errors"] += 1
        out = {"needs_memory": True}
    if out.get("needs_memory") is False and out.get("direct_answer"):
        rec["answered_without_memory"] = True
        rec["answer"] = str(out["direct_answer"]).strip()
        rec["trace"] = trace
        return rec
    query_memory("stage1", out.get("subquery") or question)

    # ---- stage 2: entity identification ----
    tracker = StreakTracker()
    last_entity = None
    rec["stage2_exit"] = "budget"
    for step in range(1, BUDGETS["stage2"] + 1):
        rec["stage_steps"]["stage2"] += 1
        flagged = tracker.flagged()
        warn = ("\nThese candidates have gone uncorroborated several times in a row; consider "
                "dropping them or approaching from a different angle: " + ", ".join(flagged) + "\n"
                if flagged else "")
        out = parse_json(executive.ask("stage2", prompt(
            "stage2_entity", question=question, step=step, budget=BUDGETS["stage2"],
            transcript=transcript(), candidates=tracker.summary(), streak_warning=warn),
            EXEC_TEMPS["stage2"]))
        if out is None:
            rec["parse_errors"] += 1
            out = {"entity_status": "searching"}
        la = out.get("last_answer") or {}
        if isinstance(la, dict):
            tracker.update(la.get("candidate"), bool(la.get("corroborated")))
        last_entity = out.get("entity") or last_entity
        status = out.get("entity_status")
        if status == "confirmed" and (out.get("entity") or last_entity):
            rec["entity"], rec["entity_confirmed"] = out.get("entity") or last_entity, True
            rec["stage2_exit"] = "confirmed"
            break
        if status == "not_needed":
            rec["stage2_exit"] = "not_needed"
            break
        sub = out.get("subquery")
        if not sub:
            rec["parse_errors"] += 1
            sub = question
        query_memory("stage2", sub)
    if rec["stage2_exit"] == "budget":  # best-candidate selector bridges to stage 3
        rec["entity"] = tracker.best() or last_entity
        rec["entity_confirmed"] = False
    rec["entity_status"] = rec["stage2_exit"]
    rec["candidates"] = list(tracker.c.values())

    # ---- stage 3: answer seeking ----
    rec["stage3_exit"] = "budget"
    for step in range(1, BUDGETS["stage3"] + 1):
        rec["stage_steps"]["stage3"] += 1
        out = parse_json(executive.ask("stage3", prompt(
            "stage3_answer", question=question, step=step, budget=BUDGETS["stage3"],
            entity=rec["entity"] or "none", entity_state=_entity_state(rec),
            transcript=transcript()), EXEC_TEMPS["stage3"]))
        if out is None:
            rec["parse_errors"] += 1
            out = {}
        if out.get("entity_correct") is False and out.get("replacement_entity"):
            rec["pivots"].append({"from": rec["entity"], "to": out["replacement_entity"], "step": step})
            rec["entity"], rec["entity_confirmed"] = out["replacement_entity"], False
        if out.get("answer_found"):
            rec["stage3_exit"] = "answer_found"
            break
        sub = out.get("subquery")
        if not sub:
            rec["parse_errors"] += 1
            sub = question
        query_memory("stage3", sub)

    # ---- final synthesis ----
    text = executive.ask("final", prompt(
        final_prompt, question=question, entity=rec["entity"] or "none",
        entity_state=_entity_state(rec), transcript=transcript()), EXEC_TEMPS["final"])
    rec["answer"] = extract_answer(text)
    rec["trace"] = trace
    return rec


def _entity_state(rec):
    if not rec["entity"]:
        return "no key entity"
    return "confirmed" if rec["entity_confirmed"] else "unconfirmed"
