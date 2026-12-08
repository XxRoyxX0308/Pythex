# 常見錯誤：組成圖形的連線就不再另外計分（題目是圖形分數「額外」加上去）。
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
    total = 0
    if d1 and d2:
        total += 3
        d1 = d2 = False
    if cols[0] and rows[n - 1]:
        total += 3
        cols[0] = rows[n - 1] = False
    if rows[0]:
        t = sum(cols[1:n - 1])
        if t:
            total += 2 * t
            rows[0] = False
            for c in range(1, n - 1):
                cols[c] = False
    return total + sum(rows) + sum(cols) + d1 + d2


a, b = score(cards[0]), score(cards[1])
print(a, b)
print("A Win" if a > b else "B Win" if b > a else "Tie")
