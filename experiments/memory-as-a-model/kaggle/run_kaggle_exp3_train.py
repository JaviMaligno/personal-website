"""Kaggle runner for experiment 3, the trained update arms (no API calls).

PART = "O": memory L retrained from the base model on all v2 pairs (data/exp3_pairs_v2.jsonl).
PART = "PQ": needs the experiment-2 kernel's output as a kernel source (memory L v1):
  P = memory L v1 fine-tuned on the v2 pairs of the edited articles (data/exp3_pairs_v2_edited.jsonl);
  Q = memory L v1 merged by TIES (rho 0.3) with a memory trained from the base on those pairs.
Same recipe as experiment 2's L (exp2_train.py: full fine-tune, 3 epochs, effective batch 32,
two T4s), only the third epoch kept.
PART = "R": needs the experiment-2 kernel (memory L v1) and the PQ kernel (stored arm Q) as kernel
  sources: retrains the memory of the edits (its weights were deleted after the Q merge), measures
  the two task vectors and the merge (exp3_ties_diag.py -> ties_diag.json), and writes arm R =
  the TIES merge with the two vectors equalized in norm tensor by tensor (mem_R). Output in /kaggle/working: mem_O/ or mem_P/, mem_Qedit/,
mem_Q/, with train_meta.json, and the logs.
"""
import glob
import subprocess
import sys

PART = "O"
BRANCH = "exp/memo-design-review"
REPO = "https://github.com/JaviMaligno/personal-website.git"
WORK = "/kaggle/working"
EXP = f"{WORK}/repo/experiments/memory-as-a-model"
BASE = "Qwen/Qwen2.5-1.5B-Instruct"


def sh(cmd, **kw):
    print("+", cmd, flush=True)
    subprocess.run("set -o pipefail; " + cmd, shell=True, check=True, executable="/bin/bash", **kw)


def train(name, pairs, init=None):
    out = f"{WORK}/mem_{name}"
    extra = f" --init {init}" if init else ""
    sh(f"CUDA_VISIBLE_DEVICES=0,1 {sys.executable} exp2_train.py --arm L --pairs {pairs} "
       f"--out {out} --keep-last{extra} 2>&1 | tee {WORK}/train_{name}.log", cwd=EXP)
    return f"{out}/epoch3"


sh(f"git clone --depth 1 --branch {BRANCH} {REPO} {WORK}/repo")
sh(f"{sys.executable} -m pip install -q bitsandbytes")
try:
    if PART == "O":
        train("O", f"{EXP}/data/exp3_pairs_v2.jsonl")
    elif PART == "R":
        v1 = glob.glob("/kaggle/input/**/mem_L/epoch3/config.json", recursive=True)[0].rsplit("/", 1)[0]
        q = glob.glob("/kaggle/input/**/mem_Q/config.json", recursive=True)[0].rsplit("/", 1)[0]
        qedit = train("Qedit", f"{EXP}/data/exp3_pairs_v2_edited.jsonl")
        sh(f"{sys.executable} exp3_ties_diag.py --base {BASE} --a {v1} --b {qedit} --q {q} "
           f"--out {WORK}/ties_diag.json 2>&1 | tee {WORK}/ties_diag.log", cwd=EXP)
        sh(f"{sys.executable} exp3_merge.py --base {BASE} --models {v1} {qedit} --equalize "
           f"--out {WORK}/mem_R 2>&1 | tee {WORK}/merge_R.log", cwd=EXP)
        sh(f"rm -rf {WORK}/mem_Qedit/epoch3/*.safetensors")  # disk; mem_R holds the merge
    else:
        found = glob.glob("/kaggle/input/**/mem_L/epoch3/config.json", recursive=True)
        assert found, sorted(glob.glob("/kaggle/input/*/*"))[:50]
        v1 = found[0].rsplit("/", 1)[0]
        edited = f"{EXP}/data/exp3_pairs_v2_edited.jsonl"
        train("P", edited, init=v1)
        qedit = train("Qedit", edited)
        sh(f"{sys.executable} exp3_merge.py --base {BASE} --models {v1} {qedit} "
           f"--out {WORK}/mem_Q 2>&1 | tee {WORK}/merge_Q.log", cwd=EXP)
        sh(f"rm -rf {WORK}/mem_Qedit/epoch3/*.safetensors")  # disk; mem_Q holds the merge
finally:
    subprocess.run(["rm", "-rf", f"{WORK}/repo"])
