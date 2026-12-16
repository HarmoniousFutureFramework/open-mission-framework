#!/usr/bin/env python3
"""Machine check of English translation coverage against the Russian sources.

Run from the repository root:

    python3 docs/en/appendix-b/verify_coverage.py            # check
    python3 docs/en/appendix-b/verify_coverage.py --write-manifest   # regenerate manifest.csv

Checks (structure only; it cannot judge translation quality):
  Appendix B
    * 40 sphere headings, Index 01..40 in order, 15 pairs each, in both RU and EN
    * 600 unique FMC IDs, FMC-0001..FMC-0600, same order and same sphere in RU and EN
    * Near and Far years identical for every FMC ID (1,200 future events)
    * every EN event cell is non-empty and contains no Cyrillic
    * manifest.csv matches the RU source exactly
  Appendix A
    * FM-A01..FM-A40 present, same Source ID (FMC code) and same Near/Far years as RU
  Main framework
    * numbered sections 0..50 present in RU and EN
"""
import csv
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RU_B = ROOT / "docs/ru/appendix-b-scenario-library.md"
RU_MAIN = ROOT / "docs/ru/open-mission-framework-v1.0.txt"
EN_DIR = ROOT / "docs/en"
EN_B_DIR = EN_DIR / "appendix-b"
EN_B_BATCHES = sorted(EN_B_DIR.glob("batch-*.md"))
EN_MAIN = EN_DIR / "open-mission-framework-v1.0.md"
EN_A = EN_DIR / "appendix-a-future-memory-seed-atlas.md"
MANIFEST = EN_B_DIR / "manifest.csv"

HEAD_RE = re.compile(r"^#### Index (\d{2}) - (.+?) \((\d+) pairs\)\s*$")
ROW_RE = re.compile(r"^\| (FMC-\d{4}) \| (\d{4}): (.*?) \| (\d{4}): (.*?) \|\s*$")
CYR = re.compile(r"[Ѐ-ӿ]")

errors = []


def err(msg):
    errors.append(msg)


def parse_b(paths):
    spheres = []  # (index, title, declared, [rows])
    for p in paths:
        for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            h = HEAD_RE.match(line)
            if h:
                spheres.append([int(h.group(1)), h.group(2), int(h.group(3)), []])
                continue
            if line.startswith("| FMC-"):
                r = ROW_RE.match(line)
                if not r:
                    err(f"{p.name}:{n}: malformed FMC row")
                    continue
                if not spheres:
                    err(f"{p.name}:{n}: FMC row before any sphere heading")
                    continue
                spheres[-1][3].append((r.group(1), r.group(2), r.group(3).strip(), r.group(4), r.group(5).strip(), f"{p.name}:{n}"))
    return spheres


def check_b():
    ru = parse_b([RU_B])
    en = parse_b(EN_B_BATCHES)
    for label, sp in (("RU", ru), ("EN", en)):
        if [s[0] for s in sp] != list(range(1, 41)):
            err(f"{label}: sphere indices are not 01..40 in order: {[s[0] for s in sp]}")
        for idx, title, declared, rows in sp:
            if declared != 15 or len(rows) != 15:
                err(f"{label}: Index {idx:02d} declares {declared}, has {len(rows)} rows (expected 15)")
        ids = [r[0] for s in sp for r in s[3]]
        if ids != [f"FMC-{i:04d}" for i in range(1, 601)]:
            err(f"{label}: FMC IDs are not FMC-0001..FMC-0600 in order")
        if len(set(ids)) != 600:
            err(f"{label}: {len(set(ids))} unique FMC IDs (expected 600)")
    ru_map = {r[0]: (s[0], r[1], r[3]) for s in ru for r in s[3]}
    for s in en:
        for fid, ny, ntext, fy, ftext, loc in s[3]:
            if fid not in ru_map:
                err(f"{loc}: {fid} not in RU source")
                continue
            ridx, rny, rfy = ru_map[fid]
            if ridx != s[0]:
                err(f"{loc}: {fid} under Index {s[0]:02d}, RU has it under {ridx:02d}")
            if (ny, fy) != (rny, rfy):
                err(f"{loc}: {fid} years {ny}/{fy} differ from RU {rny}/{rfy}")
            for t in (ntext, ftext):
                if not t:
                    err(f"{loc}: {fid} has an empty event")
                if CYR.search(t):
                    err(f"{loc}: {fid} still contains Cyrillic")
    return ru, en


