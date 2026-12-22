import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"src"/"svg_plot.py"; s=importlib.util.spec_from_file_location("svg_plot",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class SvgPlotTests(unittest.TestCase):
    def test_svg_shape(self): self.assertIn("<polyline",m.polyline_svg([1,2,3]))
    def test_rejects_non_finite(self):
        with self.assertRaises(ValueError): m.polyline_svg([float("nan")])
if __name__ == "__main__": unittest.main()
