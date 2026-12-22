# CSV Data Summary

## Project Description
Read a selected numeric CSV column and calculate count, minimum, maximum, and arithmetic mean.

## Objective
Practice data processing with explicit errors for malformed rows.

## Technologies Used
Python 3.10+, `csv`, `statistics`, standard library.

## Requirements
Python 3.10+; no third-party packages.

## Working Principle
The program parses each selected cell as a finite float and summarizes the resulting sequence. It rejects empty or non-numeric data rather than dropping records silently.

## Implementation
`src/summarize.py` exposes reusable parsing and summary functions.

## Execution Instructions
Run `python projects/data-summary/src/summarize.py projects/python-csv-validator/examples/sample.csv value` from the repository root.

## Circuit Diagram
Not applicable: this tool summarizes tabular data.

## Results and Output
The example CSV contains synthetic values and the summary is calculated at runtime; it is not a real dataset.

## Applications
Quick checks of lab-exported or simulation CSV values before deeper analysis.

## Future Improvements
Add unit metadata, missing-value policies, and optional plots after specifying units and dependencies.
