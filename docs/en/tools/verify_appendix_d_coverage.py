#!/usr/bin/env python3
"""Structural coverage check: English Appendix D v0.3 against the Russian source.

Run from the repository root:

    python3 docs/en/tools/verify_appendix_d_coverage.py

It compares, section by section (## headings, numbered 0..25):
  * section and subsection numbering (## N. / ### N.M.)
  * number of non-empty text blocks (paragraphs, list items, table rows)
  * number of tables, and rows x columns of every table
  * number of bullet and numbered list items
  * the multiset of numbers (amounts, percentages, years, days; digit
    grouping such as "100 000" / "100,000" is normalized)
  * URLs and reference markers [1]..[15]
  * the English file contains no Cyrillic

The leading blockquote ("> ...") of each file is excluded: the English file
adds a translator header there. Structure only; it cannot judge meaning.
"""
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RU = ROOT / "docs/ru/appendix-d-harmonious-economy-v0.3.md"
EN = ROOT / "docs/en/appendix-d-harmonious-economy-v0.3.md"

CYR = re.compile(r"[Ѐ-ӿ]")
URL = re.compile(r"https?://[^\s)\]]+")
REF = re.compile(r"\[(\d{1,2})\](?!\()")
SEC = re.compile(r"^## (\d+)\. ")
SUB = re.compile(r"^### (\d+\.\d+)\. ")
GROUP = re.compile(r"(?<=\d)[   ,](?=\d{3}(?!\d))")
NUM = re.compile(r"\d+")


def sections(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    out = {"front": []}
    key = "front"
    for line in lines:
        if line.startswith(">"):
            continue
        m = SEC.match(line)
        if m:
            key = int(m.group(1))
            out[key] = []
        out[key].append(line)
    return out


def tables(lines):
    res, cur = [], None
    for line in lines:
        if line.startswith("|"):
            if cur is None:
                cur = []
                res.append(cur)
            if not re.match(r"^\|[\s\-|]+\|$", line):
                cur.append(line.count("|") - 1)
        else:
            cur = None
    return [(len(t), sorted(set(t))) for t in res]


def profile(lines):
    text = "\n".join(lines)
    plain = URL.sub(" ", text)
    plain = re.sub(r"\]\([^)]*\)", "]", plain)  # drop link targets
    return {
        "subsections": [m.group(1) for l in lines if (m := SUB.match(l))],
        "blocks": sum(1 for l in lines if l.strip() and not re.match(r"^\|[\s\-|]+\|$", l)),
        "tables": tables(lines),
        "bullets": sum(1 for l in lines if re.match(r"^\s*[*-] ", l)),
        "numbered": sum(1 for l in lines if re.match(r"^\d+\. ", l)),
        "numbers": Counter(NUM.findall(GROUP.sub("", plain))),
        "urls": sorted(URL.findall(text)),
        "refs": sorted(REF.findall(plain)),
    }


def main():
    ru, en = sections(RU), sections(EN)
    errors = []
    if list(ru) != list(en):
        errors.append(f"section keys differ: RU {list(ru)} EN {list(en)}")
    expected = ["front"] + list(range(26))
    if list(ru) != expected:
        errors.append(f"RU sections not 0..25: {list(ru)}")
    rows = []
    for key in ru:
        if key not in en:
            continue
        a, b = profile(ru[key]), profile(en[key])
        for field in a:
            if a[field] != b[field]:
                if field == "numbers":
                    diff = f"RU-only {dict(a[field] - b[field])} EN-only {dict(b[field] - a[field])}"
                else:
                    diff = f"RU {a[field]} EN {b[field]}"
                errors.append(f"section {key}: {field} differ: {diff}")
        rows.append((key, a["blocks"], b["blocks"], len(a["tables"]), len(b["tables"]),
                     sum(a["numbers"].values()), sum(b["numbers"].values())))
    for n, line in enumerate(EN.read_text(encoding="utf-8").splitlines(), 1):
        if CYR.search(line):
            errors.append(f"EN line {n}: Cyrillic text remains")

    print("section | blocks RU/EN | tables RU/EN | numbers RU/EN")
    for key, br, be, tr, te, nr, ne in rows:
        print(f"{key!s:>7} | {br:>4}/{be:<4} | {tr:>3}/{te:<3} | {nr:>4}/{ne:<4}")
    tot = lambda i: sum(r[i] for r in rows)
    print(f"  total | {tot(1)}/{tot(2)} | {tot(3)}/{tot(4)} | {tot(5)}/{tot(6)}")
    if errors:
        print("\nFAIL")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    print("\nOK: structure, tables, numbers, URLs and references match; no Cyrillic in EN.")


if __name__ == "__main__":
    main()
