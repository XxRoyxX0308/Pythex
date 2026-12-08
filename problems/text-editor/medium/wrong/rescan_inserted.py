# 常見錯誤：ia 一邊插入一邊往後掃，下一輪又檢查剛插入的字；key 和 word 相同時會停不下來。
m, q = map(int, input().split())
text = [input().split() for _ in range(m)]


def insert_around(key, word, before):
    for line in text:
        j = 0
        while j < len(line):
            if line[j] == key:
                if before:
                    line.insert(j, word)
                    j += 1
                else:
                    line.insert(j + 1, word)   # 下一輪會檢查剛插入的字
            j += 1


for _ in range(q):
    cmd = input().split()
    op = cmd[0]
    if op in ("awf", "awa"):
        i, n, word = int(cmd[1]) - 1, int(cmd[2]) - 1, cmd[3]
        text[i].insert(n if op == "awf" else n + 1, word)
    elif op == "asf":
        i = int(cmd[1]) - 1
        text[i] = cmd[2:] + text[i]
    elif op == "asa":
        i = int(cmd[1]) - 1
        text[i] = text[i] + cmd[2:]
    elif op in ("if", "ia"):
        insert_around(cmd[1], cmd[2], op == "if")
    elif op == "dw":
        text[int(cmd[1]) - 1].pop(int(cmd[2]) - 1)
    elif op == "dl":
        text.pop(int(cmd[1]) - 1)
    elif op == "rp":
        old, new = cmd[1], cmd[2]
        text = [[new if w == old else w for w in line] for line in text]
    elif op == "c":
        print(sum(len(line) for line in text))

for line in text:
    print(" ".join(line))
