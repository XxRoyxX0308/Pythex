## Description

The student council tidies its meeting minutes with a simple command-based editor. The minutes have `M` lines of English, each made of words separated by single spaces, with no punctuation. The editor is **case-sensitive**, and every match compares **whole words** (`is` does not match `This`).

The editing commands are (line numbers and word positions both count from **1**):

| Command | Meaning |
|---|---|
| `awf i n word` | Add `word` **before** word `n` of line `i` |
| `awa i n word` | Add `word` **after** word `n` of line `i` |
| `asf i sentence` | Add `sentence` (possibly several words) at the **start** of line `i` |
| `asa i sentence` | Add `sentence` at the **end** of line `i` |
| `if key word` | Add `word` before **every** `key` in the whole text |
| `ia key word` | Add `word` after **every** `key` in the whole text |
| `dw i n` | Delete word `n` of line `i` |
| `dl i` | Delete line `i`; the lines after it move up |
| `rp old new` | Replace **every** `old` in the whole text with `new` |
| `c` | Print the current total number of words |

Additional rules:

- `asf` and `asa` attach the sentence to the **same line**. They never create a new line
- `if` and `ia` only consider words that existed before the command ran. **Newly inserted words are never treated as `key`**
- A line whose words are all deleted **still exists**, and is printed as an empty line

## Input

The first line contains two integers `M N`: the number of lines in the minutes and the number of commands.

The next `M` lines are the original minutes.

Each of the next `N` lines contains one command.

## Output

For each `c` command, print one line with the total word count at that moment.

After all commands, print every line of the minutes in order, words separated by a single space. Print an empty line for a line with no words.

## Constraints

- `2 ≤ M ≤ 10`, `2 ≤ N ≤ 10`
- Every word consists of English letters only and has at most 12 letters
- Line numbers and positions in each command are valid at the moment it runs
- At least one line remains after all commands
