"""Unit tests for Disposable Email Detector — run with: python3 -m unittest -v"""
import unittest

from disposable_detector import classify_email, looks_random


class TestClassify(unittest.TestCase):
    def test_known_disposable_domain(self):
        r = classify_email("someone@yopmail.com")
        self.assertEqual(r["category"], "disposable")

    def test_alias_is_not_disposable(self):
        self.assertEqual(classify_email("quiet-river@duck.com")["category"], "alias")
        self.assertEqual(classify_email("shop.abc123@simplelogin.com")["category"], "alias")

    def test_regular_address(self):
        self.assertEqual(classify_email("ahmed.samir@gmail.com")["category"], "regular")

    def test_heuristic_likely_disposable(self):
        r = classify_email("xkjqwzvbnm48291@tempmail-now.example.com")
        self.assertEqual(r["category"], "likely-disposable")

    def test_invalid_address(self):
        self.assertEqual(classify_email("not-an-email")["category"], "invalid")

    def test_looks_random(self):
        self.assertTrue(looks_random("xkjqwzvbnm48291"))
        self.assertFalse(looks_random("ahmed.samir"))


if __name__ == "__main__":
    unittest.main()
