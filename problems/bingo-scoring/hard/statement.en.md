## Description

A live-streamed bingo tournament has `P` players, numbered 1 to `P`. Each has an `N × N` bingo card holding the numbers 1 to `N²`, each exactly once. The host draws `M` numbers one by one, and after each draw every player circles that number on their card.

Scoring follows the pattern bingo rules (rows and columns are numbered from 1: row 1 is the top row and column 1 is the leftmost column):

1. **Lines**: each completed row, column, or diagonal (top-left to bottom-right, top-right to bottom-left) is worth **1 point**.
2. **T-shape**: row 1 is complete and **one column** among columns 2 to `N − 1` is complete. Each T-shape is worth **2 points**, and several T-shapes can exist at once.
3. **X-shape**: both diagonals are complete. Worth **3 points**.
4. **L-shape**: column 1 and row `N` are both complete. Worth **3 points**.

Shape points are a **bonus**: every line that is part of a shape still scores its own 1 point. Scores only go up, never down.

The stream overlay shows, for each player, the draw at which they **first reach `K` points** (a score greater than or equal to `K`), and their final score after all draws.

## Input

The first line contains three integers `P N K`.

Then `P` cards follow, for players 1 to `P` in order. Each card takes `N` lines of `N` integers.

The next line contains an integer `M`.

The last line contains `M` distinct integers: the drawn numbers in order.

## Output

Print two lines, each with `P` integers separated by a single space:

- Line 1: each player's score after all `M` draws
- Line 2: for each player, the draw (counting from 1) at which they first reach `K` points, or `-1` if they never do

## Constraints

- `2 ≤ P ≤ 40`
- `3 ≤ N ≤ 40`
- `1 ≤ K ≤ 1000`
- `1 ≤ M ≤ N²`
- All numbers on the cards and in the draws are between 1 and `N²`, with no duplicates in any list

## Notes

The largest input has 40 cards of `40 × 40` and 1600 draws. Recomputing every card's score after every draw exceeds the time limit.
