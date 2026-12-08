# 常見錯誤：找到第一個解就輸出，沒有檢查是不是還有第二個解。
g = [list(map(int, input().split())) for _ in range(6)]


def ok(r, c, v):
    for i in range(6):
        if (i != c and g[r][i] == v) or (i != r and g[i][c] == v):
            return False
    br, bc = r // 2 * 2, c // 3 * 3
    return all((i, j) == (r, c) or g[i][j] != v for i in range(br, br + 2) for j in range(bc, bc + 3))


blanks = [(r, c) for r in range(6) for c in range(6) if g[r][c] == 0]


def solve(k):
    if k == len(blanks):
        return True
    r, c = blanks[k]
    for v in range(1, 7):
        if ok(r, c, v):
            g[r][c] = v
            if solve(k + 1):
                return True
            g[r][c] = 0
    return False


if all(g[r][c] == 0 or ok(r, c, g[r][c]) for r in range(6) for c in range(6)) and solve(0):
    for row in g:
        print(*row)
else:
    print("No Solution")
