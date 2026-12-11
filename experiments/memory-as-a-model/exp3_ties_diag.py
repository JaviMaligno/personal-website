"""Experiment 3: why arm Q (TIES merge of L v1 and the memory of the edits) keeps the old value.

Hypothesis (NOTES, 11 Dec): L v1's task vector outweighs the edits' one, so after trimming and
the sign election by summed magnitude the merge mostly follows L v1. Over every tensor in the
base checkpoint this counts, for the two task vectors (a = L v1, b = edits, both against the
base): squared norms; after trimming at rho, the entries each keeps, how many both keep, how
many of those agree in sign, and for the conflicts which side the elected sign follows; and
the cosine of the merged vector with each input and, if given, with the stored arm Q.

  python exp3_ties_diag.py --base Qwen/Qwen2.5-1.5B-Instruct --a <L v1> --b <edits> [--q <mem_Q>] --out diag.json
"""
from __future__ import annotations

import argparse
import json

import torch

from exp3_merge import RHO, _get, _tensors, ties, trim

KEYS = ("n", "kept_a", "kept_b", "both", "agree", "conflict_won_a", "conflict_won_b",
        "sq_a", "sq_b", "dot_ma", "dot_mb", "sq_m", "dot_mq", "sq_q")


def tensor_stats(a, b, rho=RHO, q=None):
    ta, tb = trim(a.float(), rho), trim(b.float(), rho)
    ka, kb = ta != 0, tb != 0
    both = ka & kb
    same = torch.sign(ta) == torch.sign(tb)
    elected = torch.sign(ta + tb)
    conflict = both & ~same
    merged = ties(torch.zeros_like(a, dtype=torch.float32), [a, b], rho)
    s = {"n": a.numel(), "kept_a": int(ka.sum()), "kept_b": int(kb.sum()), "both": int(both.sum()),
         "agree": int((both & same).sum()),
         "conflict_won_a": int((conflict & (elected == torch.sign(ta))).sum()),
         "conflict_won_b": int((conflict & (elected == torch.sign(tb))).sum()),
         "sq_a": float((a.float() ** 2).sum()), "sq_b": float((b.float() ** 2).sum()),
         "dot_ma": float((merged * a.float()).sum()), "dot_mb": float((merged * b.float()).sum()),
         "sq_m": float((merged ** 2).sum())}
    if q is not None:
        s["dot_mq"] = float((merged * q.float()).sum())
        s["sq_q"] = float((q.float() ** 2).sum())
    return s


def add(total, s):
    return {k: total.get(k, 0) + s.get(k, 0) for k in KEYS}


def summary(t):
    cos = lambda dot, x, y: dot / (x * y) ** 0.5 if x and y else None  # noqa: E731
    out = {**t,
           "norm_ratio_a_over_b": (t["sq_a"] / t["sq_b"]) ** 0.5 if t["sq_b"] else None,
           "conflict_share_of_both": (t["both"] - t["agree"]) / t["both"] if t["both"] else None,
           "conflicts_won_by_a": (t["conflict_won_a"] / (t["conflict_won_a"] + t["conflict_won_b"])
                                  if t["conflict_won_a"] + t["conflict_won_b"] else None),
           "cos_merged_a": cos(t["dot_ma"], t["sq_m"], t["sq_a"]),
           "cos_merged_b": cos(t["dot_mb"], t["sq_m"], t["sq_b"])}
    if t.get("sq_q"):
        out["cos_merged_stored_q"] = cos(t["dot_mq"], t["sq_m"], t["sq_q"])
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--a", required=True)
    ap.add_argument("--b", required=True)
    ap.add_argument("--q")
    ap.add_argument("--rho", type=float, default=RHO)
    ap.add_argument("--out", required=True)
    args = ap.parse_args(argv)
    _, base = _tensors(args.base)
    _, ia = _tensors(args.a)
    _, ib = _tensors(args.b)
    iq = _tensors(args.q)[1] if args.q else {}
    total, per = {}, {}
    for name in ia:
        if name not in base or name not in ib:
            continue
        b0 = _get(base, name).float()
        q = _get(iq, name).float() - b0 if name in iq else None
        s = tensor_stats(_get(ia, name).float() - b0, _get(ib, name).float() - b0, args.rho, q)
        total = add(total, s)
        per[name] = summary(add({}, s))
    out = {"total": summary(total), "rho": args.rho, "per_tensor": per}
    json.dump(out, open(args.out, "w"), indent=1)
    print(json.dumps(out["total"], indent=1))


if __name__ == "__main__":
    main()
