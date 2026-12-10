"""Kaggle runner for experiment 2, memories J, K and L (DESIGN, enm. 8-dic).

Clones the public repo at the experiment branch, trains the three memories on
data/exp2_pairs.jsonl (exp2_train.py, one T4), then runs arms J, K and L of the harness on
the 80 blog questions with the executive and judge on OpenRouter (key from the notebook
secret OPENROUTER_API_KEY). Output in /kaggle/working: mem_<arm>/ (checkpoints per epoch,
train_meta.json), exp2_jkl.jsonl, analysis.md and the logs.
"""
import atexit
import json
import os
import subprocess
import sys

MODE = "full"  # "smoke": 200 pairs, 1 epoch, 5 questions, 1 rep
BRANCH = "exp/memo-design-review"
REPO = "https://github.com/JaviMaligno/personal-website.git"
WORK = "/kaggle/working"
EXP = f"{WORK}/repo/experiments/memory-as-a-model"
ARMS = ["J", "K", "L"]


def sh(cmd, **kw):
    print("+", cmd, flush=True)
    subprocess.run("set -o pipefail; " + cmd, shell=True, check=True, executable="/bin/bash", **kw)


from kaggle_secrets import UserSecretsClient  # noqa: E402

os.environ["OPENROUTER_API_KEY"] = UserSecretsClient().get_secret("OPENROUTER_API_KEY")

sh(f"git clone --depth 1 --branch {BRANCH} {REPO} {WORK}/repo")
sh(f"{sys.executable} -m pip install -q rank_bm25 peft bitsandbytes")
# the image ships torchao 0.10; current peft refuses any torchao below 0.16 and LoRA does not use it
sh(f"{sys.executable} -m pip uninstall -y -q torchao")
# a failed run would otherwise leave the 2 GB clone in the output
atexit.register(lambda: subprocess.run(["rm", "-rf", f"{WORK}/repo"]))

pairs = f"{EXP}/data/exp2_pairs.jsonl"
if MODE == "smoke":
    sh(f"head -n 200 {pairs} > {WORK}/pairs_smoke.jsonl")
    pairs = f"{WORK}/pairs_smoke.jsonl"
    sh(f"sed -i 's/^EPOCHS = 3/EPOCHS = 1/' exp2_train.py", cwd=EXP)

last = "epoch1" if MODE == "smoke" else "epoch3"
for arm in ARMS:
    out = f"{WORK}/mem_{arm}"
    if os.path.exists(f"{out}/train_meta.json"):
        continue
    # J, K: one GPU (on "T4 x2" the Trainer would split each batch over both and double the
    # batch); L: both, its layers split between them (exp2_train.py, ARMS["L"]["gpus"])
    gpus = "0,1" if arm == "L" else "0"
    sh(f"CUDA_VISIBLE_DEVICES={gpus} {sys.executable} exp2_train.py --arm {arm} --pairs {pairs} --out {out} "
       f"2>&1 | tee {WORK}/train_{arm}.log", cwd=EXP)

base = json.load(open(f"{EXP}/models_kaggle.json"))
mem = {"transport": "local_hf", "max_batch": 32, "max_tokens": 128, "params": {}}
models = {"executive": base["executive"], "judge": base["judge"],
          "memory_J": {**mem, "model": f"{WORK}/mem_J/{last}"},
          "memory_K": {**mem, "model": "Qwen/Qwen2.5-1.5B-Instruct",
                       "adapter": f"{WORK}/mem_K/{last}/adapter"},
          "memory_L": {**mem, "model": f"{WORK}/mem_L/{last}"}}
json.dump(models, open(f"{EXP}/models_kaggle_exp2.json", "w"), indent=1)

args = ["--bench", "blog", "--arms", ",".join(ARMS), "--workers", "32", "--max-calls", "40000",
        "--models", "models_kaggle_exp2.json", "--out", f"{WORK}/exp2_jkl.jsonl"]
args += ["--pilot", "5", "--reps", "1"] if MODE == "smoke" else ["--reps", "3"]
sh(f"{sys.executable} run.py {' '.join(args)} 2>&1 | tee {WORK}/run.log", cwd=EXP)
sh(f"{sys.executable} analyze.py {WORK}/exp2_jkl.jsonl 2>&1 | tee {WORK}/analysis.md", cwd=EXP)
