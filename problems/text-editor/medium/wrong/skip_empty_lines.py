# 常見錯誤：輸出時跳過沒有字的行（題目要求空行也要輸出）。
m, q = map(int, input().split())
text = [input().split() for _ in range(m)]


def insert_around(key, word, before):
    """在每個 key 的前面或後面插入 word；只看原本的字，新插入的字不會再被比對。"""
    for i, line in enumerate(text):
        new_line = []
        for w in line:
            if w == key and before:
                new_line.append(word)
            new_line.append(w)
            if w == key and not before:
                new_line.append(word)
        text[i] = new_line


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
    if line:
        print(" ".join(line))
