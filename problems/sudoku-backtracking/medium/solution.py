# 參考解：先檢查題目給的數字有沒有衝突，再用回溯法數解的個數（數到 2 就停）。
g = [list(map(int, input().split())) for _ in range(6)]


def ok(r, c, v):
    """v 放在 (r, c) 時，同排、同行、同區塊（2 列 × 3 行）的其他格子有沒有 v。"""
    for i in range(6):
        if i != c and g[r][i] == v:
            return False
        if i != r and g[i][c] == v:
            return False
    br, bc = r // 2 * 2, c // 3 * 3
    for i in range(br, br + 2):
        for j in range(bc, bc + 3):
            if (i, j) != (r, c) and g[i][j] == v:
                return False
    return True


valid = all(g[r][c] == 0 or ok(r, c, g[r][c]) for r in range(6) for c in range(6))
blanks = [(r, c) for r in range(6) for c in range(6) if g[r][c] == 0]
found = []


def search(k):
    if len(found) >= 2:
        return
    if k == len(blanks):
        found.append([row[:] for row in g])
        return
    r, c = blanks[k]
    for v in range(1, 7):
        if ok(r, c, v):
            g[r][c] = v
            search(k + 1)
            g[r][c] = 0


if valid:
    search(0)

if not found:
    print("No Solution")
elif len(found) > 1:
    print("Multiple Solutions")
else:
    for row in found[0]:
        print(*row)
