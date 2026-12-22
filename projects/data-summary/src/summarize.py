import csv
import statistics
import sys
from pathlib import Path

def read_column(path: Path, column: str) -> list[float]:
    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames is None or column not in reader.fieldnames:
            raise ValueError(f"missing column: {column}")
        values = []
        for row_number, row in enumerate(reader, start=2):
            try: value = float(row[column])
            except (TypeError, ValueError) as error: raise ValueError(f"invalid value at row {row_number}") from error
            if not (float("-inf") < value < float("inf")): raise ValueError(f"non-finite value at row {row_number}")
            values.append(value)
        return values

def summarize(values: list[float]) -> dict[str, float | int]:
    if not values: raise ValueError("no values to summarize")
    return {"count":len(values),"min":min(values),"max":max(values),"mean":statistics.fmean(values)}

if __name__ == "__main__":
    path, column = Path(sys.argv[1]), sys.argv[2]
    print(summarize(read_column(path, column)))
