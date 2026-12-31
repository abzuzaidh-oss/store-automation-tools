#!/usr/bin/env python3
"""Rank product ideas from a CSV file.

CSV columns: name,cost,shipping,price,competition,trend
  competition: low | medium | high
  trend:       rising | stable | falling

Usage:
    python tools/product_research.py examples/products.csv
"""
import argparse
import csv

COMPETITION_SCORE = {"low": 30, "medium": 15, "high": 0}
TREND_SCORE = {"rising": 20, "stable": 10, "falling": 0}


def score_product(row):
    cost = float(row["cost"]); shipping = float(row.get("shipping") or 0)
    price = float(row["price"])
    profit = price - cost - shipping
    margin = profit / price * 100 if price else 0
    # Margin contributes up to 50 points, competition 30, trend 20.
    score = min(margin, 100) * 0.5
    score += COMPETITION_SCORE.get(str(row.get("competition", "")).strip().lower(), 15)
    score += TREND_SCORE.get(str(row.get("trend", "")).strip().lower(), 10)
    return {"name": row["name"], "profit": round(profit, 2),
            "margin_percent": round(margin, 1), "score": round(score, 1)}


def rank(rows):
    return sorted((score_product(r) for r in rows),
                  key=lambda r: r["score"], reverse=True)


def main():
    p = argparse.ArgumentParser(description="Rank product ideas from CSV.")
    p.add_argument("csv_file")
    a = p.parse_args()
    with open(a.csv_file, newline="", encoding="utf-8") as f:
        results = rank(list(csv.DictReader(f)))
    print(f"{'Score':>6}  {'Margin':>7}  {'Profit':>8}  Product")
    for r in results:
        print(f"{r['score']:>6}  {r['margin_percent']:>6}%  ${r['profit']:>7.2f}  {r['name']}")


if __name__ == "__main__":
    main()
