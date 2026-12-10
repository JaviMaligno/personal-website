"""Kaggle runner for experiment 3, the pre-update gate: memory L v1 through the protocol.

Mounts the output of the experiment-2 kernel (the trained memories, as a kernel source),
clones the public repo at the experiment branch and runs arm L with mem_L/epoch3 on the
exp3_v1 questions (direct and derived question of every edit, gold = the old value), 3 reps,
executive and judge on OpenRouter (notebook secret OPENROUTER_API_KEY). The edits kept for
experiment 3 are those this run answers with the old value. Output in /kaggle/working:
exp3_gate.jsonl, analysis.md and run.log.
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


from kaggle_secrets import UserSecretsClient  # noqa: E402

os.environ["OPENROUTER_API_KEY"] = UserSecretsClient().get_secret("OPENROUTER_API_KEY")

found = glob.glob("/kaggle/input/**/mem_L/epoch3/config.json", recursive=True)
assert found, sorted(glob.glob("/kaggle/input/*/*"))[:50]
model = found[0].rsplit("/", 1)[0]

sh(f"git clone --depth 1 --branch {BRANCH} {REPO} {WORK}/repo")
sh(f"{sys.executable} -m pip install -q rank_bm25")
atexit.register(lambda: subprocess.run(["rm", "-rf", f"{WORK}/repo"]))

base = json.load(open(f"{EXP}/models_kaggle.json"))
models = {"executive": base["executive"], "judge": base["judge"],
          "memory_L": {"transport": "local_hf", "max_batch": 32, "max_tokens": 128,
                       "params": {}, "model": model}}
json.dump(models, open(f"{EXP}/models_kaggle_exp3.json", "w"), indent=1)

args = ["--bench", "exp3_v1", "--arms", "L", "--workers", "32", "--max-calls", "20000",
        "--models", "models_kaggle_exp3.json", "--reps", "3", "--out", f"{WORK}/exp3_gate.jsonl"]
sh(f"CUDA_VISIBLE_DEVICES=0 {sys.executable} run.py {' '.join(args)} 2>&1 | tee {WORK}/run.log",
   cwd=EXP)
sh(f"{sys.executable} analyze.py {WORK}/exp3_gate.jsonl 2>&1 | tee {WORK}/analysis.md", cwd=EXP)
