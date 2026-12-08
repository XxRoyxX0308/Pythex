# 常見錯誤：答案正確，但每圈一個號碼就把每張卡的分數從頭重算一次，資料大時超時。
import sys

data = sys.stdin.read().split()
p, n, k = int(data[0]), int(data[1]), int(data[2])
idx = 3
cards = []
for _ in range(p):
    cards.append([[int(data[idx + r * n + c]) for c in range(n)] for r in range(n)])
    idx += n * n
m = int(data[idx])
calls = [int(x) for x in data[idx + 1:idx + 1 + m]]


def score(card, called):
    mark = [[card[r][c] in called for c in range(n)] for r in range(n)]
    rows = [all(mark[r]) for r in range(n)]
    cols = [all(mark[r][c] for r in range(n)) for c in range(n)]
    d1 = all(mark[i][i] for i in range(n))
    d2 = all(mark[i][n - 1 - i] for i in range(n))
    s = sum(rows) + sum(cols) + d1 + d2
    if rows[0]:
        s += 2 * sum(cols[1:n - 1])
    if d1 and d2:
        s += 3
    if cols[0] and rows[n - 1]:
        s += 3
    return s


reached = [-1] * p
called = set()
for step, v in enumerate(calls, 1):
    called.add(v)
    for i in range(p):
        if reached[i] < 0 and score(cards[i], called) >= k:
            reached[i] = step
print(*[score(card, called) for card in cards])
print(*reached)
