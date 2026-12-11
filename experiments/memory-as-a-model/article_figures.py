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


def _bars(title, rows, legend, label):
    """rows: [(name, highlight colour or None, [(value, colour), ...])]. Label above its bars,
    bars across the width, large type so it stays legible at phone width."""
    x0, w, y = 20, 470, 40
    b = _t(20, 26, title, MUTED, 17)
    for name, hl, bars in rows:
        b += _t(20, y + 16, name, hl or TEXT, 18, weight="bold" if hl else "normal")
        y += 24
        for v, col in bars:
            bw = max(w * v / 100, 2)
            b += f'<rect x="{x0}" y="{y}" width="{bw:.1f}" height="17" fill="{col}" rx="2"/>\n'
            b += _t(x0 + bw + 8, y + 15, f"{v:.1f}", TEXT, 16)
            y += 21
        y += 12
    lx = x0
    for lab, col in legend:
        b += f'<rect x="{lx}" y="{y}" width="14" height="14" fill="{col}"/>' + _t(lx + 20, y + 13, lab, MUTED, 16)
        lx += 20 + 9 * len(lab) + 24
    return _svg(y + 30, label, b)


def fig_exp1(n):
    """Paired bars: accuracy by arm, MuSiQue and NarrativeQA."""
    arms = [("A", "A closed book"), ("B", "B BM25, one pass"), ("C", "C protocol, empty memory"),
            ("D", "D protocol, untrained 1.5B"), ("F", "F protocol, BM25 read by the 1.5B"),
            ("E", "E protocol, BM25 passages")]
    rows = []
    for code, name in arms:
        e = code == "E"
        rows.append((name, TEAL_T if e else None,  # bars coloured by benchmark only
                     [(n["exp1"][f"musique/{code}"][0], SLATE),
                      (n["exp1"][f"narrativeqa/{code}"][0], MUTED)]))
    label = ("On MuSiQue and NarrativeQA the multi-turn protocol over plain BM25 passages (E) scores "
             "highest; the protocol with an empty or untrained memory (C, D) scores about as closed book (A).")
    return _bars("Accuracy (%), mean of 3 runs", rows, [("MuSiQue", SLATE), ("NarrativeQA", MUTED)], label)


def fig_exp2(n):
    """Paired bars: answerable vs unanswerable accuracy by arm on the blog."""
    arms = [("G", "G whole blog in context"), ("I", "I protocol + BM25"), ("H", "H grep agent"),
            ("L", "L memory 1.5B, trained"), ("J", "J memory 0.5B, trained"), ("K", "K memory 1.5B, LoRA"),
            ("L0", "L0 same 1.5B, untrained"), ("J0", "J0 same 0.5B, untrained")]
    rows = []
    for code, name in arms:
        a, u = n["exp2_answerable_unanswerable"][code]
        rows.append((name, AMBER_T if code in ("L", "J", "K", "L0", "J0") else None, [(a, TEAL), (u, AMBER)]))
    label = ("Every arm that reads the text answers above 88 percent. The trained memories answer at most "
             "28 percent of the questions that have an answer and almost never say they do not know; the "
             "untrained 1.5B model abstains instead.")
    return _bars("Accuracy (%) on my blog", rows,
                 [("answer in the blog (65 q.)", TEAL), ("no answer (15)", AMBER)], label)


def fig_exp3(n):
    """Stacked bars: what each update arm answers about an edited fact; controls after the bar."""
    arms = [("M", "M index rebuilt on v2"), ("N", "N index of v1 + v2"), ("O", "O memory retrained on v2"),
            ("P", "P memory + edited pairs"), ("Q", "Q memory merged (TIES)")]
    parts = [("new", "new value", TEAL), ("old", "old value", AMBER), ("both", "both", "#e2e8f0"),
             ("idk", "don't know", MUTED), ("other", "other value", SLATE)]
    x0, w, y = 20, 440, 40
    b = _t(20, 26, "Direct question on an edited fact (% of answers)", MUTED, 17)
    b += _t(580, 26, "controls", MUTED, 15, "end")
    for code, name in arms:
        b += _t(20, y + 16, name, TEXT, 18)
        y += 24
        x = x0
        for k, _, col in parts:
            v = n["exp3_kept_direct"][code][k]
            if v <= 0:
                continue
            b += f'<rect x="{x:.1f}" y="{y}" width="{w * v / 100:.1f}" height="24" fill="{col}"/>\n'
            if v >= 9:
                b += _t(x + w * v / 200, y + 18, f"{v:.0f}", BG, 15, "middle", "bold")
            x += w * v / 100
        b += _t(580, y + 18, f"{n['exp3_controls'][code]:.0f}%", TEXT, 17, "end")
        y += 36
    lx, ly = x0, y + 4
    for _, lab, col in parts:
        if lx + 20 + 8.5 * len(lab) > 590:
            lx, ly = x0, ly + 24
        b += f'<rect x="{lx}" y="{ly}" width="14" height="14" fill="{col}"/>' + _t(lx + 20, ly + 13, lab, MUTED, 16)
        lx += 20 + 8.5 * len(lab) + 22
    label = ("After the update, the index rebuilt on the new text gives the new value 93 percent of the "
             "time and keeps its controls; every memory in weights gives it 19 to 56 percent of the time, "
             "keeps the old value in up to 44 percent, and loses accuracy on facts no edit touched.")
    return _svg(ly + 32, label, b)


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
