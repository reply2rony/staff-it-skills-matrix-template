#!/usr/bin/env python3
"""Starter learning template: summarise a staff IT skills matrix CSV.

Usage: python3 scripts/skills-summary.py staff-it-skills-matrix-template.csv
Sample/demo only — no real company or employee data.
"""
import csv, sys
from collections import Counter

path = sys.argv[1] if len(sys.argv) > 1 else "staff-it-skills-matrix-template.csv"
with open(path, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

print(f"Rows: {len(rows)}")
for field in ("skill_area", "level", "cover_status"):
    counts = Counter(r[field] for r in rows)
    print(f"\nBy {field}:")
    for key in sorted(counts):
        print(f"  {key}: {counts[key]}")

risks = [r for r in rows if r["cover_status"] in ("Single cover", "Gap")]
print(f"\nNeeds attention ({len(risks)}):")
for r in risks:
    print(f"  {r['skill']} ({r['cover_status']}) -> {r['next_step']}")
