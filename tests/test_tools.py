import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))

from margin_calculator import calculate, break_even_price
from seo_title_generator import generate
from keyword_cleaner import clean_keywords
from product_research import rank


class TestMargin(unittest.TestCase):
    def test_profitable(self):
        r = calculate(cost=4.40, shipping=0, price=14.99,
                      fee_percent=2.9, fee_fixed=0.30)
        self.assertAlmostEqual(r["profit"], 9.86, places=2)
        self.assertGreater(r["margin_percent"], 60)

    def test_loss_warning(self):
        r = calculate(cost=20, shipping=5, price=14.99)
        self.assertLess(r["profit"], 0)
        self.assertIn("WARNING", r["verdict"])

    def test_break_even(self):
        self.assertAlmostEqual(break_even_price(10, 0), 10.0)


class TestSeoTitle(unittest.TestCase):
    def test_no_duplicate_words(self):
        r = generate("Sink Strainer", "Kitchen",
                     ["sink drain", "strainer basket"])
        self.assertEqual(r["title"].lower().count("sink"), 1)
        self.assertLessEqual(r["title_length"], 70)
        self.assertLessEqual(r["meta_length"], 155)


class TestKeywords(unittest.TestCase):
    def test_dedupe_and_stop_words(self):
        result = clean_keywords(["Sink Basket", "sink basket", "the", ""])
        self.assertEqual(result, ["sink basket"])


class TestProductResearch(unittest.TestCase):
    def test_ranking(self):
        rows = [
            {"name": "Low margin", "cost": "9", "shipping": "0",
             "price": "10", "competition": "high", "trend": "falling"},
            {"name": "Good product", "cost": "4", "shipping": "0",
             "price": "20", "competition": "low", "trend": "rising"},
        ]
        self.assertEqual(rank(rows)[0]["name"], "Good product")


if __name__ == "__main__":
    unittest.main()
