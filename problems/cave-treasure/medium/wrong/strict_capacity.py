# 常見錯誤：重量剛好等於剩餘容量時也不能進去（用了 < 而不是 <=）。
n = int(input())
cap = int(input())
cave = {}
for _ in range(n):
    cid, v, w, y, z = map(int, input().split())
    cave[cid] = (v, w, y, z)


def dfs(u, room, visited):
    """已經進入 u（u 的黃金已放進背包），背包還剩 room，回傳接下來最多還能再拿多少價值。"""
    best = 0
    for nx in cave[u][2:]:
        if nx != 0 and nx not in visited and cave[nx][1] < room:
            visited.add(nx)
            best = max(best, cave[nx][0] + dfs(nx, room - cave[nx][1], visited))
            visited.remove(nx)
    return best


best_id, best_val = None, -1
for s in sorted(cave):
    v, w, _, _ = cave[s]
    if w >= cap:
        continue
    total = v + dfs(s, cap - w, {s})
    if total > best_val:
        best_id, best_val = s, total
print(best_id, best_val)
