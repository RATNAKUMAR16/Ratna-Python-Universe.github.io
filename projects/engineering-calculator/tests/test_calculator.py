import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"src"/"calculator.py"; s=importlib.util.spec_from_file_location("calculator",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class CalculatorTests(unittest.TestCase):
    def test_divider(self): self.assertEqual(m.divider_output(5,1000,1000),2.5)
    def test_zero_resistance_rejected(self):
        with self.assertRaises(ValueError): m.resistor_power(5,0)
if __name__ == "__main__": unittest.main()
