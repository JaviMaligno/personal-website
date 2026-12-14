"""Experiment 2: train the memories J, K and L on the generated pairs (Kaggle T4).

  python exp2_train.py --arm J --pairs data/exp2_pairs.jsonl --out /kaggle/working/mem_J

Supervised fine-tuning question -> answer with the loss on the answer tokens only, no
source document (MeMo sec. 4.2). Hyperparameters from the paper (sec. 5(b), appendices F
and O) except the batch: its effective batch of 256-512 over ~16,000 pairs would give
about 30 steps per epoch, so this uses 32 (declared deviation). One checkpoint per epoch.

  J  Qwen2.5-0.5B-Instruct  full fine-tuning  lr 2e-5
  K  Qwen2.5-1.5B-Instruct  LoRA r 8, alpha 16, dropout 0.05, attention + MLP  lr 2e-4
  L  Qwen2.5-1.5B-Instruct  full fine-tuning, paged 8-bit AdamW, batch 1  lr 2e-5

L does not fit one T4 (fp32 weights and gradients, 6.2 GB each, plus ~3 GB of 8-bit Adam
state, against 14.6 GB): it is split layer-wise over the two T4s of Kaggle's "T4 x2" machine
(naive model parallelism, same recipe, one batch at a time). J and K use one T4.
"""
from __future__ import annotations

import argparse
import inspect
import json
import math
from pathlib import Path

ARMS = {
    "J": {"model": "Qwen/Qwen2.5-0.5B-Instruct", "method": "full", "lr": 2e-5, "batch": 8},
    "K": {"model": "Qwen/Qwen2.5-1.5B-Instruct", "method": "lora", "lr": 2e-4, "batch": 8},
    "L": {"model": "Qwen/Qwen2.5-1.5B-Instruct", "method": "full", "lr": 2e-5, "batch": 1,
          "gpus": 2},
}
EFFECTIVE_BATCH = 32
EPOCHS = 3
MAX_LEN = 512


def load_pairs(path):
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines()
            if line.strip()]


def encode(tok, q, a, max_len=MAX_LEN):
    """Chat-template prompt for the question; labels only on the answer and the end token."""
    prompt = tok.apply_chat_template([{"role": "user", "content": q}], tokenize=False,
                                     add_generation_prompt=True)
    p_ids = tok(prompt, add_special_tokens=False)["input_ids"]
    a_ids = tok(a + tok.eos_token, add_special_tokens=False)["input_ids"]
    ids = (p_ids + a_ids)[:max_len]
    labels = ([-100] * len(p_ids) + a_ids)[:max_len]
    return {"input_ids": ids, "labels": labels}


def collate(batch, pad_id):
    n = max(len(b["input_ids"]) for b in batch)
    import torch
    ids = torch.full((len(batch), n), pad_id, dtype=torch.long)
    labels = torch.full((len(batch), n), -100, dtype=torch.long)
    mask = torch.zeros((len(batch), n), dtype=torch.long)
    for i, b in enumerate(batch):
        k = len(b["input_ids"])
        ids[i, :k] = torch.tensor(b["input_ids"])
        labels[i, :k] = torch.tensor(b["labels"])
        mask[i, :k] = 1
    return {"input_ids": ids, "labels": labels, "attention_mask": mask}


