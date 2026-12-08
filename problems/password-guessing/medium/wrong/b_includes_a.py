# 常見錯誤：B 直接用共同數字的個數，位置也對的數字被重複計算。
from itertools import permutations


def score(code, guess):
    a = sum(1 for x, y in zip(code, guess) if x == y)
    return f"{a}A{len(set(code) & set(guess))}B"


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
