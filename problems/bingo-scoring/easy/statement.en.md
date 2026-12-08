## Description

The zoo is running a stamp rally. Every visitor gets an `N × N` stamp card. Each cell shows an exhibit number from 1 to `N × N`. Every number appears exactly once, in shuffled order.

Today An visited `M` exhibits. For each exhibit visited, the cell with that number is stamped.

Before An leaves, the staff count the completed lines on the card. **A whole row**, **a whole column**, or **one of the two diagonals** (top-left to bottom-right, top-right to bottom-left) with every cell stamped counts as one completed line. Count the completed lines.

## Input

The first line contains an integer `N`.

The next `N` lines each contain `N` integers separated by spaces: the stamp card.

The next line contains an integer `M`.

The last line contains `M` distinct integers: the exhibits An visited.

## Output

Print one integer: the number of completed lines.

## Constraints

- `3 ≤ N ≤ 8`
- `1 ≤ M ≤ N × N`
- All numbers on the card and in the visit list are between 1 and `N × N`, with no duplicates in either list
