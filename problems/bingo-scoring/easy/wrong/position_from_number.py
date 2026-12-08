# 常見錯誤：以為卡片是照順序排的，用 (v - 1) // N 與 (v - 1) % N 推算位置。
n = int(input())
for _ in range(n):
    input()
input()
mark = [[False] * n for _ in range(n)]
for v in map(int, input().split()):
    mark[(v - 1) // n][(v - 1) % n] = True
lines = sum(all(mark[i]) for i in range(n)) + sum(all(mark[r][c] for r in range(n)) for c in range(n))
lines += all(mark[i][i] for i in range(n)) + all(mark[i][n - 1 - i] for i in range(n))
print(lines)
