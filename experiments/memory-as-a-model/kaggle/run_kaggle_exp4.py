"""Kaggle runner for experiment 4 (P8): the untrained base models as the memory.

Clones the public repo at the experiment branch and runs arms J0 (Qwen2.5-0.5B-Instruct) and
L0 (Qwen2.5-1.5B-Instruct), the base models of J and L with no training, on the 80 blog
questions, 3 reps, with the same executive and judge on OpenRouter (key from the notebook
secret OPENROUTER_API_KEY). Nothing is trained. Output in /kaggle/working: exp4_base.jsonl,
analysis.md and run.log.
"""
import atexit
import json
import os
import subprocess
import sys

MODE = "full"  # "smoke": 5 questions, 1 rep
BRANCH = "exp/memo-design-review"
REPO = "https://github.com/JaviMaligno/personal-website.git"
WORK = "/kaggle/working"
EXP = f"{WORK}/repo/experiments/memory-as-a-model"
ARMS = ["J0", "L0"]


def sh(cmd, **kw):
    print("+", cmd, flush=True)
    subprocess.run("set -o pipefail; " + cmd, shell=True, check=True, executable="/bin/bash", **kw)


from kaggle_secrets import UserSecretsClient  # noqa: E402

os.environ["OPENROUTER_API_KEY"] = UserSecretsClient().get_secret("OPENROUTER_API_KEY")

sh(f"git clone --depth 1 --branch {BRANCH} {REPO} {WORK}/repo")
sh(f"{sys.executable} -m pip install -q rank_bm25")
atexit.register(lambda: subprocess.run(["rm", "-rf", f"{WORK}/repo"]))

base = json.load(open(f"{EXP}/models_kaggle.json"))
mem = {"transport": "local_hf", "max_batch": 32, "max_tokens": 128, "params": {}}
models = {"executive": base["executive"], "judge": base["judge"],
          "memory_J0": {**mem, "model": "Qwen/Qwen2.5-0.5B-Instruct"},
          "memory_L0": {**mem, "model": "Qwen/Qwen2.5-1.5B-Instruct"}}
json.dump(models, open(f"{EXP}/models_kaggle_exp4.json", "w"), indent=1)

args = ["--bench", "blog", "--arms", ",".join(ARMS), "--workers", "32", "--max-calls", "30000",
        "--models", "models_kaggle_exp4.json", "--out", f"{WORK}/exp4_base.jsonl"]
args += ["--pilot", "5", "--reps", "1"] if MODE == "smoke" else ["--reps", "3"]
sh(f"CUDA_VISIBLE_DEVICES=0 {sys.executable} run.py {' '.join(args)} 2>&1 | tee {WORK}/run.log",
   cwd=EXP)
sh(f"{sys.executable} analyze.py {WORK}/exp4_base.jsonl 2>&1 | tee {WORK}/analysis.md", cwd=EXP)
