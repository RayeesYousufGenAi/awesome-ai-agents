import json
import tempfile
import unittest
from pathlib import Path

from scripts.revenue_os_bridge import WORKFLOWS, build_manifest, invoice_check, load_catalog


class RevenueBridgeTests(unittest.TestCase):
    def test_real_catalog(self):
        result = build_manifest()
        self.assertGreaterEqual(result["catalog_entry_count"], 10000)
        self.assertGreaterEqual(result["catalog_source_count"], 10000)
        self.assertEqual(result["license"], "MIT")
        self.assertEqual(set(result["workflows"]), set(WORKFLOWS))
        unique = {item["slug"] for candidates in result["workflows"].values() for item in candidates}
        self.assertEqual(result["unique_curated_candidates"], len(unique))
        self.assertEqual(len(unique), 18)
        for candidates in result["workflows"].values():
            self.assertTrue(all(not x["automatically_executed"] and not x["production_certified"] and x["review_required"] for x in candidates))

    def test_filter(self):
        result = build_manifest(workflow="freelance")
        self.assertEqual(list(result["workflows"]), ["freelance"])
        self.assertEqual(result["unique_curated_candidates"], 4)

    def test_unsupported_workflow(self):
        with self.assertRaisesRegex(ValueError, "Unknown workflow"):
            build_manifest(workflow="unknown")

    def test_missing_curation_entry_fails_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            (root / "docs/catalog.json").write_text("[]")
            with self.assertRaisesRegex(ValueError, "Curated candidate unavailable"):
                build_manifest(root, "finance")

    def test_duplicate_catalog_slug(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            row = {"slug": "example", "name": "Example", "source": True}
            (root / "docs/catalog.json").write_text(json.dumps([row, row]))
            with self.assertRaisesRegex(ValueError, "Duplicate catalog slug"):
                load_catalog(root)

    def test_bad_catalog_slug(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            (root / "docs/catalog.json").write_text('[{"slug":"../escape","name":"bad","source":true}]')
            with self.assertRaisesRegex(ValueError, "Invalid catalog slug"):
                load_catalog(root)

    def test_valid_invoice_schedule_is_not_payment(self):
        text = "invoice_id,amount,due_date\na,10.25,2026-01-01\nb,20.75,2026-01-02\nc,2,2026-02-01\n"
        result = invoice_check(text, "INR")
        self.assertTrue(result["ready_for_review"])
        self.assertEqual(result["due_month_invoice_amounts"], {"2026-01": "31.00", "2026-02": "2"})
        self.assertIsNone(result["verified_cash_receipts"])

    def test_duplicate_blocks_totals_without_exposing_identifier(self):
        result = invoice_check("invoice_id,amount,due_date\nsecret-id,1,2026-01-01\nsecret-id,2,2026-02-01", "USD")
        self.assertFalse(result["ready_for_review"])
        self.assertEqual(result["duplicate_identifier_groups"], 1)
        self.assertEqual(result["duplicate_identifier_excess_rows"], 1)
        self.assertNotIn("secret-id", json.dumps(result))
        self.assertIsNone(result["due_month_invoice_amounts"])

    def test_invalid_records_block_totals(self):
        result = invoice_check("invoice_id,amount,due_date\n,1,2026-01-01\nb,bad,2026-02-01\nc,-1,invalid", "USD")
        self.assertEqual(result["missing_field_counts"]["invoice_id"], 1)
        self.assertEqual(result["invalid_number_rows"], [3])
        self.assertEqual(result["invalid_date_rows"], [4])
        self.assertEqual(result["negative_amount_rows"], [4])
        self.assertFalse(result["ready_for_review"])
        self.assertIsNone(result["due_month_invoice_amounts"])

    def test_header_only_blocks_totals(self):
        self.assertFalse(invoice_check("invoice_id,amount,due_date\n", "USD")["ready_for_review"])

    def test_invalid_currency(self):
        with self.assertRaises(ValueError):
            invoice_check("invoice_id,amount,due_date", "usd")

    def test_invalid_header_and_size(self):
        with self.assertRaises(ValueError):
            invoice_check("invoice_id,invoice_id,due_date\na,b,c", "USD")
        with self.assertRaises(ValueError):
            invoice_check("x" * 20001, "USD")


if __name__ == "__main__":
    unittest.main()
