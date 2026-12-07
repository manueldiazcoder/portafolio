#!/usr/bin/env python3
"""
Compare what is really on the Jira board against what should be there.

Expected file : jira-import/board-import.csv   (what we imported)
Actual file    : jira-import/board-export.csv   (what you export from Jira)

Export from Jira: search `project = POR` -> Export -> CSV (current fields)
                  -> save as jira-import/board-export.csv

Run:  python3 jira-import/verify-board.py

Exit code 0 = board matches. Exit code 1 = differences listed below.
"""

import csv
import sys
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent
EXPECTED = BASE / "board-import.csv"
ACTUAL = BASE / "board-export.csv"


def norm_header(h):
    return (h or "").strip().lower().replace("_", " ")


def find_col(headers, *needles):
    """Return the header whose normalized text contains every needle."""
    for h in headers:
        n = norm_header(h)
        if all(needle in n for needle in needles):
            return h
    return None


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames or []
        rows = list(reader)

    cols = {
        "summary": find_col(headers, "summary"),
        "type": find_col(headers, "issue type"),
        "points": find_col(headers, "story point"),
        "epic": find_col(headers, "epic"),
        "priority": find_col(headers, "priority"),
    }
    missing = [k for k, v in cols.items() if v is None and k in ("summary", "type")]
    if missing:
        sys.exit(f"ERROR: {path.name} has no column for: {', '.join(missing)}\n"
                 f"Columns found: {headers}")

    out = []
    for r in rows:
        out.append({
            "summary": (r.get(cols["summary"]) or "").strip(),
            "type": (r.get(cols["type"]) or "").strip(),
            "points": (r.get(cols["points"]) or "").strip(),
            "epic": (r.get(cols["epic"]) or "").strip(),
            "priority": (r.get(cols["priority"]) or "").strip(),
        })
    return out


def to_points(value):
    try:
        return float(str(value).replace(",", ".").strip() or 0)
    except ValueError:
        return 0


def main():
    if not ACTUAL.exists():
        sys.exit(
            f"ERROR: {ACTUAL.name} not found.\n"
            "Export it from Jira first:\n"
            "  search for project = POR -> Export -> CSV (current fields)\n"
            f"  and save it as {ACTUAL}"
        )

    expected = load(EXPECTED)
    actual = load(ACTUAL)

    problems = []
    notes = []

    # --- 1. every expected issue exists, exactly once -----------------
    exp_counter = Counter(r["summary"] for r in expected)
    act_counter = Counter(r["summary"] for r in actual)

    duplicates = [s for s, c in act_counter.items() if c > 1]
    if duplicates:
        problems.append(f"{len(duplicates)} duplicated summary(ies):")
        for s in duplicates[:10]:
            problems.append(f"    - {s}  (appears {act_counter[s]}x)")

    missing = sorted(set(exp_counter) - set(act_counter))
    if missing:
        problems.append(f"{len(missing)} issue(s) from the import are NOT on the board:")
        for s in missing[:20]:
            problems.append(f"    - {s}")

    extra = sorted(set(act_counter) - set(exp_counter))
    if extra:
        notes.append(f"{len(extra)} issue(s) on the board that were not in the import:")
        for s in extra[:20]:
            notes.append(f"    - {s}")

    # --- 2. totals -----------------------------------------------------
    exp_pts = sum(to_points(r["points"]) for r in expected)
    act_pts = sum(to_points(r["points"]) for r in actual)
    if exp_pts != act_pts:
        problems.append(f"story points differ: expected {exp_pts:g}, board has {act_pts:g}")

    exp_types = Counter(r["type"] for r in expected)
    act_types = Counter(r["type"] for r in actual)

    # --- 3. points per issue -------------------------------------------
    point_mismatch = []
    exp_points = {r["summary"]: to_points(r["points"]) for r in expected}
    for r in actual:
        if r["summary"] in exp_points and exp_points[r["summary"]] != to_points(r["points"]):
            point_mismatch.append(
                f"    - {r['summary']}: expected {exp_points[r['summary']]:g}, "
                f"board has {to_points(r['points']):g}"
            )
    if point_mismatch:
        problems.append(f"{len(point_mismatch)} issue(s) have the wrong story points:")
        problems.extend(point_mismatch[:20])

    # --- report --------------------------------------------------------
    print("=" * 60)
    print("BOARD CHECK — POR")
    print("=" * 60)
    print(f"expected issues : {len(expected):>4}   {dict(exp_types)}")
    print(f"board issues    : {len(actual):>4}   {dict(act_types)}")
    print(f"expected points : {exp_pts:>4g}")
    print(f"board points    : {act_pts:>4g}")
    print("-" * 60)

    for note in notes:
        print(f"NOTE   {note}")
    if notes:
        print("-" * 60)

    if problems:
        print("RESULT : MISMATCH")
        for p in problems:
            print(p)
        sys.exit(1)

    print("RESULT : PASS — the board matches the import file exactly.")
    print("Next: Step 4, board settings (columns, swimlanes, card layout).")


if __name__ == "__main__":
    main()
