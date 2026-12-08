# 常見錯誤：把區塊看成 3 列 × 2 行（題目是 2 列 × 3 行）。
g = [list(map(int, input().split())) for _ in range(6)]


def ok(r, c, v):
    for i in range(6):
        if (i != c and g[r][i] == v) or (i != r and g[i][c] == v):
            return False
    br, bc = r // 3 * 3, c // 2 * 2
    return all((i, j) == (r, c) or g[i][j] != v for i in range(br, br + 3) for j in range(bc, bc + 2))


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


if all(g[r][c] == 0 or ok(r, c, g[r][c]) for r in range(6) for c in range(6)):
    search(0)
if not found:
    print("No Solution")
elif len(found) > 1:
    print("Multiple Solutions")
else:
    for row in found[0]:
        print(*row)
