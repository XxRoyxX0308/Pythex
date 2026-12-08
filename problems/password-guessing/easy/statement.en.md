## Description

The computer club is playing a password-guessing game. The setter has a secret password, and the guesser tries a string of the **same length**. The setter answers how close it is in the form `XAYB`:

- `X`: the number of characters that are **correct in both value and position**
- `Y`: the number of characters that **appear in the password but in a different position**

For example, if the password is `1234` and the guess is `1243`, `1` and `2` are in the right places while `3` and `4` appear in the wrong places, so the answer is `2A2B`.

The club president asks you to write a referee program that computes the answer for each pair. **No string contains a repeated character**, and **uppercase and lowercase letters are different characters** (`a` is not `A`).

## Input

The first line contains an integer `n`, the number of pairs.

Each of the next `n` lines contains two strings of the same length, the password and the guess, separated by a single space.

## Output

Print `n` lines. Line `i` is the answer for pair `i`, in the form `XAYB` (for example `1A2B`) with no spaces.

## Constraints

- `1 ≤ n ≤ 20`
- Every string has length 1 to 10, and the two strings of a pair have the same length
- Strings contain only English letters, digits and `@ # $ ! _`, and no string has a repeated character
