"""Check data/exp3_edits.json, the controlled edits of experiment 3.

Usage: uv run --offline python exp3_check_edits.py [--target 50]

Hard checks (exit 1 on failure):
  - ids unique, at most 2 edits per source article, group is two_article or one_article;
  - every `old` occurs exactly once in its (original) article, and no two windows
    of any edits overlap in the same article, so all edits apply together;
  - after applying every replacement, no sentence touched by an edit still states
    old_value, and new_value is present in every article the edit touches;
  - new_value is not stated in the original text of the articles the edit touches;
  - two_article edits have a derived question that goes through another article the
    edit also changes; one_article edits have derived null and touch one article only;
  - no answer_old equals the answer of one of the 80 eval questions;
  - if runs/exp3_probe_L.jsonl exists, each probe_i is a strictly recalled pair.
The number of edits against --target is reported, not enforced.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

from benchdata import blog_articles

HERE = Path(__file__).parent


def norm(s):
    return " ".join(re.findall(r"[a-z0-9]+", s.lower()))


def sentences_touching(text, a, b):
    """Return the sentence span(s) covering [a, b)."""
    left = max(text.rfind(c, 0, a) for c in ".!?\n") + 1
    rights = [i for i in (text.find(c, b) for c in ".!?\n") if i != -1]
    right = min(rights) if rights else len(text)
    return left, right


def main():
    target = 50
    if "--target" in sys.argv:
        target = int(sys.argv[sys.argv.index("--target") + 1])
    data = json.loads((HERE / "data/exp3_edits.json").read_text(encoding="utf-8"))
    edits = data["edits"]
    arts = {s: b for s, (t, b) in blog_articles().items()}
    errors = []

    ids = [e["id"] for e in edits]
    if len(ids) != len(set(ids)):
        errors.append("duplicate ids")
    for src, n in Counter(e["direct"]["source_slug"] for e in edits).items():
        if n > 2:
            errors.append(f"{src}: {n} edits (max 2)")

    eval_q = json.loads((HERE / "data/exp2_questions.json").read_text(encoding="utf-8"))
    eval_answers = set()
    for q in eval_q["questions"]:
        eval_answers |= {norm(a) for a in [q["answer"], *q.get("aliases", [])]}

    # windows in the original articles
    windows = {}
    for e in edits:
        for r in e["replacements"] + e["extra_replacements"]:
            body = arts[r["slug"]]
            c = body.count(r["old"])
            if c != 1:
                errors.append(f"{e['id']}: old occurs {c} times in {r['slug']}: {r['old'][:60]!r}")
                continue
            a = body.index(r["old"])
            windows.setdefault(r["slug"], []).append((a, a + len(r["old"]), e["id"], r["new"]))
    for slug, ws in windows.items():
        ws.sort()
        for (a1, b1, i1, _), (a2, b2, i2, _) in zip(ws, ws[1:]):
            if a2 < b1:
                errors.append(f"{slug}: windows of {i1} and {i2} overlap")

    # apply everything, tracking where each edit's windows land
    applied, spans = {}, {}
    for slug, ws in windows.items():
        body, out, pos = arts[slug], [], 0
        cursor = 0
        for a, b, eid, new in ws:
            out.append(body[pos:a])
            cursor += a - pos
            spans.setdefault((slug, eid), []).append((cursor, cursor + len(new)))
            out.append(new)
            cursor += len(new)
            pos = b
        out.append(body[pos:])
        applied[slug] = "".join(out)

    for e in edits:
        old, new, eid = e["old_value"], e["new_value"], e["id"]
        slugs = sorted({r["slug"] for r in e["replacements"]})
        if not e["replacements"]:
            errors.append(f"{eid}: no replacements")
        for slug in slugs:
            text = applied[slug]
            if new.lower() not in text.lower():
                errors.append(f"{eid}: new_value {new!r} missing in v2 of {slug}")
            if new.lower() in arts[slug].lower():
                errors.append(f"{eid}: new_value {new!r} already stated in original {slug}")
            touched = [sentences_touching(text, a, b) for a, b in spans.get((slug, eid), [])]
            for m in re.finditer(re.escape(old), text, flags=re.I):
                for l, r in touched:
                    if l <= m.start() < r:
                        errors.append(f"{eid}: {old!r} still in an edited sentence of {slug}: "
                                      f"{text[l:r][:100]!r}")
        if e["direct"]["source_slug"] not in slugs:
            errors.append(f"{eid}: source article not among the replacements")
        group = e.get("group")
        if group not in ("two_article", "one_article"):
            errors.append(f"{eid}: bad group {group!r}")
        if group == "one_article" and (e["derived"] is not None or len(slugs) != 1):
            errors.append(f"{eid}: one_article edit must have derived null and one article")
        if group == "two_article" and e["derived"] is None:
            errors.append(f"{eid}: two_article edit without a derived question")
        if e["derived"] is not None:
            via = e["derived"]["via_slug"]
            if via == e["direct"]["source_slug"] or via not in slugs:
                errors.append(f"{eid}: via_slug {via!r} must be another article the edit changes")
        for part in ("direct", "derived"):
            if e[part] is None:
                continue
            if norm(e[part]["answer_old"]) in eval_answers:
                errors.append(f"{eid}: {part} answer_old is an eval answer")
            if not e[part]["question"].endswith("?"):
                errors.append(f"{eid}: {part} question does not end with '?'")

    probe = HERE / "runs/exp3_probe_L.jsonl"
    if probe.exists():
        rows = {}
        for line in probe.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            rows[r["i"]] = r
        for e in edits:
            r = rows.get(e["probe_i"])
            if r is None or norm(r["a"]) not in norm(r["reply"]) or not norm(r["a"]):
                errors.append(f"{e['id']}: probe_i {e['probe_i']} is not a strictly recalled pair")

    kinds = Counter(e["kind"] for e in edits)
    sources = {e["direct"]["source_slug"] for e in edits}
    print(f"{len(edits)} edits (target {target}), kinds {dict(kinds)}, {len(sources)} source articles")
    for g in ("two_article", "one_article"):
        sub = [e for e in edits if e.get("group") == g]
        print(f"  {g}: {len(sub)} edits, kinds {dict(Counter(e['kind'] for e in sub))}, "
              f"{len({e['direct']['source_slug'] for e in sub})} source articles")
    if len(edits) < target:
        print(f"SHORTFALL: {target - len(edits)} edits below target")
    for err in errors:
        print("ERROR", err)
    print("OK" if not errors else f"{len(errors)} errors")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
