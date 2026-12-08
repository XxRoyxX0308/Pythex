## Description

Every weekend the newspaper prints a "diagonal sudoku". The grid is `9 × 9`, divided into nine `3 × 3` boxes. A finished grid must satisfy:

- **Every row** contains each of 1 to 9 exactly once
- **Every column** contains each of 1 to 9 exactly once
- **Every 3 × 3 box** contains each of 1 to 9 exactly once
- **Both diagonals** (top-left to bottom-right and top-right to bottom-left) also contain each of 1 to 9 exactly once

The editors want a machine that solves a whole batch of puzzles at once. Each puzzle is guaranteed to have **exactly one** solution. Solve every puzzle.

Some puzzles in the batch have very few clues, so the machine has to be smart enough to finish within the time limit.

## Input

The first line contains an integer `T`, the number of puzzles.

Then `T` puzzles follow. Each puzzle takes 9 lines, each with 9 integers separated by a single space. Each integer is between 0 and 9, and `0` means an empty cell.

## Output

Print the solution of each puzzle in input order: 9 lines per puzzle, each with 9 integers separated by a single space. Do **not** print blank lines between puzzles.

## Constraints

- `1 ≤ T ≤ 5`
- Every integer is between 0 and 9
- Each puzzle has at least 17 clues (non-zero cells)
- Each puzzle has exactly one solution

## Notes

The hardest puzzles have only 17 to 19 clues. Going cell by cell from the top-left, trying 1 to 9 and rescanning the whole row and column every time, takes far too many attempts and exceeds the time limit.
