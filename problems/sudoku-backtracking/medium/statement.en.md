## Description

A puzzle magazine is collecting `6 × 6` mini sudokus made by its readers. The grid is divided into six sections of **2 rows × 3 columns** (three bands from top to bottom, two sections side by side). A finished grid must satisfy:

- **Every row** contains each of 1 to 6 exactly once
- **Every column** contains each of 1 to 6 exactly once
- **Every 2 × 3 section** contains each of 1 to 6 exactly once

Not every submission is a good puzzle. Some already conflict, some cannot be completed, and some can be completed in several ways. As the reviewer, decide which kind each submission is:

- No valid filling: print `No Solution`
- **Two or more** valid fillings: print `Multiple Solutions`
- Exactly one valid filling: print the completed grid

Note: **the given numbers must follow the rules too.** If two given numbers already repeat in a row, column or section, there is no valid filling.

## Input

6 lines, each with 6 integers separated by a single space. Each integer is between 0 and 6, and `0` means an empty cell.

## Output

- No solution: print one line `No Solution`
- Two or more solutions: print one line `Multiple Solutions`
- Exactly one solution: print 6 lines, each with 6 integers separated by a single space

## Constraints

- Every integer is between 0 and 6
- There are between 0 and 36 empty cells
