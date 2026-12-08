# 參考解：依題目指定的字元順序做 DFS 逐位建立密碼，邊建邊用每條線索剪枝：
# 已確定的 A 數、共同字元數不能超過線索，剩下的位置也必須還補得齊。
import sys

ORDER = "ABCDabcd0123456789@#$!_"
KIND = [0] * 4 + [1] * 4 + [2] * 10 + [3] * 5   # 大寫、小寫、數字、特殊符號


def solve(length, clues):
    k = len(clues)
    # same[pos][ch]：第 pos 位放 ORDER[ch] 時，各線索是否「位置也對」；inside[ch]：各線索是否含有這個字元
    same = [[[1 if g[pos] == ORDER[ch] else 0 for g, _, _ in clues] for ch in range(23)] for pos in range(length)]
    inside = [[1 if ORDER[ch] in g else 0 for g, _, _ in clues] for ch in range(23)]
    need_a = [x for _, x, _ in clues]
    need_c = [x + y for _, x, y in clues]
    a = [0] * k
    c = [0] * k
    used = [False] * 23
    have = [0] * 4
    cur = []
    found = []

    def dfs(pos):
        rest = length - pos
        if rest == 0:
            if a == need_a and c == need_c and min(have) > 0:
                found.append("".join(cur))
            return
        missing = sum(1 for t in range(4) if have[t] == 0)
        if missing > rest:
            return
        for ch in range(23):
            if used[ch]:
                continue
            sp, ins = same[pos][ch], inside[ch]
            ok = True
            for i in range(k):
                na, nc = a[i] + sp[i], c[i] + ins[i]
                if na > need_a[i] or nc > need_c[i] or na + rest - 1 < need_a[i] or nc + rest - 1 < need_c[i]:
                    ok = False
                    break
            if not ok:
                continue
            for i in range(k):
                a[i] += sp[i]
                c[i] += ins[i]
            used[ch] = True
            have[KIND[ch]] += 1
            cur.append(ORDER[ch])
            dfs(pos + 1)
            cur.pop()
            have[KIND[ch]] -= 1
            used[ch] = False
            for i in range(k):
                a[i] -= sp[i]
                c[i] -= ins[i]

    dfs(0)
    return found


def main():
    lines = sys.stdin.read().split("\n")
    n = int(lines[0])
    by_len = {}
    for line in lines[1:1 + n]:
        g, r = line.split()
        x, y = int(r[:r.index("A")]), int(r[r.index("A") + 1:-1])
        by_len.setdefault(len(g), []).append((g, x, y))
    for length in sorted(by_len):
        ans = solve(length, by_len[length])
        print(" ".join(ans) if ans else "None")


main()
