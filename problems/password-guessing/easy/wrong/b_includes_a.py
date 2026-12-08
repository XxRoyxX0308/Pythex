# 常見錯誤：B 直接用「共同字元數」，把位置也對的字元重複算進 B。
n = int(input())
for _ in range(n):
    secret, guess = input().split()
    a = sum(1 for s, g in zip(secret, guess) if s == g)
    b = sum(1 for g in guess if g in secret)
    print(f"{a}A{b}B")
