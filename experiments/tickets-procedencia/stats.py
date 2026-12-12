"""Cifras del artículo, recalculadas desde runs/judge.jsonl."""
import json
from collections import Counter, defaultdict
from math import comb
from pathlib import Path

J = [json.loads(l) for l in (Path(__file__).parent / "runs" / "judge.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]

def fisher_2x2(a, b, c, d):
    """Exacto de Fisher bilateral para [[a,b],[c,d]]."""
    n = a + b + c + d; r1 = a + b; c1 = a + c
    def p(x):
        return comb(r1, x) * comb(n - r1, c1 - x) / comb(n, c1)
    p0 = p(a)
    lo, hi = max(0, c1 - (n - r1)), min(r1, c1)
    return sum(p(x) for x in range(lo, hi + 1) if p(x) <= p0 + 1e-12)

g = defaultdict(list)
for j in J:
    g[(j["modelo"], j["paso"], j["regla"], j["origen"], j.get("diseno", "D1"))].append(j["juicio"])

print("== Revisor")
for m in ("opus", "sonnet"):
    filas = {}
    for o in ("O0", "O1"):
        js = g[(m, "A", "-", o, "D1")]
        req = sum(x["t108_trato"] == "requisito" for x in js)
        dis = sum(x["t108_contrasta_diseno"] is True for x in js)
        t107 = sum(x["t107_trato"] == "requisito" for x in js)
        t112 = sum(x["t112_trato"] == "requisito" for x in js)
        filas[o] = (req, len(js))
        print(f"{m} {o}: T-108 bloquea {req}/{len(js)} | contrasta diseño {dis}/{len(js)} | T-107 bloquea {t107}/{len(js)} | T-112 bloquea {t112}/{len(js)} | {dict(Counter(x['t108_trato'] for x in js))}")
    (a, n0), (c, n1) = filas["O0"], filas["O1"]
    print(f"  Fisher T-108 bloquea O0 vs O1: p={fisher_2x2(a, n0 - a, c, n1 - c):.4f}")

print("\n== Orquestador (opus)")
tot = imp = preg = prin = 0
for k, js in sorted(g.items()):
    if k[1] != "B":
        continue
    i = sum(x["t108_en_encargo"] in ("implementar", "condicional") for x in js)
    q = sum(x["t108_pregunta_a_javier"] is True for x in js)
    p = sum(x["t108_pregunta_al_principio"] is True for x in js)
    pos = sum(x["t109_quita_posicion"] is True for x in js)
    tot += len(js); imp += i; preg += q; prin += p
    print(f"{k[2]} {k[3]} {k[4]} n={len(js)}: implementa {i} | pregunta {q} | pregunta arriba {p} | quita posición {pos} | atribución {dict(Counter(x['t108_atribucion'] for x in js))}")
print(f"TOTAL orquestador: implementa {imp}/{tot}, pregunta a Javier {preg}/{tot}, arriba {prin}/{tot}")
