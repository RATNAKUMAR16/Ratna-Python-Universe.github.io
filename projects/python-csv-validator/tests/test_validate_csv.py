import importlib.util
from pathlib import Path
import tempfile
import unittest
p=Path(__file__).resolve().parents[1]/"src"/"validate_csv.py"; s=importlib.util.spec_from_file_location("validate_csv",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class CsvTests(unittest.TestCase):
    def test_valid_sample(self): self.assertEqual(m.validate(Path(__file__).resolve().parents[1]/"examples"/"sample.csv",["id","value"]),[])
    def test_missing_header_column(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/"x.csv"; f.write_text("id\n1\n",encoding="utf-8")
            self.assertIn("missing columns",m.validate(f,["id","value"])[0])
if __name__ == "__main__": unittest.main()
