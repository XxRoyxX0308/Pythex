# 常見錯誤：把 n 當成從 0 開始的索引，插入與刪除都差一個位置。
words = input().split()
q = int(input())
for _ in range(q):
    cmd = input().split()
    if cmd[0] == "ins":
        words.insert(int(cmd[1]), cmd[2])
    elif cmd[0] == "del":
        n = int(cmd[1])
        if n < len(words):
            words.pop(n)
        else:
            words.pop()
    elif cmd[0] == "rep":
        words = [cmd[2] if w == cmd[1] else w for w in words]
    elif cmd[0] == "cnt":
        print(len(words))
print(" ".join(words) if words else "Empty")
