## Description

Ming has a treasure map showing `N` caves. Each cave has an ID, a pile of gold ore with value `V` and weight `W`, and a chest holding up to two keys. Each key opens the door to another cave.

Ming's backpack can carry a total weight of at most `M`. The rules are:

- He may **choose any cave to start in**
- Entering a cave means he **must take all of its gold**, never part of it. If the remaining capacity of the backpack **cannot hold** that gold, he cannot enter the cave (this applies to the starting cave too)
- After entering a cave, he may use a key from its chest to go to the next cave. A key written as `0` means there is no cave in that direction
- **A cave he has already visited cannot be entered again**
- When there is no cave he can go to, the adventure ends

Find the starting cave that gives the highest total gold value, and that value. If several starting caves give the same highest total, choose the one with the **smallest ID**.

## Input

The first line contains an integer `N`, the number of caves.

The second line contains an integer `M`, the weight limit of the backpack.

Each of the next `N` lines contains five integers `ID V W Y Z`: the cave ID, the gold value, the gold weight, and the IDs of the caves the two keys lead to (`0` means none). The caves are not necessarily given in order of ID.

## Output

Print two integers separated by a single space: the best starting cave ID and the highest total value obtainable from it.

## Constraints

- `3 ≤ N ≤ 12`
- `1 ≤ M ≤ 200`
- `1 ≤ ID ≤ 99`, all IDs distinct
- `0 ≤ V ≤ 1000`, `0 ≤ W ≤ 100`
- `Y` and `Z` are `0` or the ID of a cave
- At least one cave has gold weighing no more than `M`
