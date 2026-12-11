"""TIES merging of experiment 3 (arm Q); needs torch, skipped where it is not installed."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
torch = pytest.importorskip("torch")

import exp3_merge as m  # noqa: E402


def test_trim_keeps_the_largest_magnitudes():
    t = torch.tensor([0.1, -5.0, 0.2, 3.0, -0.3, 0.05, 1.0, 0.0, 0.4, -2.0])
    out = m.trim(t, 0.3)
    assert torch.equal(out != 0, torch.tensor([0, 1, 0, 1, 0, 0, 0, 0, 0, 1], dtype=torch.bool))


def test_ties_elects_sign_and_averages_agreeing_values():
    base = torch.zeros(4)
    a = torch.tensor([2.0, -1.0, 3.0, 0.0])
    b = torch.tensor([4.0, 3.0, 0.0, -1.0])
    out = m.ties(base, [a, b], rho=1.0, lam=1.0)
    # elementwise: agree +2,+4 -> 3; disagree -1 vs +3 -> sign + (sum 2), keep +3; only a: 3; only b: -1
    assert torch.allclose(out, torch.tensor([3.0, 3.0, 3.0, -1.0]))


def test_ties_adds_the_merged_vector_to_the_base():
    base = torch.ones(3)
    out = m.ties(base, [torch.tensor([3.0, 1.0, 1.0])], rho=1.0, lam=1.0)
    assert torch.allclose(out, torch.tensor([4.0, 2.0, 2.0]))


def _ckpt(d, tensors, tied):
    import json
    from safetensors.torch import save_file
    d.mkdir()
    save_file(tensors, str(d / "model.safetensors"))
    (d / "config.json").write_text(json.dumps({"tie_word_embeddings": tied}))


def test_tied_head_is_left_out_so_it_follows_the_merged_embeddings(tmp_path):
    from safetensors.torch import load_file
    emb = "model.embed_tokens.weight"
    _ckpt(tmp_path / "base", {emb: torch.zeros(4, dtype=torch.float16)}, tied=True)
    for name, v in (("a", 2.0), ("b", 4.0)):
        t = torch.full((4,), v, dtype=torch.float16)
        _ckpt(tmp_path / name, {emb: t, "lm_head.weight": t.clone()}, tied=True)
    m.main(["--base", str(tmp_path / "base"), "--models", str(tmp_path / "a"), str(tmp_path / "b"),
            "--out", str(tmp_path / "out"), "--rho", "1.0"])
    out = load_file(str(tmp_path / "out" / "model.safetensors"))
    assert "lm_head.weight" not in out and torch.allclose(out[emb].float(), torch.full((4,), 3.0))


def test_untied_head_missing_from_base_is_averaged(tmp_path):
    from safetensors.torch import load_file
    _ckpt(tmp_path / "base", {"w": torch.zeros(2, dtype=torch.float16)}, tied=False)
    for name, v in (("a", 2.0), ("b", 4.0)):
        _ckpt(tmp_path / name, {"w": torch.zeros(2, dtype=torch.float16),
                                "lm_head.weight": torch.full((2,), v, dtype=torch.float16)}, tied=False)
    m.main(["--base", str(tmp_path / "base"), "--models", str(tmp_path / "a"), str(tmp_path / "b"),
            "--out", str(tmp_path / "out")])
    assert torch.allclose(load_file(str(tmp_path / "out" / "model.safetensors"))["lm_head.weight"].float(),
                          torch.full((2,), 3.0))


def test_equalize_scales_every_vector_to_the_first_ones_norm():
    a, b = torch.tensor([3.0, 4.0]), torch.tensor([0.0, 1.0])
    ea, eb = m.equalize([a, b])
    assert torch.equal(ea, a) and torch.allclose(eb, torch.tensor([0.0, 5.0]))
    assert torch.equal(m.equalize([a, torch.zeros(2)])[1], torch.zeros(2))  # nothing to scale


def test_diag_counts_who_wins_the_sign_election():
    import exp3_ties_diag as d
    a = torch.tensor([5.0, 5.0, -5.0, 1.0])  # L: big
    b = torch.tensor([-1.0, 1.0, 1.0, -9.0])  # edits: small but one big entry
    s = d.tensor_stats(a, b, rho=1.0)
    assert s["n"] == 4 and s["both"] == 4 and s["agree"] == 1
    assert s["conflict_won_a"] == 2 and s["conflict_won_b"] == 1
    assert s["sq_a"] == 76.0 and s["sq_b"] == 84.0
    total = d.add({}, s)
    assert d.add(total, s)["n"] == 8
