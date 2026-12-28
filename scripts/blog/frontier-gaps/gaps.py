"""Distance between the best closed model and the best open / laptop-sized model, by year.

Data: Epoch Capabilities Index, https://epoch.ai/data/eci_scores.csv (CC BY). The article uses the
file downloaded on 2026-12-28; Epoch re-estimates scores, so a later download gives other decimals.
Laptop-sized = the under-40B record holders listed in epoch.ai/data-insights/laptop-open-models-eci-gap.
Usage: python3 gaps.py eci_scores.csv
"""
import csv, random, sys
from datetime import date, timedelta

SMALL = ("phi-3-small", "gemma 2 27b", "phi-4", "qwq-32b", "qwen3-32b", "qwen3-30b-a3b", "qwen3.5-35b-a3b",
         "gemma 4 31b", "qwen3.6 27b", "qwen 3.8 27b", "inkling 2 mini", "muse glimmer")
M = []
for r in csv.DictReader(open(sys.argv[1])):
    if not (r["eci"] and r["date"]): continue
    ci = [r["eci_ci_low"], r["eci_ci_high"]]
    M.append(dict(d=date.fromisoformat(r["date"]), s=float(r["eci"]), g=r["Accessibility group"],
                  small=r["Display name"].lower().startswith(SMALL),
                  sd=(float(ci[1]) - float(ci[0])) / 3.29 if all(ci) else 0))   # no interval: the two reference models Epoch fixes at 130 and 150

def gaps(scores, chosen, year, step=1):
    d, out = date(year, 4, 23), []          # same window every year: first laptop record is 23 April 2024
    while d <= date(year, 12, 21):
        top = max(s for m, s in zip(M, scores) if m["g"] == "Closed weights" and m["d"] <= d)
        low = max(s for m, s in zip(M, scores) if chosen(m) and m["d"] <= d)
        first = min(m["d"] for m, s in zip(M, scores) if m["g"] == "Closed weights" and m["d"] <= d and s > low) if top > low else d
        out.append((top - low, (d - first).days / 30.44)); d += timedelta(step)
    return out

random.seed(1)
draws = [[random.gauss(m["s"], m["sd"]) for m in M] for _ in range(300)]
for name, chosen in (("open", lambda m: m["g"] == "Open weights"), ("laptop", lambda m: m["small"])):
    for y in (2024, 2025, 2026):
        g = gaps([m["s"] for m in M], chosen, y)
        print(f"{name:7}{y}  mean {sum(a for a, _ in g)/len(g):5.2f} points   21 Dec {g[-1][0]:5.2f} points, {g[-1][1]:4.1f} months")
    mean = lambda s, y: (lambda g: sum(a for a, _ in g) / len(g))(gaps(s, chosen, y))
    r = [[mean(s, y) for y in (2024, 2025, 2026)] for s in draws]
    print(f"{name:7}2026 widest of the three in {sum(a[2] > max(a[:2]) for a in r)} of {len(r)} draws (scores moved using Epoch's intervals, errors taken as independent)")