def train(arm, pairs_path, out_dir, seed=0, init=None, keep_last=False):
    import torch
    from transformers import (AutoModelForCausalLM, AutoTokenizer, Trainer, TrainerCallback,
                              TrainingArguments, set_seed)
    cfg = ARMS[arm]
    set_seed(seed)
    tok = AutoTokenizer.from_pretrained(cfg["model"])
    if tok.pad_token_id is None:
        tok.pad_token = tok.eos_token
    data = [encode(tok, p["q"], p["a"]) for p in load_pairs(pairs_path)]
    # fp32 master weights, fp16 autocast (fp16 or bf16 weights break the GradScaler);
    # transformers 5 loads in the checkpoint's dtype (bf16 for Qwen2.5), hence .float()
    # experiment 3, arm P: start from a trained memory (its weights) instead of the base model
    weights = init or cfg["model"]
    if cfg.get("gpus", 1) > 1:  # layers spread evenly; the Trainer sees model parallelism
        model = AutoModelForCausalLM.from_pretrained(weights, dtype=torch.float32,
                                                     device_map="balanced")
        assert len(set(model.hf_device_map.values())) > 1, model.hf_device_map
    else:
        model = AutoModelForCausalLM.from_pretrained(weights).float()
    model.gradient_checkpointing_enable()
    model.config.use_cache = False
    model.enable_input_require_grads()
    if cfg["method"] == "lora":
        from peft import LoraConfig, get_peft_model
        model = get_peft_model(model, LoraConfig(
            r=8, lora_alpha=16, lora_dropout=0.05, bias="none", task_type="CAUSAL_LM",
            target_modules=["q_proj", "k_proj", "v_proj", "o_proj",
                            "gate_proj", "up_proj", "down_proj"]))
    out = Path(out_dir)

    class SaveEpoch(TrainerCallback):
        def on_epoch_end(self, args, state, control, **kw):
            ep = round(state.epoch)
            m = kw["model"]
            dest = out / f"epoch{ep}"
            if cfg["method"] == "lora":
                m.save_pretrained(dest / "adapter")  # merged later, at load time
            else:  # fp16 copy: fp32 checkpoints of three epochs would not fit Kaggle's 20 GB
                m.save_pretrained(dest, safe_serialization=True,
                                  state_dict={k: v.half() for k, v in m.state_dict().items()})
            tok.save_pretrained(dest)
            prev = out / f"epoch{ep - 1}"
            if keep_last and prev.exists():  # experiment 3: only the third epoch is evaluated
                import shutil
                shutil.rmtree(prev)

    # warmup as steps: transformers 5 dropped warmup_ratio (Kaggle, 8 Dec 2026)
    steps = math.ceil(len(data) / EFFECTIVE_BATCH) * EPOCHS
    kwargs = dict(
        output_dir=str(out / "trainer"), num_train_epochs=EPOCHS,
        per_device_train_batch_size=cfg["batch"],
        gradient_accumulation_steps=EFFECTIVE_BATCH // cfg["batch"],
        learning_rate=cfg["lr"], lr_scheduler_type="constant_with_warmup",
        warmup_steps=max(1, round(0.05 * steps)),
        weight_decay=0.01, max_grad_norm=1.0, fp16=True,
        optim="paged_adamw_8bit" if arm == "L" else "adamw_torch",
        logging_steps=25, save_strategy="no", report_to=[], seed=seed,
        group_by_length=True, dataloader_drop_last=False)
    accepted = inspect.signature(TrainingArguments.__init__).parameters
    dropped = sorted(k for k in kwargs if k not in accepted)
    if dropped:  # only efficiency options may go; anything else would change the recipe
        assert set(dropped) <= {"group_by_length"}, dropped
        print("TrainingArguments: dropped unsupported", dropped, flush=True)
    args = TrainingArguments(**{k: v for k, v in kwargs.items() if k in accepted})
    trainer = Trainer(model=model, args=args, train_dataset=data,
                      data_collator=lambda b: collate(b, tok.pad_token_id),
                      callbacks=[SaveEpoch()])
    result = trainer.train()
    meta = {"arm": arm, **cfg, "init": init, "pairs": len(data), "epochs": EPOCHS,
            "effective_batch": EFFECTIVE_BATCH, "train_loss": result.training_loss,
            "runtime_s": result.metrics.get("train_runtime"), "log": trainer.state.log_history}
    (out / "train_meta.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
    return meta


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", required=True, choices=sorted(ARMS))
    ap.add_argument("--pairs", default="data/exp2_pairs.jsonl")
    ap.add_argument("--out", required=True)
    ap.add_argument("--init", default=None, help="start from these weights (experiment 3, arm P)")
    ap.add_argument("--keep-last", action="store_true",
                    help="keep only the latest epoch's checkpoint (disk: experiment 3)")
    args = ap.parse_args(argv)
    meta = train(args.arm, args.pairs, args.out, init=args.init, keep_last=args.keep_last)
    print(json.dumps({k: v for k, v in meta.items() if k != "log"}))


if __name__ == "__main__":
    main()
