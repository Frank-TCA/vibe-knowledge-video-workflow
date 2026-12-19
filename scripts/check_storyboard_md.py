#!/usr/bin/env python3
"""Validate Markdown storyboard.md formatting (GFM tables + basic structure).

Guarantees tables are real Markdown tables:
  * header row + delimiter row + >=1 contiguous data row;
  * no blank lines between header/separator/data rows (blank lines end a GFM table);
  * every row in a table has the same number of cells as the header;
  * no stray pipe-delimited rows outside a table (e.g. rows split off by blank lines);
  * no unclosed pipe-table rows.
Also checks the document has a title (#), at least one table, and reports warnings
if the canonical readable sections are missing.

Usage:
    python scripts/check_storyboard_md.py templates/storyboard.example.md
    python scripts/check_storyboard_md.py project/02_story/storyboard.md
    python scripts/check_storyboard_md.py a.md b.md
"""
import argparse
import re
import sys
from pathlib import Path


def is_separator(line):
    s = line.strip()
    if not s.startswith("|"):
        return False
    inner = s.strip("|").strip()
    if not inner:
        return False
    cells = [c.strip() for c in re.split(r"(?<!\\)\|", inner)]
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", c) for c in cells)


def cell_count(line):
    s = line.strip()
    # count unescaped pipes; tables may or may not have leading/trailing pipes
    return len(re.findall(r"(?<!\\)\|", s)) - 1


def validate(text):
    lines = text.splitlines()
    errors, warnings = [], []
    tables = 0
    in_fence = False
    i = 0
    if not any(l.startswith("# ") for l in lines):
        warnings.append("missing level-1 title (# ...)")
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("```"):
            in_fence = not in_fence
            i += 1
            continue
        if in_fence:
            i += 1
            continue
        if line.lstrip().startswith("|"):
            header = line
            hcols = cell_count(header)
            if hcols < 1:
                errors.append("line %d: table header has no columns" % (i + 1))
                i += 1
                continue
            if i + 1 >= len(lines) or not is_separator(lines[i + 1]):
                errors.append("line %d: pipe-delimited row/header has no valid delimiter row (missing |---| separator, or table was broken by a blank line)" % (i + 1))
                i += 1
                continue
            if cell_count(lines[i + 1]) != hcols:
                errors.append("line %d: delimiter has %d columns but header has %d" % (i + 2, cell_count(lines[i + 1]), hcols))
            tables += 1
            j = i + 2
            rows = 0
            while j < len(lines) and lines[j].strip() != "" and lines[j].lstrip().startswith("|") and not is_separator(lines[j]):
                cols = cell_count(lines[j])
                if cols != hcols:
                    errors.append("line %d: table row has %d cells but header has %d" % (j + 1, cols, hcols))
                rows += 1
                j += 1
            if rows == 0:
                errors.append("line %d: table has header + delimiter but no data rows (blank line or end of file directly after delimiter)" % (i + 1))
            # A blank line inside a table followed by another pipe row is the classic broken-table bug.
            k = j
            while k < len(lines) and lines[k].strip() == "":
                k += 1
            if k < len(lines) and lines[k].lstrip().startswith("|") and not is_separator(lines[k]):
                if not (k + 1 < len(lines) and is_separator(lines[k + 1])):
                    errors.append("line %d: table starting at line %d is interrupted by blank line(s); row at line %d becomes stray text (table rows must be contiguous, no blank lines between rows)" % (k + 1, i + 1, k + 1))
            i = j
            continue
        i += 1
    if tables == 0:
        errors.append("no Markdown table found (expected at least the shot overview table)")
    if "## 1. 镜头总览" not in text and "## 总表" not in text and "## 镜头总表" not in text:
        warnings.append("no recognizable overview heading (expected ## 1. 镜头总览 / ## 镜头总表 / ## 总表)")
    if "## 2. 逐镜可读卡片" not in text and "## 逐镜卡片" not in text:
        warnings.append("no recognizable per-shot cards heading (expected ## 2. 逐镜可读卡片 / ## 逐镜卡片)")
    return errors, warnings, tables


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("files", nargs="+")
    args = ap.parse_args()
    failed = False
    for fn in args.files:
        try:
            text = Path(fn).read_text(encoding="utf-8-sig")
        except Exception as exc:
            print("ERROR: cannot read %s: %s" % (fn, exc), file=sys.stderr)
            failed = True
            continue
        errs, warns, tables = validate(text)
        for w in warns:
            print("WARN %s: %s" % (fn, w))
        if errs:
            failed = True
            for e in errs:
                print("ERROR %s: %s" % (fn, e), file=sys.stderr)
        else:
            print("OK %s: tables=%d rows=contiguous (no blank-line table breaks)" % (fn, tables))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
