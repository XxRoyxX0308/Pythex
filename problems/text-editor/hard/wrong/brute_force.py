# 常見錯誤：答案正確，但每次 rp 都掃描全文、每次 cnt 都重新數一遍，資料大時超時。
import sys

data = sys.stdin.read().split("\n")
m, q = map(int, data[0].split())
lines = [data[1 + i].split() for i in range(m)]
out = []
for k in range(q):
    cmd = data[1 + m + k].split()
    op = cmd[0]
    if op == "rp":
        old, new = cmd[1], cmd[2]
        lines = [[new if w == old else w for w in line] for line in lines]
    elif op == "dw":
        lines[int(cmd[1]) - 1].pop(int(cmd[2]) - 1)
    elif op == "awa":
        lines[int(cmd[1]) - 1].insert(int(cmd[2]), cmd[3])
    elif op == "cnt":
        out.append(sum(line.count(cmd[1]) for line in lines))
    elif op == "get":
        out.append(lines[int(cmd[1]) - 1][int(cmd[2]) - 1])
    else:
        out.append(sum(len(line) for line in lines))
print("\n".join(map(str, out)))
