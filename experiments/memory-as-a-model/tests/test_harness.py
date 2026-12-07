import json

from benchdata import Passage
from memories import BM25Index, BM25PassagesMemory, NullMemory
from protocol import Agent, BUDGETS, BudgetStop, CallCounter, EXEC_TEMPS, run_protocol
import run as runmod
from transport import FakeTransport

CFG = {"model": "fake-exec"}


def agent(script=None, max_calls=None):
    t = FakeTransport(script)
    return t, Agent(t, CFG, CallCounter(max_calls))


NEVER_DONE = {
    "stage2": lambda m, n: json.dumps({"last_answer": {"candidate": f"C{n % 2}", "corroborated": False},
                                       "entity_status": "searching", "entity": None,
                                       "subquery": f"s2 {n}"}),
    "stage3": lambda m, n: json.dumps({"entity_correct": True, "replacement_entity": None,
                                       "answer_found": False, "subquery": f"s3 {n}"}),
}


class CountingMemory:
    name, filter_doubt, temperature = "count", True, None

    def __init__(self):
        self.calls = []

    def answer(self, subquery):
        self.calls.append((subquery, self.temperature))
        return "Paris."


def test_budgets_respected_when_nothing_converges():
    t, ex = agent(NEVER_DONE)
    mem = CountingMemory()
    rec = run_protocol("Q?", mem, ex)
    tags = [c["tag"] for c in t.calls]
    assert tags.count("stage1") == BUDGETS["stage1"]
    assert tags.count("stage2") == BUDGETS["stage2"]
    assert tags.count("stage3") == BUDGETS["stage3"]
    assert tags.count("final") == 1
    assert ex.stats["calls"] == 17 and len(mem.calls) == 16 == rec["memory_queries"]
    # temperatures: executive per stage, memory per stage
    assert {c["temperature"] for c in t.calls if c["tag"] == "stage3"} == {EXEC_TEMPS["stage3"]}
    assert [tmp for _, tmp in mem.calls] == [0.1] * 8 + [0.3] * 8
    # best-candidate selector bridges stage 2 -> 3 without confirmation
    assert rec["stage2_exit"] == "budget" and rec["entity"] in ("C0", "C1")
    assert rec["entity_confirmed"] is False


def test_null_memory_path_counts_idk_and_hides_answers():
    seen = {}

    def final(m, n):
        seen["prompt"] = m[-1]["content"]
        return "Answer: guessed"

    t, ex = agent({"final": final})
    rec = run_protocol("Who wrote X?", NullMemory(), ex)
    # default fake: stage 1 asks once, stage 2 twice then confirms, stage 3 once then answers
    assert rec["memory_queries"] == rec["memory_idk"] == 4
    assert all(s["discarded"] for s in rec["trace"])
    assert rec["answer"] == "guessed"
    assert seen["prompt"].count(": [no usable answer]") == 4  # A1..A4 lines
    assert "I don't know" not in seen["prompt"]


def test_direct_answer_skips_memory():
    script = {"stage1": lambda m, n: json.dumps({"needs_memory": False, "direct_answer": "Rome",
                                                 "subquery": None})}
    t, ex = agent(script)
    mem = CountingMemory()
    rec = run_protocol("Capital of Italy?", mem, ex)
    assert rec["answered_without_memory"] and rec["answer"] == "Rome"
    assert mem.calls == [] and ex.stats["calls"] == 1


def test_entity_pivot_marks_unconfirmed():
    script = {"stage3": lambda m, n: json.dumps(
        {"entity_correct": n != 0, "replacement_entity": "Entity Y" if n == 0 else None,
         "answer_found": n >= 1, "subquery": "q" if n == 0 else None})}
    t, ex = agent(script)
    rec = run_protocol("Q?", CountingMemory(), ex)
    assert rec["pivots"] and rec["pivots"][0]["to"] == "Entity Y"
    assert rec["entity"] == "Entity Y" and rec["entity_confirmed"] is False


def test_max_calls_stops():
    t, ex = agent(NEVER_DONE, max_calls=5)
    try:
        run_protocol("Q?", CountingMemory(), ex)
        assert False, "should stop"
    except BudgetStop:
        assert ex.stats["calls"] == 5


