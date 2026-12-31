#!/usr/bin/env python3
"""Clean a messy keyword list (one keyword per line).

Usage:
    python tools/keyword_cleaner.py examples/keywords.txt
    python tools/keyword_cleaner.py examples/keywords.txt --csv
"""
import argparse
import re
import sys

STOP_ONLY = {"the", "a", "an", "for", "and", "or", "of", "to", "in", "on"}


def clean_keywords(lines):
    seen = set()
    cleaned = []
    for line in lines:
        kw = re.sub(r"\s+", " ", line.strip().lower().strip(",;\"'"))
        if not kw:
            continue
        words = kw.split()
        if all(w in STOP_ONLY for w in words):
            continue
        if kw in seen:
            continue
        seen.add(kw)
        cleaned.append(kw)
    # Long-tail phrases first: they usually convert better.
    cleaned.sort(key=lambda k: (-len(k.split()), k))
    return cleaned


def main():
    p = argparse.ArgumentParser(description="Clean a keyword list.")
    p.add_argument("file", help="Text file, one keyword per line")
    p.add_argument("--csv", action="store_true", help="Output comma-separated")
    a = p.parse_args()
    with open(a.file, encoding="utf-8") as f:
        result = clean_keywords(f.readlines())
    if a.csv:
        print(", ".join(result))
    else:
        for kw in result:
            print(kw)
    print(f"# {len(result)} unique keywords", file=sys.stderr)


if __name__ == "__main__":
    main()
