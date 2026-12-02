import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sourcelease


class SourceLeaseTests(unittest.TestCase):
    def test_fresh_page_can_be_cited(self):
        db = {}
        sourcelease.store(db, "https://example.com/a", 100, 50, "hello")
        self.assertEqual(sourcelease.cite(db, "https://example.com/a", 150), "hello")

    def test_expired_page_cannot_be_cited(self):
        db = {}
        sourcelease.store(db, "https://example.com/a", 100, 50, "hello")
        self.assertFalse(sourcelease.citable(db, "https://example.com/a", 151))
        with self.assertRaises(RuntimeError):
            sourcelease.cite(db, "https://example.com/a", 151)

    def test_boundary_second_is_still_valid(self):
        db = {}
        sourcelease.store(db, "https://example.com/a", 100, 50, "hello")
        self.assertTrue(sourcelease.citable(db, "https://example.com/a", 150))

    def test_non_http_url_rejected(self):
        with self.assertRaises(ValueError):
            sourcelease.store({}, "file://note", 1, 10, "x")

    def test_zero_ttl_rejected(self):
        with self.assertRaises(ValueError):
            sourcelease.store({}, "https://example.com", 1, 0, "x")

    def test_missing_url_raises(self):
        with self.assertRaises(KeyError):
            sourcelease.citable({}, "https://example.com/missing", 1)


if __name__ == "__main__":
    unittest.main()
