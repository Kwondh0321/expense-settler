from decimal import Decimal
import unittest
from expense_settler import settle

class Tests(unittest.TestCase):
    def test_settlement(self):
        rows = settle({"Ada": -30, "Bo": 10, "Cy": 20})
        self.assertEqual(rows, [("Ada", "Cy", Decimal("20")), ("Ada", "Bo", Decimal("10"))])

if __name__ == "__main__":
    unittest.main()
