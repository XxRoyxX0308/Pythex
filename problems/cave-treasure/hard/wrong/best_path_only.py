# 常見錯誤：每個礦坑只記錄「價值最高的路線」（和它的重量），沒有把剩餘容量當成狀態。
import sys

data = sys.stdin.read().split()
n, cap = int(data[0]), int(data[1])
V, W, Y, Z = [0] * (n + 1), [0] * (n + 1), [0] * (n + 1), [0] * (n + 1)
for i in range(1, n + 1):
    k = 2 + 4 * (i - 1)
    V[i], W[i], Y[i], Z[i] = (int(x) for x in data[k:k + 4])
best = [None] * (n + 1)          # (價值, 重量)
for i in range(n, 0, -1):
    if W[i] > cap:
        continue
    cand = (V[i], W[i])
    for j in (Y[i], Z[i]):
        if j and best[j] and best[j][1] + W[i] <= cap and best[j][0] + V[i] > cand[0]:
            cand = (best[j][0] + V[i], best[j][1] + W[i])
    best[i] = cand
ans_id, ans_val = 0, -1
for i in range(1, n + 1):
    if best[i] and best[i][0] > ans_val:
        ans_id, ans_val = i, best[i][0]
print(ans_id, ans_val)
