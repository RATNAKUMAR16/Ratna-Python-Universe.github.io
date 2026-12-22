# C Score Utility

## Project Description
A command-line example that classifies a supplied score against an explicit 0–100 range.

## Objective
Practice argument validation, `strtod`, and clear error codes in C.

## Technologies Used
ISO C17 and standard library.

## Requirements
GCC or another C17 compiler.

## Working Principle
The program accepts one numeric argument and labels it `pass` at or above 50, otherwise `below-threshold`. This threshold is an example, not an official grading policy.

## Implementation
`src/score.c` validates the complete numeric string and range before classification.

## Execution Instructions
Compile with `gcc -std=c17 -Wall -Wextra -Werror projects/c-score-utility/src/score.c -o /tmp/score`, then run `/tmp/score 72`.

## Circuit Diagram
Not applicable: this is a host-side command-line program.

## Results and Output
Output is derived from the supplied argument. `72` is an example input, not a student result.

## Applications
C command-line parsing and simple student utility exercises.

## Future Improvements
Add file input with an explicit data format and tests for malformed records.
