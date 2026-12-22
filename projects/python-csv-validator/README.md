# CSV Automation Validator

## Project Description
Check a CSV file for required column names and missing values without modifying the input file.

## Objective
Provide a safe, read-only example of Python automation for structured data.

## Technologies Used
Python 3.10+, `argparse`, and `csv`.

## Requirements
Python 3.10+; no external packages.

## Working Principle
The validator reads a header and records, reports missing columns/values, and exits non-zero when validation fails.

## Implementation
`src/validate_csv.py` accepts a path and required columns; it does not rewrite, move, or delete files.

## Execution Instructions
Run `python projects/python-csv-validator/src/validate_csv.py projects/python-csv-validator/examples/sample.csv --required id,value` from the repository root.

## Circuit Diagram
Not applicable: this is a data-validation utility.

## Results and Output
The checked sample CSV is synthetic demonstration data. Output depends on the selected file and required columns.

## Applications
Preflight validation for small CSV-based engineering workflows.

## Future Improvements
Add configurable type/range rules and structured JSON reports.
