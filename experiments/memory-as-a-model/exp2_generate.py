"""Experiment 2: synthetic question-answer pairs ("reflections") from the frozen blog corpus,
following the five steps of MeMo's algorithm 1 (sec. 4.1). Generator: `claude -p` on the
subscription (DESIGN enm. 8-dic); prompts in prompts/gen*.txt, rewritten from the paper's
description because its own are not public.

  uv run python exp2_generate.py --pilot          # the 10 pilot articles, 3 groups
  uv run python exp2_generate.py --groups data/exp2_groups.json

One article is one chunk (the articles are short). Step outputs are cached per article in
runs/exp2_gen/<slug>/stepN.json, so a run resumes where it stopped; every call's usage is
appended to runs/exp2_gen/calls.jsonl.
"""
from __future__ import annotations

import argparse
import os
import hashlib
import itertools
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import subprocess
import threading
import time

HERE = Path(__file__).parent
from memo_paths import CORPUS as BLOG, RUNS  # noqa: E402
PROMPTS = HERE / "prompts"
GEN_PROMPTS = Path(os.environ["MEMO_GEN_PROMPTS"]) if os.environ.get("MEMO_GEN_PROMPTS") else None
OUT = RUNS / "exp2_gen"
# --version v2 (experiment 3): output in runs/exp3_gen_v2; a step whose inputs no edit touches
# is read from the v1 cache instead of being generated again
FALLBACK = None
AFFECTED = set()
EDITS = {"e": None}
MODEL = "sonnet"
VERIFY_BATCH = 80

PILOT_GROUPS = {
    "wheres-the-ball": ["wheres-the-ball", "wheres-the-ball-2", "wheres-the-ball-3", "wheres-the-ball-4"],
    "edges-of-language": ["perception-edges-of-language", "repetition-edges-of-language",
                          "ciphers-edges-of-language"],
    "memory": ["when-the-fact-stops-being-true", "explicit-state-misremembers",
               "the-memory-that-was-true"],
}

PAIR = {"type": "object", "properties": {"q": {"type": "string"}, "a": {"type": "string"}},
        "required": ["q", "a"]}
PAIRS = {"type": "object", "properties": {"pairs": {"type": "array", "items": PAIR}},
         "required": ["pairs"]}
VERDICTS = {"type": "object", "properties": {"verdicts": {"type": "array", "items": {
    "type": "object", "properties": {
        "index": {"type": "integer"}, "decision": {"enum": ["keep", "rewrite", "discard"]},
        "q": {"type": "string"}, "a": {"type": "string"}},
    "required": ["index", "decision"]}}}, "required": ["verdicts"]}
CROSS = {"type": "object", "properties": {"pairs": {"type": "array", "items": {
    "type": "object", "properties": {"q": {"type": "string"}, "a": {"type": "string"},
                                     "slugs": {"type": "array", "items": {"type": "string"}}},
    "required": ["q", "a", "slugs"]}}}, "required": ["pairs"]}

_log_lock = threading.Lock()


def article(slug):
    raw = (BLOG / f"{slug}.md").read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw.replace("\r\n", "\n"), re.S)
    front, body = (m.group(1), m.group(2)) if m else ("", raw)
    title = re.search(r'^title:\s*"?(.*?)"?\s*$', front, re.M)
    date = re.search(r"^pubDate:\s*(\S+)", front, re.M)
    body = body.strip()
    if EDITS["e"] is not None:
        from exp3_corpus import apply_edits
        body = apply_edits(slug, body, EDITS["e"])
    text = (f"# {title.group(1)}\n\n" if title else "") + body
    return text, date.group(1) if date else "unknown"


def fill(name, **kw):
    own = GEN_PROMPTS / name if GEN_PROMPTS else None  # a replica's wording, file by file
    s = (own if own and own.exists() else PROMPTS / name).read_text(encoding="utf-8")
    for k, v in kw.items():
        s = s.replace("{" + k + "}", v)
    return s


