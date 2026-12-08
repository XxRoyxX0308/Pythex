# 常見錯誤：回溯時忘了把格子改回 0，失敗的嘗試留在格子裡，影響後面的檢查。
g = [list(map(int, input().split())) for _ in range(4)]


def ok(r, c, v):
    if v in g[r] or any(g[i][c] == v for i in range(4)):
        return False
    br, bc = r // 2 * 2, c // 2 * 2
    return all(g[i][j] != v for i in range(br, br + 2) for j in range(bc, bc + 2))


blanks = [(r, c) for r in range(4) for c in range(4) if g[r][c] == 0]


def solve(k):
    if k == len(blanks):
        return True
    r, c = blanks[k]
    for v in range(1, 5):
        if ok(r, c, v):
            g[r][c] = v
            if solve(k + 1):
                return True
    return False


solve(0)
for row in g:
    print(*row)
