"""Kaggle runner for arms D and F of experiment 1 (DESIGN enm. 7-dic).

Clones the public repo at the experiment branch, rebuilds the corpora from the HippoRAG 2
release, checks that the question sample matches the committed one, and runs the harness
with Qwen2.5-1.5B-Instruct in-process on the GPU (local_transport.py) and the executive
and judge on OpenRouter. The OpenRouter key comes from the notebook secret
OPENROUTER_API_KEY. Output: /kaggle/working/exp1_df.jsonl and run.log.
"""
import os
import subprocess
import sys

MODE = "smoke"  # "smoke": 5 questions per bench, 1 rep; "full": the whole sample, 3 reps
BRANCH = "exp/memo-design-review"
REPO = "https://github.com/JaviMaligno/personal-website.git"
WORK = "/kaggle/working"
EXP = f"{WORK}/repo/experiments/memory-as-a-model"


def sh(cmd, **kw):
    print("+", cmd, flush=True)
    subprocess.run("set -o pipefail; " + cmd, shell=True, check=True, executable="/bin/bash", **kw)


from kaggle_secrets import UserSecretsClient  # noqa: E402

os.environ["OPENROUTER_API_KEY"] = UserSecretsClient().get_secret("OPENROUTER_API_KEY")

sh(f"git clone --depth 1 --branch {BRANCH} {REPO} {WORK}/repo")
sh(f"{sys.executable} -m pip install -q rank_bm25")
sh(f"{sys.executable} prepare_data.py > {WORK}/prepare.log", cwd=EXP)
# prepare_data.py rewrites the manifests: they must come out identical to the committed ones
sh("git diff --exit-code -- data/sample.json data/musique_docs.json data/narrativeqa_chunks.json",
   cwd=EXP)

args = ["--arms", "D,F", "--bench", "musique,narrativeqa", "--workers", "32",
        "--max-calls", "60000", "--models", "models_kaggle.json",
        "--out", f"{WORK}/exp1_df.jsonl"]
args += ["--pilot", "5", "--reps", "1"] if MODE == "smoke" else ["--reps", "3"]
sh(f"{sys.executable} run.py {' '.join(args)} 2>&1 | tee {WORK}/run.log", cwd=EXP)
sh(f"{sys.executable} analyze.py {WORK}/exp1_df.jsonl 2>&1 | tee {WORK}/analysis.md", cwd=EXP)
sh(f"rm -rf {WORK}/repo")
