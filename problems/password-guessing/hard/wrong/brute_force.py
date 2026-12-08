# 常見錯誤：答案正確，但把所有排列都列出來再檢查，長度 6、7 的排列數太多而超時。
import sys
from itertools import permutations

ORDER = "ABCDabcd0123456789@#$!_"


def score(p, g):
    a = sum(1 for x, y in zip(p, g) if x == y)
    return a, len(set(p) & set(g)) - a


def valid(p):
    return (any(c in "ABCD" for c in p) and any(c in "abcd" for c in p)
            and any(c.isdigit() for c in p) and any(c in "@#$!_" for c in p))


lines = sys.stdin.read().split("\n")
n = int(lines[0])
by_len = {}
for line in lines[1:1 + n]:
    g, r = line.split()
    x, y = int(r[:r.index("A")]), int(r[r.index("A") + 1:-1])
    by_len.setdefault(len(g), []).append((g, (x, y)))
for length in sorted(by_len):
    ans = []
    for p in permutations(ORDER, length):
        if valid(p) and all(score(p, g) == r for g, r in by_len[length]):
            ans.append("".join(p))
    print(" ".join(ans) if ans else "None")
