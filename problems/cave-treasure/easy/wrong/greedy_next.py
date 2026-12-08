# 常見錯誤：每一步只走「分數比較高」的下一站（貪心），沒有把每條路都試過。
n = int(input())
score = [0] * (n + 1)
nxt = [None] * (n + 1)
for i in range(1, n + 1):
    v, y, z = map(int, input().split())
    score[i] = v
    nxt[i] = (y, z)
visited = {1}
u, total = 1, score[1]
while True:
    options = [w for w in nxt[u] if w != 0 and w not in visited]
    if not options:
        break
    u = max(options, key=lambda w: score[w])
    visited.add(u)
    total += score[u]
print(total)
