## Description

There are `N` viewpoints on the mountain, numbered 1 to `N`. Each viewpoint has a scenery score, and up to two one-way trails leading to other viewpoints.

Yun starts at **viewpoint 1**. At every viewpoint she reaches, she earns its scenery score (viewpoint 1 counts too). Then she may take a trail to the next viewpoint, with these rules:

- A trail written as `0` means there is no trail in that direction
- **A viewpoint she has already visited cannot be visited again** (viewpoint 1 included)
- When no trail can be taken, the hike ends

Yun chooses which trail to take at every step. Find the highest total score she can earn.

## Input

The first line contains an integer `N`.

Each of the next `N` lines contains three integers `V Y Z`. Line `i` says that viewpoint `i` has scenery score `V`, and its two trails lead to viewpoints `Y` and `Z` (`0` means no trail).

## Output

Print one integer: the highest total score Yun can earn.

## Constraints

- `1 ≤ N ≤ 10`
- `0 ≤ V ≤ 100`
- `0 ≤ Y, Z ≤ N`
- `Y` and `Z` may be equal, and may also equal the viewpoint's own number
