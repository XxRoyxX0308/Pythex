# 常見錯誤：看板沒有字時直接輸出空行，沒有輸出 Empty。
words = input().split()
q = int(input())
for _ in range(q):
    cmd = input().split()
    if cmd[0] == "ins":
        words.insert(int(cmd[1]) - 1, cmd[2])
    elif cmd[0] == "del":
        words.pop(int(cmd[1]) - 1)
    elif cmd[0] == "rep":
        words = [cmd[2] if w == cmd[1] else w for w in words]
    elif cmd[0] == "cnt":
        print(len(words))
print(" ".join(words))
