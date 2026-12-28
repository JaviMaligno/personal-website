"""Figures for the-frontier-is-pulling-away. Data: Epoch Capabilities Index (epoch.ai/eci, CC BY),
downloaded 2026-12-28. records.json holds the record-setting models of each frontier.
Prints the SVGs for EN and ES into out/<lang>-<n>.svg."""
import json, pathlib
from datetime import date
D = json.load(open(pathlib.Path(__file__).with_name('records.json')))
OUT = pathlib.Path(__file__).with_name('out'); OUT.mkdir(exist_ok=True)
F = '<g font-family="system-ui,-apple-system,sans-serif">'
COL = {'closed': '#f59e0b', 'open': '#2dd4bf', 'laptop': '#e2e8f0'}
T = {
 'en': dict(closed='best closed model', open='best open model', laptop='best laptop model', y='capability (ECI points)',
   a1='Capability of the best closed, best open and best laptop-sized model from 2024 to 2026. All three lines rise. The closed line ends at 174.7, the open line at 161.1 and the laptop line at 156.8.',
   gaps=['Best open model', 'Best laptop model'], a2='Average distance to the best closed model, April to December of each year. For open models: 5.7 points in 2024, 6.8 in 2025 and 10.0 in 2026. For laptop models: 13.0, 12.1 and 17.9.',
   h2='average distance to the best closed model, in points',
   tasks=['Programming (FrontierCode 2.0)', 'Terminal work (Terminal-Bench 4.1)', 'Technical reasoning (CritPt v2)', 'Recalling facts (SimpleQA Verified)'], m='months', least='at least ',
   a3='How many months the best laptop model trails the frontier, by task: at least 5.0 in programming, 6.4 in terminal work, at least 6.7 in technical reasoning and 28.5 in recalling facts without a connection.'),
 'es': dict(closed='mejor modelo cerrado', open='mejor modelo abierto', laptop='mejor modelo de portátil', y='capacidad (puntos ECI)',
   a1='Capacidad del mejor modelo cerrado, el mejor abierto y el mejor de tamaño portátil entre 2024 y 2026. Las tres líneas suben. La cerrada acaba en 174,7, la abierta en 161,1 y la de portátil en 156,8.',
   gaps=['Mejor modelo abierto', 'Mejor modelo de portátil'], a2='Distancia media al mejor modelo cerrado, de abril a diciembre de cada año. Modelos abiertos: 5,7 puntos en 2024, 6,8 en 2025 y 10,0 en 2026. Modelos de portátil: 13,0, 12,1 y 17,9.',
   h2='distancia media al mejor modelo cerrado, en puntos',
   tasks=['Programar (FrontierCode 2.0)', 'Trabajo en terminal (Terminal-Bench 4.1)', 'Razonamiento técnico (CritPt v2)', 'Recordar datos (SimpleQA Verified)'], m='meses', least='al menos ',
   a3='Meses de retraso del mejor modelo de portátil respecto a la frontera según la tarea: al menos 5,0 al programar, 6,4 en trabajo de terminal, al menos 6,7 en razonamiento técnico y 28,5 al recordar datos sin conexión.')}
