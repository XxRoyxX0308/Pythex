# 參考解：從 1 號站出發做 DFS，用 visited 避免重複造訪，走完一條路要把站點移出 visited。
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
            visited.remove(w)
    return score[u] + best


print(dfs(1))
