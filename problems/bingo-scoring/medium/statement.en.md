## Description

At a club welcome party, A and B play pattern bingo. Each has an `N × N` bingo card holding the numbers 1 to `N²`, each exactly once. The host calls `M` numbers in total, and the cells with those numbers are circled on both cards.

After all the calls, each player's score is computed with the rules below (rows and columns are numbered from 1: row 1 is the top row and column 1 is the leftmost column):

1. **Lines**: each completed row, column, or diagonal (top-left to bottom-right, top-right to bottom-left) is worth **1 point**.
2. **T-shape**: row 1 is complete and **one column** among columns 2 to `N − 1` is complete. Each T-shape is worth **2 points**, and several T-shapes can exist at once.
3. **X-shape**: both diagonals are complete. Worth **3 points**.
4. **L-shape**: column 1 and row `N` are both complete. Worth **3 points**.

Shape points are a **bonus**: every line that is part of a shape still scores its own 1 point.

Compute both scores and decide the winner.

## Input

The first line contains the integer `N`, and the second line the integer `M`.

The next `N` lines each contain `N` integers: A's card.

The following `N` lines each contain `N` integers: B's card.

The last line contains `M` distinct integers: the called numbers.

## Output

On the first line, print two integers: A's score and B's score, separated by a single space.

On the second line, print the result: `A Win` if A scores higher, `B Win` if B scores higher, and `Tie` if the scores are equal.

## Constraints

- `3 ≤ N ≤ 8`
- `1 ≤ M ≤ N²`
- All numbers on the cards and in the calls are between 1 and `N²`, with no duplicates in any list
