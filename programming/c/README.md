# C Programming Practice

## Project Description
Practice C fundamentals, functions, arrays, pointers, structures, file I/O, and a simple stack data structure.

## Objective
Use small programs to make memory and input handling visible.

## Technologies Used
ISO C17 and the standard library.

## Requirements
GCC or another C17 compiler.

## Working Principle
Each source file is a focused standalone exercise; it can be syntax-checked independently.

## Implementation
Source files are under `src/`. `records_file.c` demonstrates checked file operations; `stack_demo.c` uses a fixed-capacity array.

## Execution Instructions
From the repository root, compile an example with `gcc -std=c17 -Wall -Wextra -Werror programming/c/src/arrays_pointers.c -o /tmp/arrays && /tmp/arrays`.

## Circuit Diagram
Not applicable: these are host-side C programs, not embedded firmware.

## Results and Output
Examples print values computed by their source. They are not measurements from a target board.

## Applications
C fundamentals, data-structure exercises, and preparation for embedded C.

## Future Improvements
Add unit tests and a board-specific firmware example only when its target and toolchain are available.
