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
