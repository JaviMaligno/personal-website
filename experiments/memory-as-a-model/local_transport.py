"""In-process transport for the memory model of arms D and F (Kaggle GPU).

Worker threads call chat() concurrently; one background thread gathers the pending
requests, groups them by temperature and runs them through the model in batches. The
model code is behind `generate_fn(list_of_messages, temperature, max_tokens)`, so the
batching is tested without torch (tests/test_harness.py) and HFGenerator is only built on
the notebook.
"""
from __future__ import annotations

import queue
import threading
import time


class BatchingTransport:
    def __init__(self, generate_fn, max_batch=32, wait_s=0.05):
        self.generate_fn, self.max_batch, self.wait_s = generate_fn, max_batch, wait_s
        self.q = queue.Queue()
        threading.Thread(target=self._loop, daemon=True).start()

    def chat(self, cfg, messages, temperature, tag=None):
        done, box = threading.Event(), {}
        self.q.put((messages, temperature, cfg.get("max_tokens", 128), done, box))
        done.wait()
        return box["res"]

    def _generate(self, batch, temperature, max_tokens):
        """A batch that runs out of GPU memory is split in halves until it fits (exp. 1 v4:
        32 NarrativeQA prompts of ~2,000 tokens did not fit a T4)."""
        try:
            return self.generate_fn(batch, temperature, max_tokens)
        except Exception as exc:
            if len(batch) == 1 or "out of memory" not in str(exc).lower():
                raise
            empty_cache = getattr(self.generate_fn, "empty_cache", None)
            if empty_cache:
                empty_cache()
            half = len(batch) // 2
            return (self._generate(batch[:half], temperature, max_tokens)
                    + self._generate(batch[half:], temperature, max_tokens))

    def _loop(self):
        while True:
            items = [self.q.get()]
            deadline = time.monotonic() + self.wait_s
            while len(items) < self.max_batch:
                left = deadline - time.monotonic()
                if left <= 0:
                    break
                try:
                    items.append(self.q.get(timeout=left))
                except queue.Empty:
                    break
            groups = {}
            for it in items:
                groups.setdefault((it[1], it[2]), []).append(it)
            for (temperature, max_tokens), group in groups.items():
                start = time.monotonic()
                try:
                    outs = self._generate([g[0] for g in group], temperature, max_tokens)
                    for g, (text, usage) in zip(group, outs):
                        g[4]["res"] = {"status": "ok", "text": text, "usage": usage,
                                       "provider": "local", "finish_reason": None,
                                       "latency_s": round(time.monotonic() - start, 2)}
                except Exception as exc:  # reported per call, the loop keeps serving
                    for g in group:
                        g[4]["res"] = {"status": "error", "error": f"{type(exc).__name__}: {exc}"[:500],
                                       "latency_s": round(time.monotonic() - start, 2)}
                for g in group:
                    g[3].set()


class HFGenerator:
    """Qwen2.5-1.5B-Instruct with transformers, fp16, left padding, one GPU."""

    def __init__(self, model_id, device="cuda", adapter=None):
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer
        self.torch = torch
        self.tok = AutoTokenizer.from_pretrained(model_id, padding_side="left")
        model = AutoModelForCausalLM.from_pretrained(model_id, torch_dtype=torch.float16)
        if adapter:  # experiment 2, arm K: LoRA adapter merged into the base at load time
            from peft import PeftModel
            model = PeftModel.from_pretrained(model, adapter).merge_and_unload()
        self.model = model.to(device).eval()
        self.device = device

    def empty_cache(self):
        self.torch.cuda.empty_cache()

    def __call__(self, batch_messages, temperature, max_tokens):
        texts = [self.tok.apply_chat_template(m, tokenize=False, add_generation_prompt=True)
                 for m in batch_messages]
        enc = self.tok(texts, return_tensors="pt", padding=True).to(self.device)
        kw = {"max_new_tokens": max_tokens, "pad_token_id": self.tok.eos_token_id}
        if temperature and temperature > 0:
            kw.update(do_sample=True, temperature=temperature, top_p=1.0)
        else:
            kw.update(do_sample=False)
        with self.torch.no_grad():
            out = self.model.generate(**enc, **kw)
        n_in = enc["input_ids"].shape[1]
        res = []
        for i in range(len(texts)):
            gen = out[i, n_in:]
            prompt_tokens = int(enc["attention_mask"][i].sum())
            completion = int((gen != self.tok.eos_token_id).sum())
            res.append((self.tok.decode(gen, skip_special_tokens=True).strip(),
                        {"prompt_tokens": prompt_tokens, "completion_tokens": completion,
                         "total_tokens": prompt_tokens + completion}))
        return res


_shared = {}
_lock = threading.Lock()


def shared_local_transport(cfg):
    """One transport per model (and adapter) per process, built on first use."""
    key = (cfg["model"], cfg.get("adapter"))
    with _lock:
        if key not in _shared:
            _shared[key] = BatchingTransport(HFGenerator(cfg["model"], device=cfg.get("device", "cuda"),
                                                         adapter=cfg.get("adapter")),
                                             max_batch=cfg.get("max_batch", 32))
        return _shared[key]
