# 參考解：鑰匙只通往編號更大的礦坑，所以從 N 號倒著算回 1 號。
# best[i][c]：背包還剩 c 時「進入 i 號礦坑並繼續往下走」最多能拿的價值；進不去則為 -1。
import sys

data = sys.stdin.buffer.read().split()
n, cap = int(data[0]), int(data[1])
V = [0] * (n + 1)
W = [0] * (n + 1)
Y = [0] * (n + 1)
Z = [0] * (n + 1)
for i in range(1, n + 1):
    k = 2 + 4 * (i - 1)
    V[i], W[i], Y[i], Z[i] = int(data[k]), int(data[k + 1]), int(data[k + 2]), int(data[k + 3])

NONE = [-1] * (cap + 1)          # 編號 0：沒有路，等同永遠進不去
best = [NONE] * (n + 1)
for i in range(n, 0, -1):
    v, w = V[i], W[i]
    if w > cap:
        continue                  # 這個礦坑永遠放不進背包
    by, bz = best[Y[i]], best[Z[i]]
    row = [-1] * w
    for c in range(w, cap + 1):
        r = c - w
        nxt = by[r] if by[r] > bz[r] else bz[r]
        row.append(v + (nxt if nxt > 0 else 0))
    best[i] = row

ans_id, ans_val = 0, -1
for i in range(1, n + 1):
    if best[i][cap] > ans_val:
        ans_id, ans_val = i, best[i][cap]
print(ans_id, ans_val)
