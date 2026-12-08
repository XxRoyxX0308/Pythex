n = int(input())
for _ in range(n):
    secret, guess = input().split()
    a = sum(1 for s, g in zip(secret, guess) if s == g)
    common = len(set(secret) & set(guess))
    print(f"{a}A{common - a}B")
