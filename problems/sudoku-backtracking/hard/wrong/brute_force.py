# 常見錯誤：答案正確，但逐格從左上角開始、每格從 1 試到 9，每次都重新掃描整排整行，提示少的題目會超時。
import sys
data = sys.stdin.read().split()
t = int(data[0]); idx = 1
out = []
for _ in range(t):
    g = [[int(data[idx + r * 9 + c]) for c in range(9)] for r in range(9)]; idx += 81
    def ok(r, c, v):
        for i in range(9):
            if g[r][i] == v or g[i][c] == v: return False
        br, bc = r // 3 * 3, c // 3 * 3
        for i in range(3):
            for j in range(3):
                if g[br + i][bc + j] == v: return False
        if r == c and any(g[i][i] == v for i in range(9)): return False
        if r + c == 8 and any(g[i][8 - i] == v for i in range(9)): return False
        return True
    def solve(p):
        if p == 81: return True
        r, c = divmod(p, 9)
        if g[r][c]: return solve(p + 1)
        for v in range(1, 10):
            if ok(r, c, v):
                g[r][c] = v
                if solve(p + 1): return True
                g[r][c] = 0
        return False
    solve(0)
    out.extend(" ".join(map(str, row)) for row in g)
print("\n".join(out))
