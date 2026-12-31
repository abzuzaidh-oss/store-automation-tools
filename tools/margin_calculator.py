#!/usr/bin/env python3
"""Profit margin calculator for online sellers.

Example:
    python tools/margin_calculator.py --cost 4.40 --shipping 0 --price 14.99 \
        --fee-percent 2.9 --fee-fixed 0.30
"""
import argparse


def calculate(cost, shipping, price, fee_percent=0.0, fee_fixed=0.0):
    if price <= 0:
        raise ValueError("price must be greater than 0")
    fees = price * fee_percent / 100.0 + fee_fixed
    total_cost = cost + shipping + fees
    profit = price - total_cost
    margin = profit / price * 100.0
    markup = (profit / total_cost * 100.0) if total_cost > 0 else 0.0
    if profit < 0:
        verdict = "WARNING: you lose money on every order at this price."
    elif margin < 20:
        verdict = "Thin margin. Consider raising the price."
    elif margin < 40:
        verdict = "OK margin."
    else:
        verdict = "Healthy margin."
    return {
        "fees": round(fees, 2),
        "total_cost": round(total_cost, 2),
        "profit": round(profit, 2),
        "margin_percent": round(margin, 1),
        "markup_percent": round(markup, 1),
        "verdict": verdict,
    }


def break_even_price(cost, shipping, fee_percent=0.0, fee_fixed=0.0):
    """Minimum price that does not lose money."""
    rate = 1.0 - fee_percent / 100.0
    if rate <= 0:
        raise ValueError("fee_percent must be below 100")
    return round((cost + shipping + fee_fixed) / rate, 2)


def main():
    p = argparse.ArgumentParser(description="Calculate profit margin for a product.")
    p.add_argument("--cost", type=float, required=True, help="Product cost")
    p.add_argument("--shipping", type=float, default=0.0, help="Shipping cost you pay")
    p.add_argument("--price", type=float, required=True, help="Selling price")
    p.add_argument("--fee-percent", type=float, default=0.0, help="Platform fee %%")
    p.add_argument("--fee-fixed", type=float, default=0.0, help="Fixed fee per order")
    a = p.parse_args()
    r = calculate(a.cost, a.shipping, a.price, a.fee_percent, a.fee_fixed)
    print(f"Selling price:        ${a.price:.2f}")
    print(f"Product cost:         ${a.cost:.2f}")
    print(f"Shipping cost:        ${a.shipping:.2f}")
    print(f"Platform fees:        ${r['fees']:.2f}")
    print(f"Profit per order:     ${r['profit']:.2f}")
    print(f"Profit margin:        {r['margin_percent']}%")
    print(f"Markup on total cost: {r['markup_percent']}%")
    print(f"Break-even price:     ${break_even_price(a.cost, a.shipping, a.fee_percent, a.fee_fixed):.2f}")
    print(f"Verdict: {r['verdict']}")


if __name__ == "__main__":
    main()