def manifest_rows(ru, en):
    batch_of = {}
    for p in EN_B_BATCHES:
        for line in p.read_text(encoding="utf-8").splitlines():
            r = ROW_RE.match(line)
            if r:
                batch_of[r.group(1)] = f"appendix-b/{p.name}"
    rows = []
    for idx, title, _, rs in ru:
        for fid, ny, _, fy, _, _ in rs:
            rows.append([fid, f"{idx:02d}", ny, fy, batch_of.get(fid, "")])
    return rows


def manifest_text(rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["fmc_id", "sphere_index", "near_year", "far_year", "en_file"])
    w.writerows(rows)
    return buf.getvalue()


def check_a():
    ru_txt = RU_MAIN.read_text(encoding="utf-8-sig")
    en_txt = EN_A.read_text(encoding="utf-8")
    ru_a = re.findall(r"^(FM-A\d{2}) — .*?\nSource ID: (FMC-\d{4})\nNear Future · (\d{4})\n.*?\nFar Future · (\d{4})", ru_txt, re.M)
    en_a = re.findall(r"^### (FM-A\d{2}) — .*?\n\*\*Source ID:\*\* (FMC-\d{4})\n\n\*\*Near Future · (\d{4})\*\*\n.*?\n\n\*\*Far Future · (\d{4})\*\*", en_txt, re.M)
    if len(ru_a) != 40:
        err(f"RU Appendix A: parsed {len(ru_a)} scenarios (expected 40)")
    # Closing lines of the source file are English already and must appear verbatim
    # (guards against dropping a last line that has no trailing newline).
    tail = [l.strip() for l in ru_txt.splitlines() if l.strip()][-3:]
    for l in tail:
        if l not in en_txt:
            err(f"Appendix A: closing source line missing in EN: {l!r}")
    if ru_a != en_a:
        missing = set(ru_a) ^ set(en_a)
        err(f"Appendix A mismatch RU vs EN (IDs/source/years): {sorted(missing)[:10]}")
    return len(en_a)


def check_main():
    ru_txt = RU_MAIN.read_text(encoding="utf-8-sig").split("APPENDIX A")[0]
    en_txt = EN_MAIN.read_text(encoding="utf-8")
    ru_secs = []
    for m in re.finditer(r"^(\d{1,2})\. \S", ru_txt, re.M):
        n = int(m.group(1))
        if n == (ru_secs[-1] + 1 if ru_secs else 0):
            ru_secs.append(n)
    en_secs = [int(x) for x in re.findall(r"^## (\d{1,2})\. ", en_txt, re.M)]
    if ru_secs != list(range(51)):
        err(f"RU main: section sequence parsed as {ru_secs}")
    if en_secs != list(range(51)):
        err(f"EN main: sections {en_secs} (expected 0..50)")
    spheres = re.findall(r"^(\d{1,2})\. ", en_txt.split("## 6.")[1].split("## 7.")[0], re.M)
    if [int(s) for s in spheres] != list(range(1, 41)):
        err(f"EN main section 6: sphere list is {spheres}")
    return len(en_secs)


def main():
    ru, en = check_b()
    rows = manifest_rows(ru, en)
    if "--write-manifest" in sys.argv:
        MANIFEST.write_text(manifest_text(rows), encoding="utf-8")
        print(f"wrote {MANIFEST.relative_to(ROOT)} ({len(rows)} rows)")
    elif not MANIFEST.exists() or MANIFEST.read_text(encoding="utf-8") != manifest_text(rows):
        err("manifest.csv is missing or out of date (run with --write-manifest)")
    na = check_a()
    nm = check_main()
    en_events = sum(len(s[3]) for s in en) * 2
    print(f"Appendix B: RU spheres={len(ru)} pairs={sum(len(s[3]) for s in ru)} | "
          f"EN spheres={len(en)} pairs={sum(len(s[3]) for s in en)} events={en_events} files={len(EN_B_BATCHES)}")
    print(f"Appendix A: EN scenarios matching RU={na}/40")
    print(f"Main framework: EN numbered sections={nm}/51 (0..50), 40 spheres listed in section 6")
    if errors:
        print(f"\nFAILED: {len(errors)} problem(s)")
        for e in errors[:50]:
            print(" -", e)
        sys.exit(1)
    print("\nOK: all structural coverage checks passed")


if __name__ == "__main__":
    main()
