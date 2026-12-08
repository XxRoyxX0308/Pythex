# 常見錯誤：只檢查橫排與直行，忘了 2 × 2 區塊的限制。
g = [list(map(int, input().split())) for _ in range(4)]


def ok(r, c, v):
    return v not in g[r] and all(g[i][c] != v for i in range(4))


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
