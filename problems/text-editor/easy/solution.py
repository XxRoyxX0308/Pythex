words = input().split()
q = int(input())
for _ in range(q):
    cmd = input().split()
    if cmd[0] == "ins":
        words.insert(int(cmd[1]) - 1, cmd[2])
    elif cmd[0] == "del":
        words.pop(int(cmd[1]) - 1)
    elif cmd[0] == "rep":
        old, new = cmd[1], cmd[2]
        words = [new if w == old else w for w in words]
    elif cmd[0] == "cnt":
        print(len(words))
print(" ".join(words) if words else "Empty")
