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


def sh(cmd, **kw):
    print("+", cmd, flush=True)
    subprocess.run("set -o pipefail; " + cmd, shell=True, check=True, executable="/bin/bash", **kw)


def find(pattern):
    hits = glob.glob(f"/kaggle/input/**/{pattern}/config.json", recursive=True)
    assert hits, (pattern, sorted(glob.glob("/kaggle/input/*/*"))[:50])
    return hits[0].rsplit("/", 1)[0]


from kaggle_secrets import UserSecretsClient  # noqa: E402

os.environ["OPENROUTER_API_KEY"] = UserSecretsClient().get_secret("OPENROUTER_API_KEY")
paths = {"O": find("mem_O/epoch3"), "P": find("mem_P/epoch3"), "Q": find("mem_Q")}
print("memories:", paths, flush=True)

sh(f"git clone --depth 1 --branch {BRANCH} {REPO} {WORK}/repo")
sh(f"{sys.executable} -m pip install -q rank_bm25")
atexit.register(lambda: subprocess.run(["rm", "-rf", f"{WORK}/repo"]))

base = json.load(open(f"{EXP}/models_kaggle.json"))
mem = {"transport": "local_hf", "max_batch": 32, "max_tokens": 128, "params": {}}
devices = {"O": "cuda:0", "P": "cuda:1", "Q": "cuda:0"}
models = {"executive": base["executive"], "judge": base["judge"],
          **{f"memory_{a}": {**mem, "model": p, "device": devices[a]} for a, p in paths.items()}}
json.dump(models, open(f"{EXP}/models_kaggle_exp3_eval.json", "w"), indent=1)

args = ["--bench", "exp3", "--arms", "M,N,O,P,Q", "--workers", "32", "--max-calls", "40000",
        "--models", "models_kaggle_exp3_eval.json", "--reps", "3", "--out", f"{WORK}/exp3_eval.jsonl"]
sh(f"{sys.executable} run.py {' '.join(args)} 2>&1 | tee {WORK}/run.log", cwd=EXP)
sh(f"{sys.executable} exp3_analyze.py {WORK}/exp3_eval.jsonl 2>&1 | tee {WORK}/analysis.md", cwd=EXP)
