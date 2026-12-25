import unittest

from src.ledger import can_import


class ImportTests(unittest.TestCase):
    def test_batch(self):
        self.assertTrue(can_import([100, 50], [150]))

    def test_too_large(self):
        self.assertFalse(can_import([102], [100]))
