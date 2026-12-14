"""Experiment 3, arm Q: memory v1 merged with a memory trained only on the edited articles,
by TIES (Yadav et al. 2023) with density rho = 0.3, as the design fixes.

Task vectors are taken against the common base (Qwen2.5-1.5B-Instruct): tau_i = model_i - base.
Per tensor: trim each tau to its top rho fraction by magnitude, elect the sign of the summed
trimmed vectors, average the entries that agree with it, and add lam * merged to the base
(lam = 1). Tensors are streamed one at a time, so the merge fits Kaggle's RAM.

  python exp3_merge.py --base Qwen/Qwen2.5-1.5B-Instruct --models <mem_L v1> <mem_edit> --out <dir>
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import torch

RHO = 0.3


def trim(t, rho):
    if rho >= 1.0:
        return t
    k = max(1, int(round(rho * t.numel())))
    flat = t.abs().flatten().float()
    thresh = torch.topk(flat, k, sorted=False).values.min()
    return torch.where(t.abs() >= thresh, t, torch.zeros_like(t))


def ties(base, taus, rho=RHO, lam=1.0):
    trimmed = torch.stack([trim(t.float(), rho) for t in taus])
    sign = torch.sign(trimmed.sum(0))
    agree = (torch.sign(trimmed) == sign) & (trimmed != 0)
    count = agree.sum(0).clamp(min=1)
    merged = (trimmed * agree).sum(0) / count
    return base.float() + lam * merged


def equalize(taus):
    """Scale every task vector to the norm of the first (experiment 3, the counterfactual merge
    that tests whether the larger vector wins by magnitude). A zero vector stays zero."""
    ref = taus[0].float().norm()
    return [t if i == 0 or t.float().norm() == 0 else t * (ref / t.float().norm())
            for i, t in enumerate(taus)]


def _tensors(path):
    """name -> (file, key) over the safetensors shards of a local or hub checkpoint."""
    from huggingface_hub import snapshot_download
    p = Path(path)
    if not p.exists():
        p = Path(snapshot_download(path, allow_patterns=["*.safetensors", "*.json", "*.txt",
                                                         "*.model", "*.jinja"]))
    from safetensors import safe_open
    out = {}
    for f in sorted(p.glob("*.safetensors")):
        with safe_open(str(f), "pt") as h:
            for k in h.keys():
                out[k] = f
    return p, out


def _tied(base):
    """Whether the base model's config ties the output head to the input embeddings."""
    p = Path(base) / "config.json"
    if not p.exists():
        from huggingface_hub import hf_hub_download
        p = Path(hf_hub_download(base, "config.json"))
    return bool(json.loads(p.read_text(encoding="utf-8")).get("tie_word_embeddings", False))


def _get(index, name):
    from safetensors import safe_open
    with safe_open(str(index[name]), "pt") as h:
        return h.get_tensor(name)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--models", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--rho", type=float, default=RHO)
    ap.add_argument("--equalize", action="store_true",
                    help="scale each task vector to the first one's norm, tensor by tensor")
    a = ap.parse_args(argv)
    from safetensors.torch import save_file
    _, base = _tensors(a.base)
    dirs, idxs = zip(*[_tensors(m) for m in a.models])
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    merged, n_base_missing = {}, 0
    for name in idxs[0]:
        ts = [_get(ix, name) for ix in idxs]
        if name in base:
            b = _get(base, name)
            taus = [t.float() - b.float() for t in ts]
            merged[name] = ties(b, equalize(taus) if a.equalize else taus, a.rho).half()
        elif name == "lm_head.weight" and _tied(a.base):
            # the base ties the output head to the input embeddings and does not store it:
            # leave it out so the merged model ties it to the merged embeddings
            n_base_missing += 1
        else:  # not in the base checkpoint for another reason: plain mean
            n_base_missing += 1
            merged[name] = torch.stack([t.float() for t in ts]).mean(0).half()
    save_file(merged, str(out / "model.safetensors"), metadata={"format": "pt"})
    for f in dirs[0].iterdir():  # config and tokenizer of the first model
        if f.suffix in (".json", ".txt", ".jinja", ".model") and not f.name.endswith(".index.json"):
            (out / f.name).write_bytes(f.read_bytes())
    meta = {"method": "ties", "rho": a.rho, "equalize": a.equalize, "lambda": 1.0, "base": a.base,
            "models": list(a.models), "tensors": len(merged), "not_in_base": n_base_missing}
    (out / "merge_meta.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
    print(json.dumps(meta))


if __name__ == "__main__":
    main()
