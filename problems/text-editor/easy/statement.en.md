## Description

At the entrance of the night market there is an LED marquee showing one line of English words, separated by single spaces. The manager edits the slogan with simple commands:

| Command | Meaning |
|---|---|
| `ins n w` | Insert the word `w` **before** word `n`. If `n` is the current word count + 1, append it at the end |
| `del n` | Delete word `n` |
| `rep old new` | Replace **every** word that is exactly `old` with `new` |
| `cnt` | Print the current number of words |

Notes:

- Word positions count from **1**
- Matching is **case-sensitive** and compares **whole words** only: `rep is IS` does not change `This` or `island`

Run all the commands in order, then print the slogan on the marquee.

## Input

The first line is the initial slogan, with at least one word.

The second line contains an integer `Q`, the number of commands.

Each of the next `Q` lines contains one command.

## Output

For each `cnt` command, print one line with the word count at that moment.

After all commands, print one more line: the final slogan, words separated by a single space. If the slogan has no words left, print `Empty`.

## Constraints

- `1 ≤ Q ≤ 50`
- Every word consists of English letters only and has at most 10 letters
- Positions in commands are always valid: `n` in `ins` is between 1 and the word count + 1, and `n` in `del` is between 1 and the word count
