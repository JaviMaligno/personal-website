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
