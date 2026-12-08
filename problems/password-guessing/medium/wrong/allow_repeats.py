# 常見錯誤：列舉 0000 到 9999，沒有排除數字重複的密碼。
from itertools import permutations


def score(code, guess):
    a = sum(1 for x, y in zip(code, guess) if x == y)
    return f"{a}A{len(set(code) & set(guess)) - a}B"


k = int(input())
clues = [input().split() for _ in range(k)]
ok = []
for num in range(10000):
    code = f"{num:04d}"
    if all(score(code, g) == r for g, r in clues):
        ok.append(code)
print(len(ok))
if ok:
    print(" ".join(ok))
