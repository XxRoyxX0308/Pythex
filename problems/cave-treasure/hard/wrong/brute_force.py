# 常見錯誤：答案正確，但從每個起點用 DFS 列舉所有路線，路線一長數量就爆炸而超時。
import sys

sys.setrecursionlimit(10000)
data = sys.stdin.read().split()
n, cap = int(data[0]), int(data[1])
cave = {}
for i in range(1, n + 1):
    k = 2 + 4 * (i - 1)
    cave[i] = tuple(int(x) for x in data[k:k + 4])


def dfs(u, room):
    best = 0
    for nx in cave[u][2:]:
        if nx != 0 and cave[nx][1] <= room:
            best = max(best, cave[nx][0] + dfs(nx, room - cave[nx][1]))
    return best


ans_id, ans_val = 0, -1
for s in range(1, n + 1):
    v, w = cave[s][0], cave[s][1]
    if w <= cap:
        total = v + dfs(s, cap - w)
        if total > ans_val:
            ans_id, ans_val = s, total
print(ans_id, ans_val)
