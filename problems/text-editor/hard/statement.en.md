## Description

A publisher is proofreading the English translation of a long novel. The manuscript has `M` lines, each made of words separated by single spaces. The proofreader issues `Q` commands. The most common one is "replace a word with another everywhere in the book", for example to make a character's name consistent.

The commands are (line numbers and word positions count from **1**, and matching is **case-sensitive** on **whole words**):

| Command | Meaning |
|---|---|
| `rp old new` | Replace **every** `old` in the book with `new` |
| `dw i n` | Delete word `n` of line `i` |
| `awa i n word` | Insert `word` **after** word `n` of line `i`. `n = 0` means at the very front of the line |
| `cnt word` | Print how many times `word` currently appears in the book |
| `get i n` | Print the current word `n` of line `i` |
| `c` | Print the current total number of words in the book |

Additional rules:

- After an `rp`, the words that were `old` **are** `new` from then on: a later replacement of `new` changes them too
- If `old` does not appear, or `old` equals `new`, `rp` changes nothing
- A word inserted later is handled by its own spelling only. It has nothing to do with words replaced earlier
- Lines are never deleted. A line whose words are all deleted still exists

## Input

The first line contains two integers `M Q`.

The next `M` lines are the manuscript, each with at least one word.

Each of the next `Q` lines contains one command.

## Output

Print the result of every `cnt`, `get` and `c` command in order, one per line.

## Constraints

- `1 ≤ M ≤ 1000`, `1 ≤ Q ≤ 22000`
- The book starts with at most `20000` words
- Every word consists of English letters only and has at most 10 letters
- Line numbers and positions in each command are valid at the moment it runs
- There is at least one `cnt`, `get` or `c` command

## Notes

The largest inputs have twenty thousand words and over ten thousand `rp` commands. Scanning the whole book on every `rp` (or updating every position of `old` one by one) exceeds the time limit.
