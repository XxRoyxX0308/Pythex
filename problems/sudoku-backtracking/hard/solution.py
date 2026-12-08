# 參考解：位元遮罩記錄每個橫排 / 直行 / 區塊 / 對角線用過的數字，
# 每次挑「候選數字最少」的空格來填（MRV），大幅減少回溯次數。
import sys

data = sys.stdin.read().split()
t = int(data[0])
FULL = (1 << 9) - 1
BITS = [bin(m).count("1") for m in range(1 << 9)]
out = []
idx = 1
for _ in range(t):
    g = [int(x) for x in data[idx:idx + 81]]
    idx += 81
    row = [0] * 9
    col = [0] * 9
    box = [0] * 9
    diag = [0, 0]           # diag[0]：左上到右下，diag[1]：右上到左下

    def place(p, v, on):
        r, c = divmod(p, 9)
        b = 1 << (v - 1)
        if on:
            row[r] |= b; col[c] |= b; box[r // 3 * 3 + c // 3] |= b
            if r == c:
                diag[0] |= b
            if r + c == 8:
                diag[1] |= b
        else:
            row[r] &= ~b; col[c] &= ~b; box[r // 3 * 3 + c // 3] &= ~b
            if r == c:
                diag[0] &= ~b
            if r + c == 8:
                diag[1] &= ~b

    def used(p):
        r, c = divmod(p, 9)
        m = row[r] | col[c] | box[r // 3 * 3 + c // 3]
        if r == c:
            m |= diag[0]
        if r + c == 8:
            m |= diag[1]
        return m

    for p in range(81):
        if g[p]:
            place(p, g[p], True)
    empty = [p for p in range(81) if g[p] == 0]

    def solve():
        best, best_mask, best_cnt = -1, 0, 10
        for p in empty:
            if g[p]:
                continue
            m = FULL & ~used(p)
            cnt = BITS[m]
            if cnt < best_cnt:
                best, best_mask, best_cnt = p, m, cnt
                if cnt <= 1:
                    break
        if best < 0:
            return True
        while best_mask:
            low = best_mask & -best_mask
            best_mask ^= low
            v = low.bit_length()
            g[best] = v
            place(best, v, True)
            if solve():
                return True
            place(best, v, False)
            g[best] = 0
        return False

    solve()
    for r in range(9):
        out.append(" ".join(map(str, g[r * 9:r * 9 + 9])))
print("\n".join(out))
