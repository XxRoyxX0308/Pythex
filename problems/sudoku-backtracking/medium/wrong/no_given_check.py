# 常見錯誤：只檢查新填進去的數字，沒有先確認題目給的數字彼此不衝突。
g = [list(map(int, input().split())) for _ in range(6)]


def ok(r, c, v):
    if v in g[r] or any(g[i][c] == v for i in range(6)):
        return False
    br, bc = r // 2 * 2, c // 3 * 3
    return all(g[i][j] != v for i in range(br, br + 2) for j in range(bc, bc + 3))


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


search(0)
if not found:
    print("No Solution")
elif len(found) > 1:
    print("Multiple Solutions")
else:
    for row in found[0]:
        print(*row)
