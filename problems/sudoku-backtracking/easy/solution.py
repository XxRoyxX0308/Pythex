# 參考解：回溯法，依序填每個空格。
g = [list(map(int, input().split())) for _ in range(4)]


def ok(r, c, v):
    if v in g[r]:
        return False
    if any(g[i][c] == v for i in range(4)):
        return False
    br, bc = r // 2 * 2, c // 2 * 2
    for i in range(br, br + 2):
        for j in range(bc, bc + 2):
            if g[i][j] == v:
                return False
    return True


def solve(p):
    if p == 16:
        return True
    r, c = divmod(p, 4)
    if g[r][c]:
        return solve(p + 1)
    for v in range(1, 5):
        if ok(r, c, v):
            g[r][c] = v
            if solve(p + 1):
                return True
            g[r][c] = 0
    return False


solve(0)
for row in g:
    print(*row)
