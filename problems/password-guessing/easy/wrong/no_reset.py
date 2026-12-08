# 常見錯誤：計數器只在迴圈外面歸零一次，每一組都累加了前一組的結果。
n = int(input())
a = b = 0
for _ in range(n):
    secret, guess = input().split()
    for i, g in enumerate(guess):
        if secret[i] == g:
            a += 1
        elif g in secret:
            b += 1
    print(f"{a}A{b}B")