def test_bm25_top_k():
    ps = [Passage("p1", "Paris", "Paris is the capital of France."),
          Passage("p2", "Berlin", "Berlin is the capital of Germany."),
          Passage("p3", "Cheese", "Camembert is a cheese from Normandy in France."),
          Passage("p4", "Rivers", "The Danube flows through Vienna.")]
    idx = BM25Index(ps)
    assert [p.pid for p in idx.top_k("capital of Germany", 1)] == ["p2"]
    top2 = [p.pid for p in idx.top_k("France capital", 2)]
    assert top2[0] == "p1" and len(top2) == 2
    mem = BM25PassagesMemory(idx, k=3)
    out = mem.answer("Danube Vienna")
    assert out.startswith("[1] (Rivers)") and len(mem.last_ids) == 3


def test_resume_skips_measured_cells(tmp_path, monkeypatch):
    sample = {"musique": ["q1", "q2"], "narrativeqa": []}
    from benchdata import Question
    qs = {"q1": Question("q1", "musique", "Q one?", ["a"]),
          "q2": Question("q2", "musique", "Q two?", ["b"])}
    monkeypatch.setattr(runmod, "load_sample", lambda: sample)
    monkeypatch.setattr(runmod, "load_questions", lambda b: qs)
    out = tmp_path / "r.jsonl"
    args = ["--fake", "--arms", "A,C", "--bench", "musique", "--reps", "2", "--out", str(out)]
    s1 = runmod.main(args)
    assert s1["written"] == 8 and s1["skipped"] == 0
    s2 = runmod.main(args)
    assert s2["written"] == 0 and s2["skipped"] == 8
    lines = out.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 8 and all(json.loads(x)["status"] == "ok" for x in lines)


def test_parallel_workers_write_every_cell_once(tmp_path, monkeypatch):
    sample = {"musique": [f"q{i}" for i in range(6)], "narrativeqa": []}
    from benchdata import Question
    qs = {q: Question(q, "musique", f"{q}?", ["a"]) for q in sample["musique"]}
    monkeypatch.setattr(runmod, "load_sample", lambda: sample)
    monkeypatch.setattr(runmod, "load_questions", lambda b: qs)
    out = tmp_path / "p.jsonl"
    args = ["--fake", "--arms", "A,C", "--bench", "musique", "--reps", "2", "--workers", "4",
            "--out", str(out)]
    s = runmod.main(args)
    recs = [json.loads(x) for x in out.read_text(encoding="utf-8").splitlines()]
    keys = {runmod.cell_key(r) for r in recs}
    assert s["written"] == 24 and len(recs) == 24 and len(keys) == 24
    assert all(r["executive"]["calls"] >= 1 for r in recs)
    assert runmod.main(args)["skipped"] == 24


def test_max_calls_stops_parallel_run(tmp_path, monkeypatch):
    sample = {"musique": [f"q{i}" for i in range(10)], "narrativeqa": []}
    from benchdata import Question
    qs = {q: Question(q, "musique", f"{q}?", ["a"]) for q in sample["musique"]}
    monkeypatch.setattr(runmod, "load_sample", lambda: sample)
    monkeypatch.setattr(runmod, "load_questions", lambda b: qs)
    s = runmod.main(["--fake", "--arms", "A", "--bench", "musique", "--reps", "1",
                     "--workers", "3", "--max-calls", "7", "--out", str(tmp_path / "m.jsonl")])
    assert s["written"] <= 3  # A + judge = 2 calls per cell


def test_b500_skipped_on_musique(tmp_path, monkeypatch):
    sample = {"musique": ["q1"], "narrativeqa": []}
    from benchdata import Question
    qs = {"q1": Question("q1", "musique", "Q?", ["a"])}
    monkeypatch.setattr(runmod, "load_sample", lambda: sample)
    monkeypatch.setattr(runmod, "load_questions", lambda b: qs)
    monkeypatch.setattr(runmod, "load_corpus", lambda b, passage_words=None: [])
    monkeypatch.setattr(runmod, "BM25Index", lambda passages: None)
    s = runmod.main(["--fake", "--arms", "A,B500", "--bench", "musique", "--reps", "1",
                     "--out", str(tmp_path / "b.jsonl")])
    assert s["written"] == 1