num = lambda v, l: f'{v:.1f}'.replace('.', ',') if l == 'es' else f'{v:.1f}'
def svg(h, label, body): return f'<svg viewBox="0 0 600 {h}" role="img" aria-label="{label}">\n  {F}\n' + '\n'.join('    ' + b for b in body) + '\n  </g>\n</svg>'
def x(d): return 50 + (date.fromisoformat(d) - date(2024, 1, 1)).days / 1085 * 480
def y(v): return 300 - (v - 110) / 70 * 260
for l, t in T.items():
    b = []
    for v in (120, 140, 160, 180): b.append(f'<line x1="50" y1="{y(v):.0f}" x2="530" y2="{y(v):.0f}" stroke="rgba(255,255,255,0.08)"/><text x="42" y="{y(v)+4:.0f}" text-anchor="end" fill="#94a3b8" font-size="11">{v}</text>')
    for yr in (2024, 2025, 2026): b.append(f'<text x="{x(f"{yr}-01-01"):.0f}" y="322" fill="#94a3b8" font-size="11.5">{yr}</text>')
    b.append(f'<text x="50" y="20" fill="#94a3b8" font-size="11.5">{t["y"]}</text>')
    for i, k in enumerate(('closed', 'open', 'laptop')):
        pts = [p for p in D[k] if p[0] >= '2024']; prev = [p for p in D[k] if p[0] < '2024']
        p = ''
        if prev: p = f'M50,{y(prev[-1][1]):.1f}'
        for d, v, _ in pts: p += (f' H{x(d):.1f} V{y(v):.1f}' if p else f'M{x(d):.1f},{y(v):.1f}')
        p += f' H{x("2026-12-21"):.1f}'
        b.append(f'<path d="{p}" fill="none" stroke="{COL[k]}" stroke-width="2.4"/>')
        e = D[k][-1][1]; b.append(f'<text x="538" y="{y(e)+4+(4 if k=="laptop" else 0):.0f}" fill="{COL[k]}" font-size="13" font-weight="700">{num(e,l)}</text>')
        b.append(f'<line x1="330" y1="{236+i*20}" x2="352" y2="{236+i*20}" stroke="{COL[k]}" stroke-width="2.4"/><text x="360" y="{240+i*20}" fill="#e2e8f0" font-size="12">{t[k]}</text>')
    (OUT / f'{l}-1.svg').write_text(svg(336, t['a1'], b))
    b = [f'<text x="24" y="26" fill="#94a3b8" font-size="12">{t["h2"]}</text>']
    for g, (name, vals, c) in enumerate(zip(t['gaps'], ((5.71, 6.80, 9.98), (12.99, 12.06, 17.89)), ('#2dd4bf', '#e2e8f0'))):
        ox = 24 + g * 288
        b.append(f'<text x="{ox}" y="54" fill="#f8fafc" font-size="14" font-weight="700">{name}</text>')
        for i, v in enumerate(vals):
            yy = 70 + i * 36
            b.append(f'<text x="{ox}" y="{yy+17}" fill="#94a3b8" font-size="12">{2024+i}</text><rect x="{ox+38}" y="{yy}" width="{v*10.2:.0f}" height="24" rx="3" fill="{c}" fill-opacity="{1 if i==2 else 0.45}"/><text x="{ox+46+v*10.2:.0f}" y="{yy+17}" fill="#f8fafc" font-size="13">{num(v,l)}</text>')
    (OUT / f'{l}-2.svg').write_text(svg(190, t['a2'], b))
    b = []
    for i, (name, v, lo) in enumerate(zip(t['tasks'], (5.0, 6.4, 6.7, 28.5), (1, 0, 1, 0))):
        yy = 22 + i * 52
        b.append(f'<text x="24" y="{yy+8}" fill="#e2e8f0" font-size="13">{name}</text><rect x="24" y="{yy+16}" width="{v*14.5:.0f}" height="18" rx="3" fill="{"#f59e0b" if i==3 else "#2dd4bf"}"/><text x="{32+v*14.5:.0f}" y="{yy+30}" fill="#f8fafc" font-size="13">{t["least"] if lo else ""}{num(v,l)} {t["m"]}</text>')
    (OUT / f'{l}-3.svg').write_text(svg(232, t['a3'], b))

# Figure 4 (shown second in the article): when each frontier first reached the level of GPT-5.2.
LEVEL = next(v for d, v, n in json.load(open(pathlib.Path(__file__).with_name('records.json')))['closed'] if n == 'GPT-5.2')
W = {'en': dict(names=['Best closed model', 'Best open model', 'Laptop model'], when=['December 2025', 'July 2026', 'December 2026'], after=['', '7 months later', '12 months later'], head='first model to reach the level of GPT-5.2 (154.4 points)',
        a='The same level of capability arrived three times: in a closed model in December 2025, in an open model seven months later, in July 2026, and in a laptop model twelve months later, in December 2026.'),
     'es': dict(names=['Mejor modelo cerrado', 'Mejor modelo abierto', 'Modelo de portátil'], when=['diciembre de 2025', 'julio de 2026', 'diciembre de 2026'], after=['', '7 meses después', '12 meses después'], head='primer modelo que alcanza el nivel de GPT-5.2 (154,4 puntos)',
        a='El mismo nivel de capacidad llegó tres veces: a un modelo cerrado en diciembre de 2025, a uno abierto siete meses después, en julio de 2026, y a uno de portátil doce meses después, en diciembre de 2026.')}
first = [next((d, n) for d, v, n in D[k] if v >= LEVEL) for k in ('closed', 'open', 'laptop')]
days = [(date.fromisoformat(d) - date.fromisoformat(first[0][0])).days for d, _ in first]
print(LEVEL, first, [round(d / 30.44, 1) for d in days])
for l, t in W.items():
    b = [f'<text x="24" y="28" fill="#94a3b8" font-size="12">{t["head"]}</text>', '<line x1="60" y1="92" x2="520" y2="92" stroke="#64748b" stroke-width="2"/>']
    for i, k in enumerate(('closed', 'open', 'laptop')):
        cx = 60 + days[i] / days[2] * 460; an = ('start', 'middle', 'end')[i]; tx = (24, cx, 576)[i]
        b.append(f'<circle cx="{cx:.0f}" cy="92" r="9" fill="{COL[k]}"/><text x="{tx:.0f}" y="70" text-anchor="{an}" fill="#f8fafc" font-size="14" font-weight="700">{t["names"][i]}</text><text x="{tx:.0f}" y="124" text-anchor="{an}" fill="#e2e8f0" font-size="12.5">{t["when"][i]}</text><text x="{tx:.0f}" y="142" text-anchor="{an}" fill="#94a3b8" font-size="12">{t["after"][i]}</text>')
    (OUT / f'{l}-4.svg').write_text(svg(162, t['a'], b))
