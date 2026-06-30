#!/usr/bin/env python3
"""Cross-validate an R&D Tax Incentive FY output folder.

Usage:
    validate_forms.py <path-to-FY-folder>      # e.g. docs/rd-tax-incentive/FY2026-27

Checks, for the two AusIndustry CSVs (core-activities-form.csv,
supporting-activities-form.csv) and the markdown summaries in the folder:
  - CSV parses; every row has the same column count as the header (7 metadata + one per
    activity; the expected width is derived from each file's own header row).
  - No em-dash (U+2014) anywhere in any CSV cell OR any .md file in the folder.
  - No CSV cell exceeds 4000 characters (the AusIndustry long-text limit).
  - Warns when a "not applicable" metadata cell (Limit, Options) is left blank (use 'n/a').
  - Required form questions are present (incl. "What new knowledge ... intended to produce?").
  - Activity columns are non-empty for the long-text answer rows (warn if a draft cell is blank).

Exit code 0 = all checks pass; 1 = at least one ERROR. WARN does not fail the build.
"""
import csv, glob, os, sys

EMDASH = "—"
LIMIT = 4000
META_COLS = 7  # Section, Field, Input type, Required, Limit, Options, Notes (then >=1 activity column)

# Long-text rows whose activity cells should be filled (by Field substring).
CORE_LONGTEXT = [
    "Describe the core R&D activity",
    "what sources were investigated",
    "Why couldn't a competent professional",
    "What is the hypothesis",
    "What is the experiment",
    "How did you evaluate",
    "describe those conclusions",
    "What new knowledge was / will this core",
]
SUPP_LONGTEXT = [
    "Briefly describe this supporting",
    "How did this supporting R&D activity directly support",
    "What evidence did the company keep",
]
CORE_REQUIRED = ["What new knowledge was / will this core"]  # added FY2025-26; must persist

errors, warns = [], []
def err(m): errors.append(m)
def warn(m): warns.append(m)

def check_csv(path, longtext_fields, required_fields):
    name = os.path.basename(path)
    try:
        rows = list(csv.reader(open(path, newline="", encoding="utf-8")))
    except Exception as e:
        err(f"{name}: cannot parse as CSV: {e}"); return
    if not rows:
        err(f"{name}: empty"); return
    nc = len(rows[0])
    if nc < META_COLS + 1:
        err(f"{name}: header has {nc} columns; expected at least {META_COLS + 1} "
            f"({META_COLS} metadata + one or more activity columns)")
    for i, r in enumerate(rows):
        if len(r) != nc:
            err(f"{name}: row {i} has {len(r)} columns (expected {nc}) - field={(r[1] if len(r)>1 else '')[:40]!r}")
    for i, r in enumerate(rows):
        for j, c in enumerate(r):
            if EMDASH in c:
                err(f"{name}: row {i} col {j} contains an em-dash")
            if len(c) > LIMIT:
                err(f"{name}: row {i} col {j} is {len(c)} chars (> {LIMIT}) - field={(r[1] if len(r)>1 else '')[:40]!r}")
    # placeholder convention: Options/Limit blank-ish cells should be 'n/a'
    for i, r in enumerate(rows[1:], 1):
        for j in (4, 5):  # Limit, Options
            if j < len(r) and r[j].strip() == "":
                warn(f"{name}: row {i} col {j} is blank; use 'n/a' for not-applicable")
    fields = [r[1] for r in rows if len(r) > 1]
    for req in required_fields:
        if not any(req in f for f in fields):
            err(f"{name}: required question missing: {req!r}")
    # warn on blank long-text answer cells (activity columns 7..nc-1)
    for r in rows[1:]:
        if len(r) > 1 and any(k in r[1] for k in longtext_fields):
            for j in range(META_COLS, len(r)):
                if r[j].strip() == "":
                    warn(f"{name}: long-text answer blank - field={r[1][:38]!r} col {j}")

def check_md_emdash(path):
    txt = open(path, encoding="utf-8").read()
    if EMDASH in txt:
        n = txt.count(EMDASH)
        err(f"{os.path.basename(path)}: contains {n} em-dash(es) (U+2014)")

def main(folder):
    if not os.path.isdir(folder):
        print(f"ERROR: not a directory: {folder}"); return 2
    core = os.path.join(folder, "core-activities-form.csv")
    supp = os.path.join(folder, "supporting-activities-form.csv")
    if os.path.exists(core): check_csv(core, CORE_LONGTEXT, CORE_REQUIRED)
    else: err("core-activities-form.csv not found")
    if os.path.exists(supp): check_csv(supp, SUPP_LONGTEXT, [])
    else: err("supporting-activities-form.csv not found")
    for md in sorted(glob.glob(os.path.join(folder, "*.md"))):
        check_md_emdash(md)

    print(f"=== R&D Tax Incentive validation: {folder} ===")
    for w in warns: print("WARN ", w)
    for e in errors: print("ERROR", e)
    print(f"\n{len(errors)} error(s), {len(warns)} warning(s).")
    return 1 if errors else 0

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__); sys.exit(2)
    sys.exit(main(sys.argv[1]))
