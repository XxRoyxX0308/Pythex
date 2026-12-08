# 常見錯誤：比對前先轉成小寫，把大寫和小寫字母當成同一個字元。
n = int(input())
for _ in range(n):
    secret, guess = input().lower().split()
    a = sum(1 for s, g in zip(secret, guess) if s == g)
    common = len(set(secret) & set(guess))
    print(f"{a}A{common - a}B")
