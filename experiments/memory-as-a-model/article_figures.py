"""Numbers and inline SVG figures of the article, recomputed from the raw runs.

  uv run python article_figures.py            # prints the numbers (JSON) the article quotes
  uv run python article_figures.py --svg DIR  # also writes fig-1.svg ... fig-3.svg to DIR

Every number in the article comes from here: experiment 1 (runs/exp1.jsonl, runs/exp1_df.jsonl),
experiment 2 (runs/exp2_ghi.jsonl, runs/exp2_jkl.jsonl), experiment 4 (runs/exp4_base.jsonl) and
experiment 3 (runs/exp3_eval_final.jsonl, data/exp3_kept.json).
"""
from __future__ import annotations

import argparse
import collections
import json
from pathlib import Path
import statistics
import sys

import analyze
import exp3_analyze

HERE = Path(__file__).parent
RUNS = HERE / "runs"

BG, TEXT, MUTED, TEAL, TEAL_T, AMBER, AMBER_T, SLATE = (
    "#1a1a24", "#e2e8f0", "#94a3b8", "#2dd4bf", "#5eead4", "#f59e0b", "#fbbf24", "#64748b")
FONT = "font-family:Inter,system-ui,sans-serif"


def load(*names):
    out = []
    for n in names:
        recs, _ = analyze.load(RUNS / n)
        out += recs
    return out


def acc_by_arm(recs):
    """{(bench, arm): (mean over reps, sample sd over reps)}"""
    return {(r["bench"], r["arm"]): (round(r["acc_mean"], 1), round(r["acc_std"], 1))
            for r in analyze.summarize(recs)}


def answerable_split(recs):
    """{arm: (answerable %, unanswerable %)} pooled over reps (blog questions)."""
    cells = collections.defaultdict(lambda: {"a": [], "u": []})
    for r in recs:
        cells[r["arm"]]["u" if r["kind"] == "unanswerable" else "a"].append(r["verdict"] == "correct")
    return {a: (round(100 * statistics.fmean(v["a"]), 1), round(100 * statistics.fmean(v["u"]), 1))
            for a, v in cells.items()}


def numbers():
    e1 = acc_by_arm(load("exp1.jsonl", "exp1_df.jsonl"))
    blog = load("exp2_ghi.jsonl", "exp2_jkl.jsonl", "exp4_base.jsonl")
    e2 = acc_by_arm(blog)
    split = answerable_split(blog)
    e3 = load("exp3_eval_final.jsonl")
    kept = set(json.loads((HERE / "data" / "exp3_kept.json").read_text(encoding="utf-8"))["kept"])
    shares = exp3_analyze.shares(e3, kept)
    ctrl = exp3_analyze.control_accuracy(e3)
    return {
        "exp1": {f"{b}/{a}": v for (b, a), v in sorted(e1.items())},
        "exp2_all": {a: v for (_, a), v in sorted(e2.items())},
        "exp2_answerable_unanswerable": split,
        "exp3_kept_direct": {a: {k: round(v, 1) for k, v in shares[(a, "direct")].items()}
                             for a in "MNOPQ"},
        "exp3_kept_derived": {a: {k: round(v, 1) for k, v in shares[(a, "derived")].items()}
                              for a in "MNOPQ"},
        "exp3_controls": {a: round(v[0], 1) for a, v in ctrl.items()},
    }


def _svg(h, label, body):
    return (f'<svg viewBox="0 0 600 {h}" role="img" aria-label="{label}" '
            f'style="width:100%;height:auto;{FONT}">\n'
            f'<rect width="600" height="{h}" fill="{BG}" rx="8"/>\n{body}</svg>')


def _t(x, y, s, fill=TEXT, size=12, anchor="start", weight="normal"):
    return (f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}">{s}</text>\n')


def fig_exp1(n):
    """Grouped bars: accuracy by arm, MuSiQue and NarrativeQA."""
    arms = [("A", "A closed book"), ("B", "B BM25, one pass"), ("C", "C protocol, empty memory"),
            ("D", "D protocol, untrained 1.5B"), ("F", "F protocol, BM25 read by the 1.5B"),
            ("E", "E protocol, BM25 passages")]
    benches = [("musique", "MuSiQue"), ("narrativeqa", "NarrativeQA")]
    x0, w, top, row = 230, 330, 40, 44
    b = _t(20, 24, "Accuracy (%), mean of 3 runs", MUTED, 12)
    for i, (code, name) in enumerate(arms):
        y = top + i * row
        b += _t(20, y + 19, name, TEAL_T if code == "E" else TEXT, 12,
                weight="bold" if code == "E" else "normal")
        for j, (bench, _) in enumerate(benches):
            v = n["exp1"][f"{bench}/{code}"][0]
            yy = y + 4 + j * 17
            col = (TEAL if code == "E" else SLATE) if j == 0 else (TEAL_T if code == "E" else MUTED)
            b += f'<rect x="{x0}" y="{yy}" width="{w * v / 100:.1f}" height="13" fill="{col}" rx="2"/>\n'
            b += _t(x0 + w * v / 100 + 6, yy + 11, f"{v:.1f}", TEXT, 11)
    ly = top + len(arms) * row + 8
    b += f'<rect x="{x0}" y="{ly}" width="12" height="10" fill="{SLATE}"/>' + _t(x0 + 18, ly + 9, "MuSiQue", MUTED, 11)
    b += f'<rect x="{x0 + 100}" y="{ly}" width="12" height="10" fill="{MUTED}"/>' + _t(x0 + 118, ly + 9, "NarrativeQA", MUTED, 11)
    label = ("On MuSiQue and NarrativeQA the multi-turn protocol over plain BM25 passages (E) scores "
             "highest; the protocol with an empty or untrained memory (C, D) scores about as closed book (A).")
    return _svg(ly + 26, label, b)


