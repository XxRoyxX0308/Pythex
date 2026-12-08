## Description

The school flower bed is a `4 × 4` grid. The gardening club will plant 4 kinds of flowers, numbered 1 to 4. The bed is divided into four `2 × 2` sections (top-left, top-right, bottom-left, bottom-right).

To keep the bed tidy, the finished planting must satisfy:

- **Every row** contains each of 1, 2, 3, 4 exactly once
- **Every column** contains each of 1, 2, 3, 4 exactly once
- **Every `2 × 2` section** contains each of 1, 2, 3, 4 exactly once

Some cells are already planted. `0` marks an empty cell. The input is guaranteed to have **exactly one** way to fill the bed that satisfies all the rules. Fill in the whole bed.

## Input

4 lines, each with 4 integers separated by a single space, describing the current bed. Each integer is between 0 and 4, and `0` means an empty cell.

## Output

Print 4 lines, each with 4 integers separated by a single space: the completed flower bed.

## Constraints

- Every integer is between 0 and 4
- There are between 0 and 12 empty cells
- Exactly one valid filling exists
