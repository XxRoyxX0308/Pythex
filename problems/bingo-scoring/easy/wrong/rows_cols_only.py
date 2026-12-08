# 常見錯誤：只檢查橫排與直行，忘了兩條對角線。
n = int(input())
card = [list(map(int, input().split())) for _ in range(n)]
input()
visited = set(map(int, input().split()))
lines = 0
for i in range(n):
    lines += all(v in visited for v in card[i])
    lines += all(card[r][i] in visited for r in range(n))
print(lines)
