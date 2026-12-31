# Store Automation Tools

Free, open-source Python command-line tools for small online sellers and
independent creators. No accounts, no API keys, no paid services — every tool
runs locally on your own computer.

Built by an independent creator running a small online store, for other small
sellers who cannot afford expensive SaaS tools for everyday tasks like pricing
products, writing SEO titles, and preparing product images.

## Tools

| Tool | What it does |
| --- | --- |
| `tools/margin_calculator.py` | Calculates profit margin, markup and a safe selling price from product cost, shipping and platform fees. Warns you if you would lose money on an order. |
| `tools/seo_title_generator.py` | Generates clean, keyword-rich product titles and meta descriptions from a product name, category and keywords. Removes duplicate words and respects character limits. |
| `tools/image_resize.py` | Batch-resizes product images to a square canvas (e.g. 2000×2000 for Shopify / Google Merchant Center) with a white background, without stretching. |
| `tools/keyword_cleaner.py` | Cleans a messy keyword list: lowercases, removes duplicates and stop-word-only phrases, sorts by length, and outputs CSV-ready keywords. |
| `tools/product_research.py` | Scores product ideas from a CSV file (cost, shipping, target price, competition, trend) and ranks them by estimated margin and opportunity score. |

## Requirements

- Python 3.9 or newer
- Only `image_resize.py` needs Pillow: `pip install Pillow`
- Everything else uses only the Python standard library.

## Quick start

```bash
git clone https://github.com/YOUR-USERNAME/store-automation-tools.git
cd store-automation-tools

# 1. Check if a product price is profitable
python tools/margin_calculator.py --cost 4.40 --shipping 0 --price 14.99 --fee-percent 2.9 --fee-fixed 0.30

# 2. Generate an SEO title + meta description
python tools/seo_title_generator.py --name "Stainless Steel Sink Strainer Basket" \
  --category "Kitchen Gadgets" --keywords "sink drain, food catcher, kitchen sink" --benefit "keeps drains clean"

# 3. Resize product images to 2000x2000
python tools/image_resize.py ./photos --size 2000 --output ./photos-square

# 4. Clean a keyword list
python tools/keyword_cleaner.py examples/keywords.txt

# 5. Rank product ideas from a CSV
python tools/product_research.py examples/products.csv
```

## Example output

```text
$ python tools/margin_calculator.py --cost 4.40 --shipping 0 --price 14.99 --fee-percent 2.9 --fee-fixed 0.30
Selling price:        $14.99
Product cost:         $4.40
Shipping cost:        $0.00
Platform fees:        $0.73
Profit per order:     $9.86
Profit margin:        65.7%
Markup on total cost: 191.9%
Verdict: Healthy margin.
```

## Why this exists

Small sellers repeat the same calculations and formatting tasks every day, and
the tools that automate them usually cost a monthly subscription. These scripts
do the boring parts for free, offline, and in a way anyone can read, learn from
and modify.

## Roadmap

- [ ] Bulk SEO title generation from CSV
- [ ] Image watermark / badge overlay
- [ ] Price rounding helper (.99 pricing per currency)
- [ ] Arabic / German keyword support

## Contributing

Issues and pull requests are welcome. Please keep tools dependency-free where
possible and add a test for new logic.

## License

MIT — see [LICENSE](LICENSE).
