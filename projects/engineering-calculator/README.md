# Engineering Calculator

## Project Description
Calculate series resistor-divider output and DC power from voltage and resistance values.

## Objective
Practice unit-aware engineering arithmetic and validation at the command boundary.

## Technologies Used
Python 3.10+, standard library.

## Requirements
Python 3.10+; inputs use volts and ohms.

## Working Principle
The ideal divider equation is `Vout = Vin * Rbottom/(Rtop+Rbottom)`. The power helper computes `V²/R`; component tolerances and loading are omitted.

## Implementation
`src/calculator.py` contains pure functions with positive-resistance validation.

## Execution Instructions
Run `python projects/engineering-calculator/src/calculator.py` or `python projects/engineering-calculator/tests/test_calculator.py` from the repository root.

## Circuit Diagram
`Vin -> Rtop -> Vout -> Rbottom -> ground`; the output is unloaded in the model.

## Results and Output
For the source example `Vin=5 V`, `Rtop=1 kΩ`, and `Rbottom=1 kΩ`, the ideal divider calculation is 2.5 V. This is a calculation, not a measurement.

## Applications
Circuit-analysis exercises and quick ideal-value checks.

## Future Improvements
Add tolerance ranges and a clearly specified load model.
