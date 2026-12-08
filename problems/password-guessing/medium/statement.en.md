## Description

Zhe has forgotten the code of his safe. The code is **4 digits, all different**, and may start with `0` (for example `0587`).

The safe gives hints: for every 4-digit guess entered, it shows `XAYB`:

- `X`: the number of digits that are **correct in both value and position**
- `Y`: the number of digits that **appear in the code but in the wrong position**

Zhe has tried `K` times and written down each guess and its hint (every guess also has 4 different digits). List **all** codes that agree with every hint.

## Input

The first line contains an integer `K`.

Each of the next `K` lines contains a 4-digit guess and its hint `XAYB`, separated by a single space.

## Output

On the first line, print the number of codes that agree with every hint.

If the number is greater than 0, print all such codes on the second line in increasing order, separated by a single space. If it is 0, print only the first line.

## Constraints

- `1 ≤ K ≤ 10`
- Every guess consists of 4 different digits and may start with `0`
- In every hint, `X` and `Y` are non-negative integers with `X + Y ≤ 4`
