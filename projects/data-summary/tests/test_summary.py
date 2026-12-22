import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"src"/"summarize.py"; s=importlib.util.spec_from_file_location("summarize",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class SummaryTests(unittest.TestCase):
    def test_sample(self):
        values=m.read_column(Path(__file__).resolve().parents[2]/"python-csv-validator"/"examples"/"sample.csv","value")
        self.assertEqual(m.summarize(values)["mean"],15)
    def test_empty(self):
        with self.assertRaises(ValueError): m.summarize([])
if __name__ == "__main__": unittest.main()
