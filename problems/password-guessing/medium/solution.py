# 參考解：列出所有 4 位數字都不同的密碼，留下符合每一條線索的。
from itertools import permutations


def score(code, guess):
    a = sum(1 for x, y in zip(code, guess) if x == y)
    return f"{a}A{len(set(code) & set(guess)) - a}B"


k = int(input())
clues = [input().split() for _ in range(k)]
ok = []
for p in permutations("0123456789", 4):
    code = "".join(p)
    if all(score(code, g) == r for g, r in clues):
        ok.append(code)
print(len(ok))
if ok:
    print(" ".join(ok))
