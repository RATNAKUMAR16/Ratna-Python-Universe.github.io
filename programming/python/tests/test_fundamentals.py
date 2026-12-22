import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"src"/"fundamentals.py"; s=importlib.util.spec_from_file_location("fundamentals",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class FundamentalsTests(unittest.TestCase):
    def test_summary(self): self.assertEqual(m.summarize([2,4,6])["mean"],4)
    def test_empty_summary(self):
        with self.assertRaises(ValueError): m.summarize([])
if __name__ == "__main__": unittest.main()
