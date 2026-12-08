n = int(input())
card = [list(map(int, input().split())) for _ in range(n)]
input()
visited = set(map(int, input().split()))
mark = [[card[r][c] in visited for c in range(n)] for r in range(n)]

lines = 0
for i in range(n):
    if all(mark[i]):
        lines += 1
    if all(mark[r][i] for r in range(n)):
        lines += 1
if all(mark[i][i] for i in range(n)):
    lines += 1
if all(mark[i][n - 1 - i] for i in range(n)):
    lines += 1
print(lines)