def call(prompt, schema, tag, retries=2):
    cmd = ["claude", "-p", "--model", MODEL, "--tools", "", "--setting-sources", "",
           "--strict-mcp-config", "--disable-slash-commands", "--no-session-persistence",
           "--output-format", "json", "--json-schema", json.dumps(schema)]
    for attempt in range(retries + 1):
        t0 = time.time()
        p = subprocess.run(cmd, input=prompt.encode("utf-8"), capture_output=True, timeout=1800)
        try:
            d = json.loads(p.stdout.decode("utf-8"))
        except json.JSONDecodeError:
            d = {"is_error": True, "result": p.stdout.decode("utf-8", "replace")[-300:]
                 + p.stderr.decode("utf-8", "replace")[-300:]}
        u = d.get("usage", {})
        rec = {"tag": tag, "attempt": attempt, "ok": not d.get("is_error") and d.get("structured_output") is not None,
               "wall_s": round(time.time() - t0, 1), "input_tokens": u.get("input_tokens"),
               "cache_creation": u.get("cache_creation_input_tokens"),
               "cache_read": u.get("cache_read_input_tokens"), "output_tokens": u.get("output_tokens"),
               "ts": time.strftime("%Y-%m-%dT%H:%M:%S")}
        if not rec["ok"]:
            rec["error"] = str(d.get("result"))[:300]
        with _log_lock:
            OUT.mkdir(parents=True, exist_ok=True)
            with (OUT / "calls.jsonl").open("a", encoding="utf-8") as f:
                f.write(json.dumps(rec) + "\n")
        if rec["ok"]:
            return d["structured_output"]
    raise RuntimeError(f"{tag}: {rec.get('error')}")


class OutOfTime(Exception):
    pass


DEADLINE = {"t": None}  # --deadline: no new call starts after this time; done steps are kept


def _affected(slug, step):
    # step 5 callers pass `affected` explicitly; a group step without it is regenerated
    return slug.startswith("_groups/") or slug in AFFECTED


def cached(slug, step, fn, affected=None):
    path = OUT / slug / f"{step}.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    if FALLBACK is not None and not (_affected(slug, step) if affected is None else affected):
        old = FALLBACK / slug / f"{step}.json"
        if old.exists():  # copied, so the v2 folder holds the whole training set
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(old.read_text(encoding="utf-8"), encoding="utf-8")
            return json.loads(path.read_text(encoding="utf-8"))
    if DEADLINE["t"] is not None and time.time() > DEADLINE["t"]:
        raise OutOfTime(f"{slug}/{step}")
    res = fn()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return res


def fmt_pairs(pairs, with_index=False):
    return "\n".join((f"[{i}] " if with_index else "- ") + f"Q: {p['q']} | A: {p['a']}"
                     for i, p in enumerate(pairs))


def per_article(slug):
    text, date = article(slug)
    direct = cached(slug, "step1_direct", lambda: call(
        fill("gen1_direct.txt", slug=slug, date=date, text=text), PAIRS, f"{slug}:1d")["pairs"])
    indirect = cached(slug, "step1_indirect", lambda: call(
        fill("gen1_indirect.txt", slug=slug, date=date, text=text), PAIRS, f"{slug}:1i")["pairs"])
    merged = cached(slug, "step2_merged", lambda: call(
        fill("gen2_consolidate.txt", slug=slug, pairs=fmt_pairs(direct + indirect)), PAIRS,
        f"{slug}:2")["pairs"])
    con = direct + indirect + merged

    def verify():
        out, stats = [], {"keep": 0, "rewrite": 0, "discard": 0, "missing": 0}
        for start in range(0, len(con), VERIFY_BATCH):
            batch = con[start:start + VERIFY_BATCH]
            res = call(fill("gen3_verify.txt", slug=slug, date=date, text=text,
                            pairs=fmt_pairs(batch, with_index=True)), VERDICTS,
                       f"{slug}:3:{start}")["verdicts"]
            seen = {}
            for v in res:
                if isinstance(v.get("index"), int) and 0 <= v["index"] < len(batch):
                    seen[v["index"]] = v
            for i, p in enumerate(batch):
                v = seen.get(i)
                if v is None:
                    stats["missing"] += 1
                    continue
                stats[v["decision"]] += 1
                if v["decision"] == "keep":
                    out.append(p)
                elif v["decision"] == "rewrite" and v.get("q") and v.get("a"):
                    out.append({"q": v["q"], "a": v["a"]})
        return {"pairs": out, "stats": stats}

    ver = cached(slug, "step3_verified", verify)
    ent = cached(slug, "step4_entities", lambda: call(
        fill("gen4_entities.txt", slug=slug, pairs=fmt_pairs(ver["pairs"])), PAIRS,
        f"{slug}:4")["pairs"])
    return {"slug": slug, "direct": len(direct), "indirect": len(indirect), "merged": len(merged),
            "verified": len(ver["pairs"]), "verify_stats": ver["stats"], "entities": len(ent)}


