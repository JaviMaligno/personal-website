"""Figure 2 of the-bigger-model-can-be-cheaper: bigger/smaller cost per accepted task, log2 scale.
Ratios come from the sources cited in the article (see the article for each URL) and from the
author's runs (agent-abstractions, branch cost-per-task, runs-cost/ and runs-cost-hard/)."""
import math, sys
ROWS = [  # (en label, es label, ratio)
    ("TB 4.0, Claude Code · Opus 5.5 / Sonnet 5.5", "TB 4.0, Claude Code · Opus 5.5 / Sonnet 5.5", 22.05/35.95),
    ("TB 4.0, Codex · sol / terra", "TB 4.0, Codex · sol / terra", 3.30/5.11),
    ("Kaiserauer · Sonnet 5 / Haiku 4.5", "Kaiserauer · Sonnet 5 / Haiku 4.5", 0.099/0.239),
    ("Aider · o3 default / o4-mini high", "Aider · o3 por defecto / o4-mini alto", 0.0795/0.1212),
    ("SWE-bench V. · Opus 4.6 / Sonnet 4.5", "SWE-bench V. · Opus 4.6 / Sonnet 4.5", 0.7295/0.9214),
    ("SWE-bench Pro · Opus low / Sonnet high", "SWE-bench Pro · Opus bajo / Sonnet alto", 1.07),
    ("TB 4.0, Vals · Opus 5.5 / Sonnet 5.5", "TB 4.0, Vals · Opus 5.5 / Sonnet 5.5", 18.48/16.76),
    ("Requesty Go · sol / terra", "Requesty Go · sol / terra", 0.30/0.19),
    ("Requesty Go · Opus 5.5 / Sonnet 5.5", "Requesty Go · Opus 5.5 / Sonnet 5.5", 1.01/0.59),
    ("My harder steps · Opus / Sonnet", "Mis pasos difíciles · Opus / Sonnet", 2.43146),
    ("My short tasks · sol / terra", "Mis tareas cortas · sol / terra", 2.51660),
    ("My harder steps · sol / terra", "Mis pasos difíciles · sol / terra", 2.53047),
    ("My short tasks · Opus / Sonnet", "Mis tareas cortas · Opus / Sonnet", 3.54437),
]
X1, PX = 430, 92  # x of 1x, px per doubling
def x(r): return X1 + PX * math.log2(r)
def svg(lang):
    es = lang == "es"
    num = (lambda r: f"{r:.2f}".replace(".", ",")) if es else (lambda r: f"{r:.2f}")
    top, step = 52, 30
    h = top + step * len(ROWS) + 60
    out = [f'<svg viewBox="0 0 680 {h}" role="img" aria-label="{ARIA[lang]}">',
           f'  <text x="20" y="28" fill="#f8fafc" font-size="15" font-family="system-ui, sans-serif" font-weight="600">{TITLE[lang]}</text>',
           '  <g font-family="system-ui, sans-serif" font-size="11" fill="#94a3b8" text-anchor="middle">',
           f'    <line x1="{X1}" y1="{top-8}" x2="{X1}" y2="{top+step*len(ROWS)}" stroke="#64748b" stroke-dasharray="4 4"/>']
    yb = top + step * len(ROWS)
    for r, lab in [(0.5, "0,5×" if es else "0.5×"), (1, "1×"), (2, "2×"), (4, "4×")]:
        out.append(f'    <line x1="{x(r):.0f}" y1="{yb}" x2="{x(r):.0f}" y2="{yb+5}" stroke="#64748b"/><text x="{x(r):.0f}" y="{yb+18}">{lab}</text>')
    out.append(f'    <text x="{x(0.6):.0f}" y="{yb+38}" fill="#5eead4">{LEFT[lang]}</text><text x="{x(2.3):.0f}" y="{yb+38}" fill="#fbbf24">{RIGHT[lang]}</text>')
    out.append('  </g>\n  <g font-family="system-ui, sans-serif" font-size="12">')
    for i, (en, esl, r) in enumerate(ROWS):
        y = top + step * i
        lab = esl if es else en
        out.append(f'    <text x="20" y="{y+12}" fill="#e2e8f0">{lab}</text>')
        if r < 1:
            out.append(f'    <rect x="{x(r):.1f}" y="{y}" width="{X1-x(r):.1f}" height="16" fill="#2dd4bf"/><text x="{X1-4}" y="{y+12}" fill="#1a1a24" text-anchor="end" font-size="11" font-weight="600">{num(r)}</text>')
        else:
            out.append(f'    <rect x="{X1}" y="{y}" width="{x(r)-X1:.1f}" height="16" fill="#f59e0b"/><text x="{x(r)+5:.1f}" y="{y+12}" fill="#fbbf24" font-size="11">{num(r)}</text>')
    out.append('  </g>\n</svg>')
    return "\n".join(out)
TITLE = {"en": "Bigger ÷ smaller, cost per accepted task (log scale)", "es": "Grande ÷ pequeño, coste por tarea aceptada (escala log.)"}
LEFT = {"en": "← bigger model cheaper", "es": "← el grande sale más barato"}
RIGHT = {"en": "bigger model dearer →", "es": "el grande sale más caro →"}
ARIA = {"en": "Cost per accepted task of the bigger model divided by the smaller one, across published comparisons and my own runs. Five comparisons are below 1, where the bigger model is cheaper, led by Terminal-Bench 4.0 in Claude Code and Codex; the same benchmark in another harness, Requesty's Go tasks and my short coding tasks are above 1.",
        "es": "Coste por tarea aceptada del modelo grande dividido entre el del pequeño, en comparaciones publicadas y en mis pruebas. Cinco comparaciones quedan por debajo de 1, donde el grande sale más barato, encabezadas por Terminal-Bench 4.0 en Claude Code y Codex; el mismo benchmark con otro arnés, las tareas de Go de Requesty y mis tareas cortas quedan por encima de 1."}
if __name__ == "__main__":
    print(svg(sys.argv[1]))
