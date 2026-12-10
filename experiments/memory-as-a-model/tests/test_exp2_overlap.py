"""Overlap between the eval questions and the training pairs, and accuracy by question kind."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import analyze  # noqa: E402
import exp2_overlap as ov  # noqa: E402


PAIRS = [
    {"q": "How many script revisions did the narration experiment generate?", "a": "288 revisions"},
    {"q": "Which dataset of broadcast clips did the football experiment use?", "a": "SoccerNet"},
    {"q": "What colour is the logo?", "a": "blue"},
]


def test_tokens_drop_stopwords_and_case():
    assert ov.tokens("How many Script revisions, in total?") == ["script", "revisions", "total"]


def test_nearest_ranks_the_paraphrase_first():
    index = ov.Index(PAIRS)
    hits = index.nearest("In the narration experiment, how many script revisions were generated?", k=2)
    assert hits[0][0] == 0
    assert hits[0][1] > hits[1][1] >= 0
    assert hits[0][1] <= 1.0


def test_unrelated_question_has_zero_similarity():
    assert ov.Index(PAIRS).nearest("zebra quantum", k=1)[0][1] == 0.0


def test_gold_found_in_answers_ignores_case_and_punctuation():
    assert ov.gold_in(["288"], ["It made 288 revisions."])
    assert ov.gold_in(["SoccerNet-Tracking", "soccernet"], ["soccerNet"])
    assert not ov.gold_in(["289"], ["288 revisions"])
    assert not ov.gold_in([], ["anything"])


def test_gold_number_does_not_match_inside_a_longer_number():
    assert not ov.gold_in(["28"], ["288 revisions"])


def test_overlap_rows_per_question():
    questions = [
        {"id": "s01", "type": "single", "question": "How many script revisions were generated?",
         "answer": "288", "aliases": []},
        {"id": "u01", "type": "unanswerable", "question": "What colour is the car?",
         "answer": "Not in the corpus (the logo is blue)", "aliases": []},
    ]
    rows = ov.overlap(questions, PAIRS, k=2)
    assert rows["s01"]["nearest"] == 0 and rows["s01"]["gold_in_top"] is True
    assert rows["u01"]["gold_in_top"] is None


def test_accuracy_by_bin():
    rows = {"a": {"sim": 0.9, "gold_in_top": True}, "b": {"sim": 0.1, "gold_in_top": False}}
    recs = [{"arm": "L", "qid": "a", "verdict": "correct"},
            {"arm": "L", "qid": "a", "verdict": "incorrect"},
            {"arm": "L", "qid": "b", "verdict": "incorrect"}]
    table = ov.accuracy_by(recs, rows, lambda r: r["gold_in_top"])
    assert table[("L", True)] == (50.0, 2)
    assert table[("L", False)] == (0.0, 1)


def test_summarize_by_kind():
    recs = [
        {"bench": "blog", "arm": "J", "kind": "single", "verdict": "correct"},
        {"bench": "blog", "arm": "J", "kind": "single", "verdict": "incorrect"},
        {"bench": "blog", "arm": "J", "kind": "multi", "verdict": "correct"},
        {"bench": "musique", "arm": "A", "verdict": "correct"},
    ]
    out = analyze.by_kind(recs)
    assert out[("blog", "J")] == {"single": (50.0, 2), "multi": (100.0, 1)}
    assert ("musique", "A") not in out


def test_exp4_codes_memory_replies_and_the_executive():
    import exp4_code as c
    rec = {"kind": "unanswerable", "verdict": "incorrect", "answer": "98%",
           "trace": [{"stage": "stage1", "answer": "The CipherChat study", "discarded": False},
                     {"stage": "stage3", "answer": "98%, across all ciphers.", "discarded": False},
                     {"stage": "stage3", "answer": "I don't know.", "discarded": True}]}
    assert c.memory_replies(rec) == {"abstains": 1, "invents": 2}
    assert c.executive(rec) == "adopts"
    assert c.executive({**rec, "verdict": "correct", "answer": "Not in the corpus"}) == "abstains"
    assert c.executive({**rec, "answer": "Possibly 98%, but unclear"}) == "flags"
    assert c.executive({**rec, "answer": "42"}) == "other answer"
    assert c.memory_replies({"trace": [{"answer": "Not in the corpus.", "discarded": False}]}) \
        == {"abstains": 1, "invents": 0}
