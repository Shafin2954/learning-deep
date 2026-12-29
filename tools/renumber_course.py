#!/usr/bin/env python3
"""Shift the chapters of a course after one of them was split, and fix every reference to them.

    python3 tools/renumber_course.py courses/<slug> --from 2 --by 3 [--dry-run]
    python3 tools/renumber_course.py courses/<slug> --map 6:7,7:9,8:11      # several splits at once

Every chapter numbered FROM or higher moves up by BY: file name, `chapter:` and `order:` fields, and each
"ch. N", "ch. 4–6" or "ch. 3, 10, 12" in the course. Old addresses are added to web/redirects.json.

- Run it BEFORE adding the new chapter files, or list them with --skip so they are left alone.
- A reference that names another course ("Bayesian ML ch. 12") and everything under "## References"
  (book chapters) is left alone.
- References to the chapter that was split, and references from other courses, are printed for you to fix.
"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OTHER = re.compile(r"(ML|Systems|LLMs|MLOps|Learning|Models|Architectures|Transformers|Vision|Forecasting|Statistics|EDA|Work|Design|Optimization\*{0,2})[ ,(]+$")
REF = re.compile(r"\b((?:[Cc]h\.|[Cc]hapters?)\s)(\d+)((?:(?:[–-]|, | and )\d+)*)")

ap = argparse.ArgumentParser()
ap.add_argument("course", type=Path)
ap.add_argument("--from", dest="start", type=int, default=0)
ap.add_argument("--by", type=int, default=0)
ap.add_argument("--map", default="", help="old:new pairs, comma separated, instead of --from and --by")
ap.add_argument("--skip", nargs="*", default=[], help="file names that already use the new numbers")
ap.add_argument("--dry-run", action="store_true")
a = ap.parse_args()
slug = a.course.resolve().name
TITLE = re.search(rf"'{slug}':\s*'([^']+)'", (ROOT / "web/lib/courseNames.ts").read_text())[1]


MAP = {int(k): int(v) for k, v in (p.split(":") for p in a.map.split(",") if p)}


def shift(n):
    if MAP:
        return MAP.get(n, n)
    return n + a.by if n >= a.start else n


def fix(text, name):
    body, sep, refs = text.partition("\n## References\n")

    def sub(m):
        if OTHER.search(body[max(0, m.start() - 30):m.start()]):
            print(f"  other course, kept: {name}: {body[max(0, m.start() - 25):m.end()]!r}")
            return m[0]
        if a.start and a.start - 1 in map(int, re.findall(r"\d+", m[2] + m[3])):
            print(f"  CHECK split chapter: {name}: {body[max(0, m.start() - 70):m.end()]!r}")
        return m[1] + re.sub(r"\d+", lambda k: str(shift(int(k[0]))), m[2] + m[3])

    return REF.sub(sub, body) + sep + refs


moves = []
for p in sorted(a.course.glob("*.mdx"), reverse=True):
    if p.name in a.skip:
        continue
    n = int(p.name[:2])
    new = f"{shift(n):02d}{p.name[2:]}"
    text = fix(p.read_text(), p.name)
    text = re.sub(r"^chapter: .*$", f"chapter: {new[:-4]}", text, count=1, flags=re.M)
    text = re.sub(r"^order: .*$", f"order: {shift(n)}", text, count=1, flags=re.M)
    if not a.dry_run:
        p.write_text(text)
        if new != p.name:
            p.rename(p.with_name(new))
    if new != p.name:
        moves.append((p.stem, new[:-4]))

for q in sorted((ROOT / "courses").glob("*/*")):
    if q.parent.name != slug and q.suffix in (".mdx", ".md"):
        for line in q.read_text().split("\n"):
            for m in re.finditer(re.escape(TITLE) + r"\W{0,6}ch\. ?[\d–, -]+", line):
                print(f"  CHECK other course: {q.relative_to(ROOT)}: {m[0]}")

rd = ROOT / "web/redirects.json"
table = json.loads(rd.read_text()) if rd.exists() else {}
for old, new in moves:
    for k, v in table.items():                       # an older address follows its chapter to the newest one
        if v == f"/{slug}/{old}":
            table[k] = f"/{slug}/{new}"
    table[f"/{slug}/{old}"] = f"/{slug}/{new}"
table = {k: v for k, v in table.items() if k != v}
if not a.dry_run:
    rd.write_text(json.dumps(dict(sorted(table.items())), indent=2) + "\n")
print(f"{len(moves)} chapters moved")