def per_group(name, slugs):
    """Step 5 once per pair of articles in the group and once over the whole group (the
    pilot's single whole-group call gave 52 of 1,259 pairs, where the paper's step 5
    gives most of them)."""
    def lines(subset):
        out = []
        for s in subset:
            ver = json.loads((OUT / s / "step3_verified.json").read_text(encoding="utf-8"))["pairs"]
            ent = json.loads((OUT / s / "step4_entities.json").read_text(encoding="utf-8"))
            out += [f"{s}: {p['q']} => {p['a']}" for p in ver + ent]
        return "\n".join(out)

    subsets = [list(c) for c in itertools.combinations(slugs, 2)]
    if len(slugs) > 2:
        subsets.append(list(slugs))
    pairs = []
    for sub in subsets:
        key = "step5_" + ("all_" + hashlib.sha1(",".join(sub).encode()).hexdigest()[:8]
                          if len(sub) > 2 else "__".join(sub))
        pairs += cached(f"_groups/{name}", key, lambda sub=sub: call(
            fill("gen5_cross.txt", group=f"{name} ({', '.join(sub)})", pairs=lines(sub)),
            CROSS, f"group:{name}:5:{len(sub)}")["pairs"],
            affected=any(s in AFFECTED for s in sub))
    return pairs


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--pilot", action="store_true")
    ap.add_argument("--groups", default=None, help="JSON {group: [slugs]}")
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--version", choices=["v1", "v2"], default="v1",
                    help="v2: experiment 3's edited corpus, output in runs/exp3_gen_v2")
    ap.add_argument("--deadline", type=float, default=None,
                    help="seconds; start no new call after that (run in foreground slices)")
    args = ap.parse_args(argv)
    if args.deadline:
        DEADLINE["t"] = time.time() + args.deadline
    if args.version == "v2":
        global OUT, FALLBACK, AFFECTED
        from exp3_corpus import edited_slugs, load_edits
        EDITS["e"] = load_edits()
        FALLBACK, OUT = OUT, RUNS / "exp3_gen_v2"
        AFFECTED = edited_slugs(EDITS["e"])
    ungrouped = []
    if args.pilot or not args.groups:
        groups = PILOT_GROUPS
    else:  # data/exp2_groups.json: {"groups": {name: [slugs]}, "ungrouped": [slugs]}
        spec = json.loads(Path(args.groups).read_text(encoding="utf-8"))
        groups, ungrouped = spec["groups"], spec.get("ungrouped", [])
    slugs = [s for g in groups.values() for s in g] + ungrouped
    t0 = time.time()
    try:
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            rows = list(pool.map(per_article, slugs))
            sizes = list(pool.map(lambda kv: len(per_group(*kv)), groups.items()))
    except OutOfTime as exc:
        done = sum((OUT / s / "step4_entities.json").exists() for s in slugs)
        print(json.dumps({"stopped_at_deadline": str(exc), "articles_done": done,
                          "articles": len(slugs)}))
        raise SystemExit(3)
    cross = dict(zip(groups, sizes))
    summary = {"articles": rows, "cross_by_group": cross, "wall_s": round(time.time() - t0, 1)}
    (OUT / "summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    total = sum(r["verified"] + r["entities"] for r in rows) + sum(cross.values())
    print(json.dumps({"articles": len(rows), "final_pairs": total, "cross": cross,
                      "wall_s": summary["wall_s"]}))


if __name__ == "__main__":
    main()
