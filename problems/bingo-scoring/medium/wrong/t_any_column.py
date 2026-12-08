# 常見錯誤：T 型把第 1 行和第 N 行也算進去（題目只算第 2 到第 N − 1 行）。
n = int(input())
m = int(input())
cards = [[list(map(int, input().split())) for _ in range(n)] for _ in range(2)]
called = set(map(int, input().split()))


def score(card):
    mark = [[card[r][c] in called for c in range(n)] for r in range(n)]
    rows = [all(mark[r]) for r in range(n)]
    cols = [all(mark[r][c] for r in range(n)) for c in range(n)]
    d1 = all(mark[i][i] for i in range(n))
    d2 = all(mark[i][n - 1 - i] for i in range(n))
    total = sum(rows) + sum(cols) + d1 + d2
    if rows[0]:
        total += 2 * sum(cols)
    if d1 and d2:
        total += 3
    if cols[0] and rows[n - 1]:
        total += 3
    return total


a, b = score(cards[0]), score(cards[1])
print(a, b)
print("A Win" if a > b else "B Win" if b > a else "Tie")
