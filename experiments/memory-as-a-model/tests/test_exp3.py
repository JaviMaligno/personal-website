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
