# 參考解：同一個字的所有出現位置屬於同一「組」（並查集），組的根記錄名稱與出現次數。
# rp old new 只要改名或合併兩組，不必掃描全文。
import sys


def main():
    data = sys.stdin.read().split("\n")
    m, q = map(int, data[0].split())
    parent, size, name = [], [], []
    root_of = {}                     # 目前的字 → 該組的根

    def find(x):
        r = x
        while parent[r] != r:
            r = parent[r]
        while parent[x] != r:
            parent[x], x = r, parent[x]
        return r

    def token(w):
        r = root_of.get(w)
        if r is None:
            r = len(parent)
            parent.append(r)
            size.append(0)
            name.append(w)
            root_of[w] = r
        size[r] += 1
        return r

    lines = [[token(w) for w in data[1 + i].split()] for i in range(m)]
    total = sum(len(line) for line in lines)
    out = []
    for k in range(q):
        cmd = data[1 + m + k].split()
        op = cmd[0]
        if op == "rp":
            old, new = cmd[1], cmd[2]
            if old == new or old not in root_of:
                continue
            r = root_of.pop(old)
            s = root_of.get(new)
            if s is None:
                name[r] = new
                root_of[new] = r
            else:
                if size[r] > size[s]:
                    r, s = s, r
                parent[r] = s
                size[s] += size[r]
                name[s] = new
                root_of[new] = s
        elif op == "dw":
            x = lines[int(cmd[1]) - 1].pop(int(cmd[2]) - 1)
            size[find(x)] -= 1
            total -= 1
        elif op == "awa":
            lines[int(cmd[1]) - 1].insert(int(cmd[2]), token(cmd[3]))
            total += 1
        elif op == "cnt":
            r = root_of.get(cmd[1])
            out.append(size[r] if r is not None else 0)
        elif op == "get":
            out.append(name[find(lines[int(cmd[1]) - 1][int(cmd[2]) - 1])])
        else:
            out.append(total)
    print("\n".join(map(str, out)))


main()
