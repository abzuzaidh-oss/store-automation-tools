#!/usr/bin/env python3
"""Generate an SEO product title and meta description.

Example:
    python tools/seo_title_generator.py --name "Sink Strainer Basket" \
        --category "Kitchen Gadgets" --keywords "sink drain, food catcher" \
        --benefit "keeps drains clean"
"""
import argparse
import re

TITLE_LIMIT = 70
META_LIMIT = 155


def clean_words(text):
    return re.findall(r"[A-Za-z0-9]+", text)


def dedupe_title(name, category, keywords):
    seen = set()
    parts = []
    for chunk in [name, category] + keywords:
        words = []
        for w in clean_words(chunk):
            key = w.lower()
            if key not in seen:
                seen.add(key)
                words.append(w)
        if words:
            parts.append(" ".join(words))
    return " | ".join(parts)


def truncate(text, limit):
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0].rstrip(" |,-")
    return cut


def generate(name, category="", keywords=None, benefit=""):
    keywords = keywords or []
    title = truncate(dedupe_title(name, category, keywords), TITLE_LIMIT)
    meta_bits = [f"Shop {name.strip()}"]
    if benefit:
        meta_bits.append(benefit.strip())
    if keywords:
        meta_bits.append("Perfect for " + ", ".join(k.strip() for k in keywords[:3]))
    meta = truncate(". ".join(meta_bits) + ". Fast shipping, easy returns.", META_LIMIT)
    return {"title": title, "meta_description": meta,
            "title_length": len(title), "meta_length": len(meta)}


def main():
    p = argparse.ArgumentParser(description="Generate SEO title + meta description.")
    p.add_argument("--name", required=True)
    p.add_argument("--category", default="")
    p.add_argument("--keywords", default="", help="Comma-separated keywords")
    p.add_argument("--benefit", default="")
    a = p.parse_args()
    kw = [k.strip() for k in a.keywords.split(",") if k.strip()]
    r = generate(a.name, a.category, kw, a.benefit)
    print(f"Title ({r['title_length']}/{TITLE_LIMIT}): {r['title']}")
    print(f"Meta  ({r['meta_length']}/{META_LIMIT}): {r['meta_description']}")


if __name__ == "__main__":
    main()
