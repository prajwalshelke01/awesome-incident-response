#!/usr/bin/env python3
"""Validate README.md: entry format, alphabetical order, and TOC matches headings."""
import re, sys

lines = open("README.md", encoding="utf-8").read().splitlines()
entry = re.compile(r"^\* \[(?P<name>[^\]]+)\]\((?P<url>https?://[^)\s]+)\) - .+[.!?]$")
errors, category, names, headings, toc = [], None, [], [], []

def check_order():
    low = [n.lower() for n in names]
    if low != sorted(low):
        errors.append(f"'{category}' is not in alphabetical order")

for i, line in enumerate(lines, 1):
    if line.startswith("### "):
        if category: check_order()
        category, names = line[4:].strip(), []
        headings.append(category)
    elif line.startswith("- ["):
        m = re.match(r"- \[(.+)\]\(#.+\)", line)
        if m: toc.append(m.group(1))
    elif line.startswith("* "):
        m = entry.match(line)
        if not m: errors.append(f"line {i}: bad entry format: {line[:60]}")
        else: names.append(m["name"])
if category: check_order()
if toc != headings:
    errors.append("Contents list does not match ### headings")
print("\n".join(errors) or f"OK: {len(headings)} categories checked")
sys.exit(1 if errors else 0)
