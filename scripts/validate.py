#!/usr/bin/env python3
"""Check the daily content files. Usage: validate.py [--catalog]"""
import json, re, sys, os, datetime

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content")
CATS = {"dev", "arts", "learn", "work", "mind"}
errors = []


def err(msg):
    errors.append(msg)


def norm(t):
    return re.sub(r"[^a-z0-9]", "", t.lower().replace("the ", ""))


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


builtin = load(os.path.join(ROOT, "builtin.json"))
index = load(os.path.join(ROOT, "index.json"))
days = sorted(f[:-5] for f in os.listdir(os.path.join(ROOT, "days")) if f.endswith(".json"))

if "--catalog" in sys.argv:
    print("Books already used (do not repeat):")
    for c in builtin["cards"]:
        print(f"  {c['title']} — {c['author']}")
    for d in days:
        for c in load(os.path.join(ROOT, "days", d + ".json")).get("cards", []):
            print(f"  {c['title']} — {c['author']}  [{d}]")
    print("\nRead themes used:")
    for r in builtin["reads"]:
        print(f"  {r['title']} — {r['theme']}  [built-in]")
    for d in days:
        for r in load(os.path.join(ROOT, "days", d + ".json")).get("reads", []):
            print(f"  {r['title']} — {r['sub']}  [{d}]")
    sys.exit(0)

seen = {norm(c["title"]): "built-in" for c in builtin["cards"]}
read_ids = {r["id"] for r in builtin["reads"]}
index_dates = [d["date"] for d in index.get("days", [])]
if index_dates != sorted(index_dates) or len(set(index_dates)) != len(index_dates):
    err("index.json: dates must be unique and in ascending order")
for d in days:
    if d not in index_dates:
        err(f"index.json: missing entry for {d}")
for entry in index.get("days", []):
    if entry["date"] not in days:
        err(f"index.json: {entry['date']} has no day file")

for d in days:
    try:
        datetime.date.fromisoformat(d)
    except ValueError:
        err(f"{d}.json: file name must be YYYY-MM-DD.json")
    data = load(os.path.join(ROOT, "days", d + ".json"))
    where = f"days/{d}.json"
    if data.get("date") != d:
        err(f"{where}: 'date' must be {d}")
    cards = data.get("cards", [])
    if len(cards) != 3:
        err(f"{where}: needs exactly 3 cards, has {len(cards)}")
    if len({c.get("cat") for c in cards}) < 2:
        err(f"{where}: cards should use at least two different cat values")
    for i, c in enumerate(cards):
        w = f"{where} card {i + 1}"
        for k in ("title", "author", "origin", "era", "cat", "learnings", "try"):
            if not c.get(k):
                err(f"{w}: missing '{k}'")
        if c.get("cat") not in CATS:
            err(f"{w}: cat must be one of {sorted(CATS)}")
        ls = c.get("learnings", [])
        if len(ls) != 3:
            err(f"{w}: needs exactly 3 learnings")
        for l in ls:
            if len(l.split()) > 22:
                err(f"{w}: learning over 22 words: {l[:40]}…")
            if '"' in l or "“" in l:
                err(f"{w}: learnings must not contain quotations")
        key = norm(c.get("title", ""))
        if key in seen:
            err(f"{w}: '{c.get('title')}' was already used ({seen[key]})")
        seen[key] = d
    reads = data.get("reads", [])
    if len(reads) != 1:
        err(f"{where}: needs exactly 1 read, has {len(reads)}")
    entry = next((e for e in index.get("days", []) if e["date"] == d), None)
    if entry and entry.get("reads") != [r.get("id") for r in reads]:
        err(f"index.json: reads for {d} must be {[r.get('id') for r in reads]}")
    for r in reads:
        w = f"{where} read '{r.get('id')}'"
        for k in ("id", "cat", "title", "sub", "books", "sections"):
            if not r.get(k):
                err(f"{w}: missing '{k}'")
        if not re.fullmatch(r"[a-z0-9-]+", r.get("id", "")):
            err(f"{w}: id must use a-z, 0-9 and hyphens")
        if r.get("id") in read_ids:
            err(f"{w}: id already used")
        read_ids.add(r.get("id"))
        if r.get("cat") not in CATS or r.get("scene", r.get("cat")) not in CATS:
            err(f"{w}: cat and scene must be one of {sorted(CATS)}")
        secs = r.get("sections", [])
        if not 8 <= len(secs) <= 11:
            err(f"{w}: needs 8–11 sections, has {len(secs)}")
        if any(not isinstance(s, list) or len(s) < 2 for s in secs):
            err(f"{w}: each section is [heading, paragraph, ...]")
        words = sum(len(" ".join(s[1:]).split()) for s in secs if isinstance(s, list))
        if not 1900 <= words <= 2300:
            err(f"{w}: {words} words; needs 1,900–2,300")
        if not 5 <= len(r.get("books", [])) <= 7:
            err(f"{w}: needs 5–7 books")

if errors:
    print("FAILED:")
    print("\n".join("  - " + e for e in errors))
    sys.exit(1)
print(f"OK: {len(days)} day files, {sum(1 for _ in seen) - len(builtin['cards'])} new cards, {len(read_ids) - len(builtin['reads'])} new reads")
