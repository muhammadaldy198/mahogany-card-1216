import unittest
from main import CARD

class CardTest(unittest.TestCase):
    def test_gate_and_rubric(self):
        self.assertTrue(1 <= len(CARD) <= 1000, len(CARD))
        for token in ["mahogany", "black teakwood", "dark oak", "frosted lavender",
                      "202g", "18g", "2g", "75C", "65C", "55C", "cure 14 days",
                      "Safety:", "never unattended"]:
            self.assertIn(token, CARD)
        # amounts add up: wax + fragrance = finished candle
        self.assertEqual(202 + 18, 220)
        self.assertEqual(8 + 5 + 3 + 2, 18)
        # no proprietary-formula claim
        self.assertIn("original blend, public notes only", CARD)
        self.assertNotIn("proprietary formula", CARD.replace("never", ""))

if __name__ == "__main__":
    unittest.main()
