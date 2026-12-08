# 常見錯誤：只沿著第一條步道走，第一條不能走時才走第二條。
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
    u = options[0]
    visited.add(u)
    total += score[u]
print(total)
