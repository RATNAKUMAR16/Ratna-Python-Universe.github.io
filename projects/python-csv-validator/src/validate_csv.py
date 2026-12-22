import argparse
import csv
from pathlib import Path

def validate(path: Path, required: list[str]) -> list[str]:
    errors = []
    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames is None:
            return ["missing header row"]
        missing = [name for name in required if name not in reader.fieldnames]
        if missing:
            return [f"missing columns: {', '.join(missing)}"]
        for number, row in enumerate(reader, start=2):
            for name in required:
                if row.get(name) is None or not row[name].strip():
                    errors.append(f"row {number}: empty {name}")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser(description="Validate required CSV columns and values")
    parser.add_argument("path", type=Path)
    parser.add_argument("--required", nargs="+", required=True)
    args = parser.parse_args()
    errors = validate(args.path, args.required)
    for error in errors: print(error)
    if not errors: print("CSV validation passed")
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
