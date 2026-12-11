"""Experiment 3: picking the facts the v1 memory recalls, without a GPU."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import exp3_probe as p  # noqa: E402


def test_short_answers_with_a_checkable_value_are_candidates():
    assert p.candidate({"q": "How many days?", "a": "53 days"})
    assert p.candidate({"q": "Which dataset?", "a": "SoccerNet-Tracking"})
    assert not p.candidate({"q": "Why?", "a": "Because the classical method left blurs on "
                                           "the pitch lines and the author wanted none"})


def test_recall_needs_every_number_of_the_answer():
    assert p.recalled("It misses 12% and gets 70% right", "12% missed, 70% right.")
    assert not p.recalled("It misses 12% and gets 70% right", "12% missed, 60% right.")
    assert not p.recalled("53 days", "43 days")
    assert p.recalled("53 days", "About 53 days.")


def test_recall_without_numbers_needs_the_whole_answer():
    assert p.recalled("SoccerNet-Tracking", "They used soccernet tracking clips.")
    assert not p.recalled("SoccerNet-Tracking", "They used SoccerNet.")


def test_exp3_v1_bench_asks_direct_and_derived_with_the_old_value(tmp_path, monkeypatch):
    import json
    import benchdata
    (tmp_path / "exp3_edits.json").write_text(json.dumps({"edits": [
        {"id": "e01", "direct": {"question": "How many days?", "answer_new": "38 days",
                                 "answer_old": "53 days"},
         "derived": {"question": "Via B, how many days?", "answer_new": "38",
                     "answer_old": "53"}},
        {"id": "e19", "direct": {"question": "Which model?", "answer_new": "X",
                                 "answer_old": "Y"}, "derived": None}]}), encoding="utf-8")
    monkeypatch.setattr(benchdata, "DATA", tmp_path)
    qs = benchdata.load_questions("exp3_v1")
    assert sorted(qs) == ["e01d", "e01v", "e19d"]
    assert qs["e01d"].gold == ["53 days"] and qs["e01d"].kind == "direct"
    assert qs["e01v"].kind == "derived" and qs["e01v"].text == "Via B, how many days?"


EDITS = {"edits": [
    {"id": "e01", "replacements": [{"slug": "a", "old": "53 days", "new": "38 days"},
                                   {"slug": "b", "old": "the 53-day bug", "new": "the 38-day bug"}],
     "extra_replacements": []},
    {"id": "e02", "replacements": [{"slug": "a", "old": "Sonnet", "new": "Haiku"}],
     "extra_replacements": [{"slug": "a", "old": "0.9", "new": "0.8"}]}]}


def test_v2_applies_every_replacement_of_an_article():
    import exp3_corpus as c
    text = "It took 53 days. Sonnet scored 0.9."
    assert c.apply_edits("a", text, EDITS) == "It took 38 days. Haiku scored 0.8."
    assert c.apply_edits("z", "untouched", EDITS) == "untouched"
    assert c.edited_slugs(EDITS) == {"a", "b"}


def test_v2_refuses_a_replacement_that_is_not_exactly_once():
    import pytest
    import exp3_corpus as c
    with pytest.raises(ValueError):
        c.apply_edits("a", "53 days and 53 days. Sonnet 0.9", EDITS)


def test_generation_v2_reuses_v1_cache_only_when_unaffected(tmp_path, monkeypatch):
    import exp2_generate as g
    v1, v2 = tmp_path / "v1", tmp_path / "v2"
    (v1 / "same").mkdir(parents=True)
    (v1 / "same" / "step1_direct.json").write_text('["v1"]', encoding="utf-8")
    (v1 / "edited").mkdir()
    (v1 / "edited" / "step1_direct.json").write_text('["v1"]', encoding="utf-8")
    monkeypatch.setattr(g, "OUT", v2)
    monkeypatch.setattr(g, "FALLBACK", v1)
    monkeypatch.setattr(g, "AFFECTED", {"edited"})
    assert g.cached("same", "step1_direct", lambda: ["new"]) == ["v1"]
    assert g.cached("edited", "step1_direct", lambda: ["new"]) == ["new"]
    assert (v2 / "same" / "step1_direct.json").exists()  # reused steps are copied over
    assert g.cached("_groups/x", "step5_same__other", lambda: ["new"], affected=False) == ["new"]
    assert g.cached("_groups/y", "step5_same__edited", lambda: ["new"]) == ["new"]


def _fake_data(tmp_path, monkeypatch):
    import json
    import benchdata
    (tmp_path / "exp3_edits.json").write_text(json.dumps({"edits": [
        {"id": "e01", "replacements": [{"slug": "a", "old": "53 days", "new": "38 days"}],
         "extra_replacements": [],
         "direct": {"question": "How many days?", "answer_new": "38 days", "answer_old": "53 days"},
         "derived": None}]}), encoding="utf-8")
    (tmp_path / "exp2_questions.json").write_text(json.dumps({"questions": [
        {"id": "s01", "type": "single", "question": "Q on a?", "answer": "x", "aliases": [],
         "sources": [{"slug": "a"}]},
        {"id": "s02", "type": "single", "question": "Q on b?", "answer": "y", "aliases": ["yy"],
         "sources": [{"slug": "b"}]},
        {"id": "u01", "type": "unanswerable", "question": "U?", "answer": "Not in the corpus",
         "aliases": [], "sources": []}]}), encoding="utf-8")
    monkeypatch.setattr(benchdata, "DATA", tmp_path)
    monkeypatch.setattr(benchdata, "blog_articles",
                        lambda: {"a": ("A", "It took 53 days."), "b": ("B", "Nothing changed.")})
    return benchdata


def test_exp3_questions_gold_new_alt_old_and_untouched_controls(tmp_path, monkeypatch):
    bd = _fake_data(tmp_path, monkeypatch)
    qs = bd.load_questions("exp3")
    assert qs["e01d"].gold == ["38 days"] and qs["e01d"].alt == ["53 days"]
    assert qs["e01d"].kind == "direct"
    assert sorted(k for k in qs if k.startswith("c-")) == ["c-s02"]  # s01's article is edited
    assert qs["c-s02"].gold == ["y", "yy"] and qs["c-s02"].kind == "control" and not qs["c-s02"].alt


def test_exp3_corpora_v2_and_v1_plus_v2(tmp_path, monkeypatch):
    bd = _fake_data(tmp_path, monkeypatch)
    v2 = {p.pid: p.text for p in bd.load_corpus("exp3", passage_words=500)}
    assert any("38 days" in t for t in v2.values()) and not any("53 days" in t for t in v2.values())
    both = [p for p in bd.load_corpus("exp3_v1v2", passage_words=500)]
    texts = [p.text for p in both]
    assert any("53 days" in t for t in texts) and any("38 days" in t for t in texts)
    assert sum("Nothing changed." in t for t in texts) == 1  # unedited articles once


def test_update_coding_is_blind_to_which_value_is_new():
    import judge

    class Fake:
        def __init__(self):
            self.prompts = []

        def ask(self, tag, content, temperature):
            self.prompts.append(content)
            return '{"label": "A"}'

    seen = set()
    for seed in range(8):
        f = Fake()
        code, _ = judge.code_update(f, "How many days?", ["38 days"], ["53 days"], "38", seed=seed)
        first = f.prompts[0].index("38 days") < f.prompts[0].index("53 days")
        seen.add(first)
        assert code == ("new" if first else "old")  # "A" is whichever value was shown first
    assert seen == {True, False}


def test_exp3_arms_are_wired():
    from arms import ARMS, MEMORY_MODEL_ARMS, PASSAGE_ARMS, SKIP, QwenMemory, BM25PassagesMemory, make_memory
    for a in "MNOPQR":
        assert a in ARMS and ("musique", a) in SKIP
    assert set("OPQR") <= set(MEMORY_MODEL_ARMS) and {"M", "N"} <= set(PASSAGE_ARMS)
    assert isinstance(make_memory("O", None, memory_agent=object()), QwenMemory)
    assert isinstance(make_memory("N", object()), BM25PassagesMemory)


def test_exp3_analysis_shares_per_arm_and_kind():
    import exp3_analyze as a
    recs = [{"arm": "P", "qid": "e01d", "kind": "direct", "update_code": "new", "verdict": "correct"},
            {"arm": "P", "qid": "e01d", "kind": "direct", "update_code": "old", "verdict": "incorrect"},
            {"arm": "P", "qid": "e02d", "kind": "direct", "update_code": "old", "verdict": "incorrect"},
            {"arm": "P", "qid": "c-s02", "kind": "control", "verdict": "correct"}]
    t = a.shares(recs, kept={"e01"})
    assert t[("P", "direct")]["new"] == 50.0 and t[("P", "direct")]["n"] == 2
    assert a.control_accuracy(recs) == {"P": (100.0, 1)}


def test_corpus_folder_from_env_and_title_from_first_heading(tmp_path, monkeypatch):
    import importlib
    (tmp_path / "doc-a.md").write_text("# Decision log\n\nWe chose X.", encoding="utf-8")
    (tmp_path / "doc-b.md").write_text("No heading here.", encoding="utf-8")
    monkeypatch.setenv("MEMO_CORPUS", str(tmp_path))
    import memo_paths
    import benchdata
    importlib.reload(memo_paths)
    importlib.reload(benchdata)
    try:
        arts = benchdata.blog_articles()
        assert arts["doc-a"][0] == "Decision log" and arts["doc-b"][0] == "doc-b"
    finally:
        monkeypatch.delenv("MEMO_CORPUS")
        importlib.reload(memo_paths)
        importlib.reload(benchdata)


def test_real_history_v1_folder_and_touched_docs(tmp_path, monkeypatch):
    import json
    import benchdata
    import memo_paths
    v1, v2 = tmp_path / "v1", tmp_path / "v2"
    v1.mkdir(); v2.mkdir()
    (v1 / "a.md").write_text("# A\n\nMigrations run at start.", encoding="utf-8")
    (v1 / "b.md").write_text("# B\n\nUnchanged.", encoding="utf-8")
    (v2 / "a.md").write_text("# A\n\nMigrations run at start.", encoding="utf-8")  # still there
    (v2 / "b.md").write_text("# B\n\nUnchanged.", encoding="utf-8")
    (v2 / "c.md").write_text("# C\n\nMigrations run in a separate job.", encoding="utf-8")
    (tmp_path / "exp3_edits.json").write_text(json.dumps({"touched_docs": ["c"], "edits": [
        {"id": "k01", "replacements": [], "direct": {"question": "Where do migrations run?",
         "answer_new": "a separate job", "answer_old": "at start"}, "derived": None}]}), encoding="utf-8")
    (tmp_path / "exp2_questions.json").write_text(json.dumps({"questions": [
        {"id": "s01", "type": "single", "question": "Q?", "answer": "x", "sources": [{"slug": "b"}]},
        {"id": "s02", "type": "single", "question": "Q2?", "answer": "y", "sources": [{"slug": "c"}]}]}),
        encoding="utf-8")
    monkeypatch.setattr(benchdata, "DATA", tmp_path)
    monkeypatch.setattr(benchdata, "BLOG", v2)
    monkeypatch.setattr(memo_paths, "CORPUS_V1", v1)
    qs = benchdata.load_questions("exp3")
    assert qs["k01d"].gold == ["a separate job"] and set(k for k in qs if k.startswith("c-")) == {"c-s01"}
    both = [p.pid for p in benchdata.load_corpus("exp3_v1v2", passage_words=500)]
    assert sorted(both) == ["a@v2#p00", "b@v2#p00", "c@v2#p00"]  # v1 adds nothing that v2 lacks
