## Description

The final challenge of the security class is "the computer guesses the password". A valid password follows these rules:

1. Its **length** is between 4 and 7 characters
2. There are 23 **allowed characters**: uppercase `A B C D`, lowercase `a b c d`, digits `0` to `9`, and the special characters `@ # $ ! _`
3. It contains **at least** one uppercase letter, one lowercase letter, one digit and one special character
4. **No character appears more than once**

The TA has several guesses, each with its similarity `XAYB` to the password:

- `X`: the number of characters **correct in both value and position**
- `Y`: the number of characters that **appear in the password but in a different position**

A guess has the same length as the password it refers to. **All guesses of the same length are about the same password**, and different lengths are different passwords. A guess is not necessarily a valid password and may contain other English letters (for example, `X9x_ 0A0B` means none of `X`, `9`, `x`, `_` appear in the password of that length), but a guess never repeats a character.

For every length that appears, find **all** valid passwords of that length that agree with every clue of that length.

## Input

The first line contains an integer `K`, the number of clues.

Each of the next `K` lines contains a guess and its similarity `XAYB`, separated by a single space.

## Output

For every length that appears, **from shortest to longest**, print one line:

- All valid passwords that agree with the clues, separated by a single space, sorted by the character order `A B C D a b c d 0 1 2 3 4 5 6 7 8 9 @ # $ ! _` (compare the first characters, then the second, and so on)
- If no password agrees, print `None`

## Constraints

- `1 ≤ K ≤ 20`
- Every guess has length 4 to 7, contains only English letters, digits and `@ # $ ! _`, and has no repeated characters
- Each length has at most 200 answers

## Notes

There are over a billion arrangements of length 7. Listing every arrangement and then checking it exceeds the time limit.
