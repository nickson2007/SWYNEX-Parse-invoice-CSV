
import unittest
from datetime import date
from decimal import Decimal

import sys
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "src")
)

from invoice_parser import parse_invoice


class TestInvoiceParser(unittest.TestCase):

    def setUp(self):
        self.valid_invoice = {
            "invoice_id": "INV001",
            "date": "2026-12-19",
            "customer_code": "CUST001",
            "quantity": "5",
            "unit_price": "100.50",
            "tax_rate": "18"
        }

    def test_valid_invoice(self):
        result = parse_invoice(self.valid_invoice)

        self.assertEqual(result["invoice_id"], "INV001")
        self.assertEqual(result["quantity"], 5)
        self.assertEqual(result["unit_price"], "100.50")

    def test_negative_quantity(self):
        invoice = self.valid_invoice.copy()
        invoice["quantity"] = "-5"

        with self.assertRaises(ValueError):
            parse_invoice(invoice)

    def test_invalid_date(self):
        invoice = self.valid_invoice.copy()
        invoice["date"] = "invalid-date"

        with self.assertRaises(ValueError):
            parse_invoice(invoice)

    def test_invalid_tax_rate(self):
        invoice = self.valid_invoice.copy()
        invoice["tax_rate"] = "150"

        with self.assertRaises(ValueError):
            parse_invoice(invoice)


if __name__ == "__main__":
    unittest.main(verbosity=2)
