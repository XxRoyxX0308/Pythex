# 常見錯誤：走過的站加進 visited 之後，回頭時沒有移除，其他路線就不能再經過那些站。
n = int(input())
score = [0] * (n + 1)
nxt = [None] * (n + 1)
for i in range(1, n + 1):
    v, y, z = map(int, input().split())
    score[i] = v
    nxt[i] = (y, z)
visited = {1}


def dfs(u):
    best = 0
    for w in nxt[u]:
        if w != 0 and w not in visited:
            visited.add(w)
            best = max(best, dfs(w))
    return score[u] + best


print(dfs(1))