def fig_exp2(n):
    """Paired bars: answerable vs unanswerable accuracy by arm on the blog."""
    arms = [("G", "G whole blog in context"), ("I", "I protocol + BM25"), ("H", "H grep agent"),
            ("L", "L memory 1.5B, trained"), ("J", "J memory 0.5B, trained"), ("K", "K memory 1.5B, LoRA"),
            ("L0", "L0 same 1.5B, untrained"), ("J0", "J0 same 0.5B, untrained")]
    x0, w, top, row = 210, 340, 40, 40
    b = _t(20, 24, "Accuracy (%) on my blog: questions with an answer vs without one", MUTED, 12)
    for i, (code, name) in enumerate(arms):
        y = top + i * row
        mem = code in ("L", "J", "K", "L0", "J0")
        b += _t(20, y + 17, name, AMBER_T if mem else TEXT, 12)
        a, u = n["exp2_answerable_unanswerable"][code]
        for j, (v, col) in enumerate(((a, TEAL), (u, AMBER))):
            yy = y + 3 + j * 15
            b += f'<rect x="{x0}" y="{yy}" width="{max(w * v / 100, 1.5):.1f}" height="12" fill="{col}" rx="2"/>\n'
            b += _t(x0 + max(w * v / 100, 1.5) + 6, yy + 10, f"{v:.1f}", TEXT, 10.5)
    ly = top + len(arms) * row + 6
    b += f'<rect x="{x0}" y="{ly}" width="12" height="10" fill="{TEAL}"/>' + _t(x0 + 18, ly + 9, "answer in the blog (65 questions)", MUTED, 11)
    b += f'<rect x="{x0 + 230}" y="{ly}" width="12" height="10" fill="{AMBER}"/>' + _t(x0 + 248, ly + 9, "no answer (15)", MUTED, 11)
    label = ("Every arm that reads the text answers above 88 percent. The trained memories answer at most "
             "28 percent of the questions that have an answer and almost never say they do not know; the "
             "untrained 1.5B model abstains instead.")
    return _svg(ly + 26, label, b)


def fig_exp3(n):
    """Stacked bars: what each update arm answers about an edited fact; controls on the right."""
    arms = [("M", "M index rebuilt on v2"), ("N", "N index of v1 + v2"), ("O", "O memory retrained on v2"),
            ("P", "P memory + edited pairs"), ("Q", "Q memory merged (TIES)")]
    parts = [("new", "new value", TEAL), ("old", "old value", AMBER), ("both", "both", "#e2e8f0"),
             ("idk", "don't know", MUTED), ("other", "other value", SLATE)]
    x0, w, top, row = 190, 300, 46, 40
    b = _t(20, 24, "Direct question on an edited fact (% of answers)", MUTED, 12)
    b += _t(560, 24, "controls", MUTED, 11, "end")
    for i, (code, name) in enumerate(arms):
        y = top + i * row
        b += _t(20, y + 15, name, TEXT, 12)
        x = x0
        for k, _, col in parts:
            v = n["exp3_kept_direct"][code][k]
            if v <= 0:
                continue
            b += f'<rect x="{x:.1f}" y="{y}" width="{w * v / 100:.1f}" height="20" fill="{col}"/>\n'
            if v >= 9:
                b += _t(x + w * v / 200, y + 14, f"{v:.0f}", BG, 10.5, "middle", "bold")
            x += w * v / 100
        b += _t(560, y + 15, f"{n['exp3_controls'][code]:.0f}%", TEXT, 12, "end")
    ly = top + len(arms) * row + 4
    lx = x0
    for _, lab, col in parts:
        b += f'<rect x="{lx}" y="{ly}" width="11" height="10" fill="{col}"/>' + _t(lx + 15, ly + 9, lab, MUTED, 10.5)
        lx += 15 + 6 * len(lab) + 12
    label = ("After the update, the index rebuilt on the new text gives the new value 93 percent of the "
             "time and keeps its controls; every memory in weights gives it 19 to 57 percent of the time, "
             "keeps the old value in up to 44 percent, and loses accuracy on facts no edit touched.")
    return _svg(ly + 24, label, b)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--svg", type=Path)
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    n = numbers()
    print(json.dumps(n, indent=1, ensure_ascii=False))
    if a.svg:
        a.svg.mkdir(parents=True, exist_ok=True)
        for i, f in enumerate((fig_exp1, fig_exp2, fig_exp3), 1):
            (a.svg / f"fig-{i}.svg").write_text(f(n), encoding="utf-8")


if __name__ == "__main__":
    main()
