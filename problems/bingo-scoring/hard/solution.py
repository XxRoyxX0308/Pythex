# 參考解：每張卡用計數器記錄每條線圈了幾格；某條線剛完成時，
# 只根據「已經完成的其他線」把對應的圖形分數加上去，不必重算整張卡。
import sys

data = sys.stdin.buffer.read().split()
p, n, k = int(data[0]), int(data[1]), int(data[2])
idx = 3
pos = []                         # pos[i][v] = 第 i 位玩家卡上數字 v 的位置 r * n + c
for _ in range(p):
    where = [0] * (n * n + 1)
    for cell in range(n * n):
        where[int(data[idx + cell])] = cell
    idx += n * n
    pos.append(where)
m = int(data[idx])
calls = [int(x) for x in data[idx + 1:idx + 1 + m]]

scores = [0] * p
reached = [-1] * p
for i in range(p):
    where = pos[i]
    row_cnt = [0] * n
    col_cnt = [0] * n
    row_done = [False] * n
    col_done = [False] * n
    d_cnt = [0, 0]
    d_done = [False, False]
    mid_cols_done = 0            # 第 2 到第 N-1 行中已完成的直行數
    s = 0
    for step, v in enumerate(calls, 1):
        r, c = divmod(where[v], n)
        row_cnt[r] += 1
        if row_cnt[r] == n:
            row_done[r] = True
            s += 1
            if r == 0:
                s += 2 * mid_cols_done
            if r == n - 1 and col_done[0]:
                s += 3
        col_cnt[c] += 1
        if col_cnt[c] == n:
            col_done[c] = True
            s += 1
            if 0 < c < n - 1:
                mid_cols_done += 1
                if row_done[0]:
                    s += 2
            if c == 0 and row_done[n - 1]:
                s += 3
        for d, on in ((0, r == c), (1, r + c == n - 1)):
            if on:
                d_cnt[d] += 1
                if d_cnt[d] == n:
                    d_done[d] = True
                    s += 1
                    if d_done[1 - d]:
                        s += 3
        if reached[i] < 0 and s >= k:
            reached[i] = step
    scores[i] = s

print(*scores)
print(*reached)
