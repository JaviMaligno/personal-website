"""OpenAI-compatible chat client for OpenRouter, plus a deterministic fake for tests.

One HTTP request per attempt. HTTP 429 is retried later with the same request and the
number of retries is recorded; nothing else is retried. The key is read from the file
named in models.json (`key_file`) and is never logged: it is redacted from any response
text or error detail before it is returned.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import time
import urllib.error
import urllib.request

HERE = Path(__file__).parent


def load_models(path=HERE / "models.json"):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def approx_tokens(text):
    return max(1, len(text) // 4)


class OpenRouterTransport:
    def __init__(self, timeout=600, max_429_retries=6):
        self.timeout = timeout
        self.max_429_retries = max_429_retries

    def _key(self, cfg):
        if "key_env" in cfg:  # Kaggle: the key comes from a notebook secret, never a file
            return os.environ[cfg["key_env"]].strip()
        if cfg.get("key_file") is None and "key_file" in cfg:  # local vLLM server
            return "EMPTY"
        return Path(cfg.get("key_file", "~/.openrouter-key")).expanduser().read_text().strip()

    def chat(self, cfg, messages, temperature, tag=None):
        res = self._once(cfg, messages, temperature)
        retries = 0
        while res.get("error", "").startswith("HTTP 429") and retries < self.max_429_retries:
            time.sleep(min(120, 10 * 2 ** retries))
            retries += 1
            res = self._once(cfg, messages, temperature)
        res["rate_limit_retries"] = retries
        return res

    def _once(self, cfg, messages, temperature):
        start = time.monotonic()
        key = ""
        try:
            key = self._key(cfg)
            body = {"model": cfg["model"], "messages": messages, "temperature": temperature,
                    "max_tokens": cfg.get("max_tokens", 4096), **cfg.get("params", {})}
            req = urllib.request.Request(
                cfg["endpoint"], method="POST", data=json.dumps(body).encode(),
                headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"})
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                data = json.loads(r.read().decode().replace(key, "[REDACTED]"))
            if "error" in data and "choices" not in data:
                raise RuntimeError(json.dumps(data["error"])[:500])
            choice = data["choices"][0]
            return {"status": "ok", "text": choice["message"].get("content") or "",
                    "finish_reason": choice.get("finish_reason"),
                    "provider": data.get("provider"), "model": data.get("model"),
                    "usage": data.get("usage", {}), "response_id": data.get("id"),
                    "latency_s": round(time.monotonic() - start, 2)}
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode(errors="replace")[:500]
            if key:
                detail = detail.replace(key, "[REDACTED]")
            return {"status": "http_error", "error": f"HTTP {exc.code}: {detail}",
                    "latency_s": round(time.monotonic() - start, 2)}
        except (urllib.error.URLError, TimeoutError, OSError, KeyError, IndexError,
                ValueError, RuntimeError) as exc:
            msg = f"{type(exc).__name__}: {exc}"[:500]
            if key:
                msg = msg.replace(key, "[REDACTED]")
            return {"status": "error", "error": msg,
                    "latency_s": round(time.monotonic() - start, 2)}


class FakeTransport:
    """Deterministic canned responses keyed by the call's tag (prompt kind).

    `script` overrides the default behaviour per tag: a callable(messages, n) -> str, where
    n counts previous calls with that tag in the current question (reset()). Usage tokens are
    approximated from text length so token figures reflect real prompt sizes.
    """

    def __init__(self, script=None):
        self.script = script or {}
        self.calls = []
        self.counts = {}

    def reset(self):
        self.counts = {}

    def chat(self, cfg, messages, temperature, tag=None):
        n = self.counts.get(tag, 0)
        self.counts[tag] = n + 1
        prompt = "\n".join(m["content"] for m in messages)
        fn = self.script.get(tag) or DEFAULT_SCRIPT.get(tag) or (lambda m, n: "ok")
        text = fn(messages, n)
        self.calls.append({"tag": tag, "temperature": temperature, "model": cfg["model"]})
        p, c = approx_tokens(prompt), approx_tokens(text)
        return {"status": "ok", "text": text, "finish_reason": "stop", "provider": "fake",
                "model": cfg["model"], "usage": {"prompt_tokens": p, "completion_tokens": c,
                                                 "total_tokens": p + c},
                "response_id": f"fake-{len(self.calls)}", "latency_s": 0.0,
                "rate_limit_retries": 0}


def _h(messages):
    return int(hashlib.sha1(messages[-1]["content"].encode()).hexdigest(), 16)


def _question(messages):
    m = re.search(r"QUESTION:\s*(.+)", messages[-1]["content"])
    return m.group(1).strip() if m else "the question"


DEFAULT_SCRIPT = {
    "closed_book": lambda m, n: "Answer: fake closed-book answer",
    "single_pass": lambda m, n: "Answer: fake single-pass answer",
    "stage1": lambda m, n: json.dumps({"needs_memory": True, "direct_answer": None,
                                       "subquery": f"What is the context of: {_question(m)}"}),
    # Searches twice, then confirms the entity on the third step.
    "stage2": lambda m, n: json.dumps(
        {"last_answer": {"candidate": "Entity X", "corroborated": n >= 1},
         "entity_status": "confirmed" if n >= 2 else "searching",
         "entity": "Entity X", "subquery": None if n >= 2 else f"Who is involved? (step {n + 1})"}),
    # Asks once, then reports the answer found.
    "stage3": lambda m, n: json.dumps(
        {"entity_correct": True, "replacement_entity": None, "answer_found": n >= 1,
         "subquery": None if n >= 1 else "What is the attribute of Entity X?"}),
    "final": lambda m, n: "Answer: fake final answer",
    "judge": lambda m, n: json.dumps({"verdict": "correct" if _h(m) % 2 else "incorrect"}),
}
