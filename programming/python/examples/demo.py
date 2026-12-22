from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from fundamentals import summarize, word_counts
print(summarize([2, 4, 6]))
print(word_counts("signals and systems"))
