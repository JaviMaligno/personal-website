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
