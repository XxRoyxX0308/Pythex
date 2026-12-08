# 常見錯誤：對角線只檢查左上到右下那一條。
n = int(input())
card = [list(map(int, input().split())) for _ in range(n)]
input()
visited = set(map(int, input().split()))
lines = 0
for i in range(n):
    lines += all(v in visited for v in card[i])
    lines += all(card[r][i] in visited for r in range(n))
lines += all(card[i][i] in visited for i in range(n))
print(lines)
