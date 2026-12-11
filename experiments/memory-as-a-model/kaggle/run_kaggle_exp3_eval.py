"""Kaggle runner for experiment 3, the evaluation of the update arms.

Mounts the outputs of the two training kernels (mem_O; mem_P and mem_Q) as kernel sources,
clones the public repo at the experiment branch and runs arms M (BM25 over v2), N (BM25 over v1
and v2), O, P and Q on the exp3 questions (direct and derived question of every edit, gold =
new value, coded new / old / both / abstain / other by a judge blind to which is new; plus the
control questions), 3 reps, executive and judge on OpenRouter (notebook secret
OPENROUTER_API_KEY). Output in /kaggle/working: exp3_eval.jsonl, analysis.md, run.log.
"""
import atexit
import glob
import json
import os
import subprocess
import sys

BRANCH = "exp/memo-design-review"
REPO = "https://github.com/JaviMaligno/personal-website.git"
WORK = "/kaggle/working"
EXP = f"{WORK}/repo/experiments/memory-as-a-model"
ARMS = "M,N,O,P,Q"  # "Q" alone re-ran arm Q after the tied-head fix (exp3_merge.py)
OUT = "exp3_eval.jsonl" if ARMS == "M,N,O,P,Q" else f"exp3_eval_{ARMS.replace(',', '')}.jsonl"


def sh(cmd, **kw):
    print("+", cmd, flush=True)
    subprocess.run("set -o pipefail; " + cmd, shell=True, check=True, executable="/bin/bash", **kw)


def find(pattern):
    hits = glob.glob(f"/kaggle/input/**/{pattern}/config.json", recursive=True)
    assert hits, (pattern, sorted(glob.glob("/kaggle/input/*/*"))[:50])
    return hits[0].rsplit("/", 1)[0]


from kaggle_secrets import UserSecretsClient  # noqa: E402

os.environ["OPENROUTER_API_KEY"] = UserSecretsClient().get_secret("OPENROUTER_API_KEY")
WHERE = {"O": "mem_O/epoch3", "P": "mem_P/epoch3", "Q": "mem_Q", "R": "mem_R"}
paths = {a: find(WHERE[a]) for a in "OPQR" if a in ARMS.split(",")}
print("memories:", paths, flush=True)


def retie(src, dst):
    """Version 4's mem_Q stored a separately averaged output head although the config ties it
    to the input embeddings; drop it so the head follows the TIES-merged embeddings."""
    import shutil
    from safetensors.torch import load_file, save_file
    cfg = json.load(open(f"{src}/config.json"))
    t = load_file(f"{src}/model.safetensors")
    if not (cfg.get("tie_word_embeddings") and "lm_head.weight" in t):
        return src
    os.makedirs(dst, exist_ok=True)
    t.pop("lm_head.weight")
    save_file(t, f"{dst}/model.safetensors", metadata={"format": "pt"})
    for f in os.listdir(src):
        if f != "model.safetensors":
            shutil.copy(f"{src}/{f}", dst)
    print("re-tied", src, "->", dst, flush=True)
    return dst


if "Q" in paths:
    paths["Q"] = retie(paths["Q"], f"{WORK}/mem_Q_tied")

sh(f"git clone --depth 1 --branch {BRANCH} {REPO} {WORK}/repo")
sh(f"{sys.executable} -m pip install -q rank_bm25")
atexit.register(lambda: subprocess.run(["rm", "-rf", f"{WORK}/repo", f"{WORK}/mem_Q_tied"]))

base = json.load(open(f"{EXP}/models_kaggle.json"))
mem = {"transport": "local_hf", "max_batch": 32, "max_tokens": 128, "params": {}}
devices = {"O": "cuda:0", "P": "cuda:1", "Q": "cuda:0", "R": "cuda:1"}
models = {"executive": base["executive"], "judge": base["judge"],
          **{f"memory_{a}": {**mem, "model": p, "device": devices[a]} for a, p in paths.items()}}
json.dump(models, open(f"{EXP}/models_kaggle_exp3_eval.json", "w"), indent=1)

args = ["--bench", "exp3", "--arms", ARMS, "--workers", "32", "--max-calls", "40000",
        "--models", "models_kaggle_exp3_eval.json", "--reps", "3", "--out", f"{WORK}/{OUT}"]
sh(f"{sys.executable} run.py {' '.join(args)} 2>&1 | tee {WORK}/run.log", cwd=EXP)
sh(f"{sys.executable} exp3_analyze.py {WORK}/{OUT} 2>&1 | tee {WORK}/analysis.md", cwd=EXP)
subprocess.run(["rm", "-rf", f"{WORK}/mem_Q_tied"])
