# 常見錯誤：用 1000 到 9999 的整數列舉，漏掉 0 開頭的密碼。
from itertools import permutations


def score(code, guess):
    a = sum(1 for x, y in zip(code, guess) if x == y)
    return f"{a}A{len(set(code) & set(guess)) - a}B"


k = int(input())
clues = [input().split() for _ in range(k)]
ok = []
for num in range(1000, 10000):
    code = str(num)
    if len(set(code)) == 4 and all(score(code, g) == r for g, r in clues):
        ok.append(code)
print(len(ok))
if ok:
    print(" ".join(ok))
