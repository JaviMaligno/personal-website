"""Kaggle runner for experiment 3, step 0: probe the v1 memory L on its training facts.

Mounts the output of the experiment-2 kernel (the trained memories, as a kernel source),
clones the public repo at the experiment branch and runs exp3_probe.py with mem_L/epoch3.
No API calls. Output in /kaggle/working: exp3_probe_L.jsonl and probe.log.
"""
import glob
import subprocess
import sys

BRANCH = "exp/memo-design-review"
REPO = "https://github.com/JaviMaligno/personal-website.git"
WORK = "/kaggle/working"
EXP = f"{WORK}/repo/experiments/memory-as-a-model"


def sh(cmd, **kw):
    print("+", cmd, flush=True)
    subprocess.run("set -o pipefail; " + cmd, shell=True, check=True, executable="/bin/bash", **kw)


found = glob.glob("/kaggle/input/**/mem_L/epoch3/config.json", recursive=True)
print("memory L:", found, flush=True)
assert found, sorted(glob.glob("/kaggle/input/*/*"))[:50]
model = found[0].rsplit("/", 1)[0]

sh(f"git clone --depth 1 --branch {BRANCH} {REPO} {WORK}/repo")
try:
    sh(f"CUDA_VISIBLE_DEVICES=0 {sys.executable} exp3_probe.py --model {model} "
       f"--out {WORK}/exp3_probe_L.jsonl 2>&1 | tee {WORK}/probe.log", cwd=EXP)
finally:
    subprocess.run(["rm", "-rf", f"{WORK}/repo"])
