# 常見錯誤：每個字記錄在「名字 → 位置清單」裡，rp 時把 old 的每個位置逐一改名。
# 同一群很大又一直被來回替換時，每次都要動上千個字而超時。
import sys

data = sys.stdin.read().split("\n")
m, q = map(int, data[0].split())
groups = {}
count = {}


def cell(w):
    c = [w]
    groups.setdefault(w, []).append(c)
    count[w] = count.get(w, 0) + 1
    return c


lines = [[cell(w) for w in data[1 + i].split()] for i in range(m)]
total = sum(len(line) for line in lines)
out = []
for k in range(q):
    cmd = data[1 + m + k].split()
    op = cmd[0]
    if op == "rp":
        old, new = cmd[1], cmd[2]
        if old == new or old not in groups:
            continue
        cells = groups.pop(old)
        for c in cells:
            c[0] = new
        groups.setdefault(new, []).extend(cells)
        count[new] = count.get(new, 0) + count.pop(old)
    elif op == "dw":
        c = lines[int(cmd[1]) - 1].pop(int(cmd[2]) - 1)
        count[c[0]] -= 1
        total -= 1
    elif op == "awa":
        lines[int(cmd[1]) - 1].insert(int(cmd[2]), cell(cmd[3]))
        total += 1
    elif op == "cnt":
        out.append(count.get(cmd[1], 0))
    elif op == "get":
        out.append(lines[int(cmd[1]) - 1][int(cmd[2]) - 1][0])
    else:
        out.append(total)
print("\n".join(map(str, out)))
