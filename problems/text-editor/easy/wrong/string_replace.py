# 常見錯誤：用字串的 replace 替換，連其他字裡面的片段也一起被換掉。
words = input().split()
q = int(input())
for _ in range(q):
    cmd = input().split()
    if cmd[0] == "ins":
        words.insert(int(cmd[1]) - 1, cmd[2])
    elif cmd[0] == "del":
        words.pop(int(cmd[1]) - 1)
    elif cmd[0] == "rep":
        words = " ".join(words).replace(cmd[1], cmd[2]).split()
    elif cmd[0] == "cnt":
        print(len(words))
print(" ".join(words) if words else "Empty")
