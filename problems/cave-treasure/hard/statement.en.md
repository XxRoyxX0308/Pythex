## Description

A deep mine has `N` caves, numbered 1 to `N`. A larger number means a deeper cave. Each cave holds a pile of gold ore (value `V`, weight `W`) and up to two keys that open doors to **deeper** caves.

The miner's backpack can carry a total weight of at most `M`. The rules are those of a regular treasure hunt:

- The miner may **choose any cave to start in**
- Entering a cave means taking **all of its gold**. If the remaining capacity cannot hold it, the cave cannot be entered (this applies to the starting cave too)
- After entering a cave, a key can be used to go to the next cave. A key written as `0` means there is no way in that direction
- When there is no cave to go to, the adventure ends

Because keys **only lead to caves with larger numbers**, a route never comes back around.

Find the starting cave that gives the highest total gold value, and that value. If several starting caves give the same highest total, choose the one with the **smallest number**.

## Input

The first line contains two integers `N M`.

Each of the next `N` lines contains four integers `V W Y Z`. Line `i` gives the value `V` and weight `W` of the gold in cave `i`, and the caves `Y` and `Z` its two keys lead to (`0` means none).

## Output

Print two integers separated by a single space: the best starting cave number and the highest total value obtainable from it.

## Constraints

- `1 ≤ N ≤ 2500`
- `1 ≤ M ≤ 200`
- `0 ≤ V ≤ 1000`, `1 ≤ W ≤ 100`
- `Y` and `Z` are `0` or integers greater than `i` and at most `N`
- At least one cave has gold weighing no more than `M`

## Notes

In the largest inputs, a route can pass through more than a hundred caves. Listing every route from every starting cave exceeds the time limit.
