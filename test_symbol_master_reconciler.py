import unittest
from symbol_master_reconciler import audit

class AuditTests(unittest.TestCase):
    def test_alias(self):
        result = audit({'left': [{'symbol': 'AAA', 'isin': 'US0378331005', 'venue': 'XNAS'}], 'right': [{'symbol': 'BBB', 'isin': 'US0378331005', 'venue': 'XNAS'}]})
        self.assertEqual(result["matches"][0]["status"], 'both')
    def test_left_only(self):
        result = audit({'left': [{'symbol': 'AAA', 'isin': 'US0378331005', 'venue': 'XNAS'}], 'right': []})
        self.assertEqual(result["matches"][0]["status"], 'left_only')
    def test_conflict(self):
        result = audit({'left': [{'symbol': 'AAA', 'isin': 'US0378331005', 'venue': 'XNAS'}], 'right': [{'symbol': 'AAA', 'isin': 'US5949181045', 'venue': 'XNAS'}]})
        self.assertEqual(result["issues"][0]["type"], 'alias_conflict')
    def test_different_venue(self):
        result = audit({'left': [{'symbol': 'AAA', 'isin': 'US0378331005', 'venue': 'XNAS'}], 'right': [{'symbol': 'AAA', 'isin': 'US5949181045', 'venue': 'XNYS'}]})
        self.assertEqual(result["issues"], [])
    def test_checksum(self):
        result = audit({'left': [{'symbol': 'AAA', 'isin': 'US0378331006', 'venue': 'XNAS'}], 'right': []})
        self.assertEqual(result["issues"][0]["type"], 'invalid_isin')
    def test_normalize(self):
        result = audit({'left': [{'symbol': ' aaa ', 'isin': 'us0378331005', 'venue': ' xnas '}], 'right': [{'symbol': 'AAA', 'isin': 'US0378331005', 'venue': 'XNAS'}]})
        self.assertEqual(result["matches"][0]["left"], [['XNAS', 'AAA']])
    def test_blank(self):
        with self.assertRaises((ValueError, KeyError, TypeError)):
            audit({'left': [{'symbol': '', 'isin': 'US0378331005', 'venue': 'XNAS'}], 'right': []})

if __name__ == "__main__":
    unittest.main()
