from itertools import permutations
from random import Random


def L(zh, en):
    """多語言文字：zh-Hant 與 en 都必須提供。"""
    return {"zh-Hant": zh, "en": en}


rng = Random(20261211)


def score(code, guess):
    a = sum(1 for x, y in zip(code, guess) if x == y)
    return f"{a}A{len(set(code) & set(guess)) - a}B"


def fmt(clues):
    return f"{len(clues)}\n" + "".join(f"{g} {r}\n" for g, r in clues)


def rand_code():
    return "".join(rng.sample("0123456789", 4))


def game(secret, k):
    """對 secret 隨機猜 k 次，回傳真實的線索。"""
    return [(g, score(secret, g)) for g in (rand_code() for _ in range(k))]


ALL = ["".join(p) for p in permutations("0123456789", 4)]


def narrow(secret, limit):
    """一直加隨機猜測，直到剩下的可能密碼不超過 limit 個。"""
    clues, alive = [], ALL
    while len(alive) > limit:
        g = rand_code()
        r = score(secret, g)
        clues.append((g, r))
        alive = [c for c in alive if score(c, g) == r]
    return clues


SAMPLES = [
    {
        "input": fmt([("1234", "0A0B"), ("5678", "4A0B")]),
        "explain": L("5678 是 4A0B，密碼就是 5678，而且它和 1234 沒有共同數字，也符合 0A0B。",
                     "5678 gives 4A0B, so the code is 5678. It shares no digit with 1234, which matches 0A0B too."),
    },
    {
        "input": fmt([("1234", "2A0B"), ("5634", "0A2B"), ("1789", "1A0B")]),
        "explain": L("如果 3 或 4 在密碼裡，1234 和 5634 中它們的位置相同，會在 5634 得到 A，所以 3、4 都不在。於是 1、2 在第 1、2 位，5、6 在後兩位，1789 的 1A0B 也成立。符合的有 1256 和 1265，由小到大輸出。",
                     "If 3 or 4 were in the code, they sit in the same place in 1234 and 5634, so 5634 would score an A. Hence 3 and 4 are absent, 1 and 2 are in places 1 and 2, and 5 and 6 fill the last two places. 1789 scoring 1A0B agrees. The matching codes are 1256 and 1265, printed in increasing order."),
    },
]

HIDDEN = [
    {
        "label": L("線索互相矛盾，沒有任何密碼", "The clues contradict each other"),
        "kind": "edge",
        "input": fmt([("1234", "4A0B"), ("1243", "4A0B")]),
        "hint": L("找不到任何密碼時，只輸出一行 0。", "If no code fits, print only one line: 0."),
    },
    {
        "label": L("密碼以 0 開頭", "The code starts with 0"),
        "kind": "edge",
        "input": fmt([("0987", "4A0B")]),
        "hint": L("密碼是 4 個字元，0 開頭也算。如果用整數 1000 到 9999 列舉，會漏掉這些密碼。",
                  "A code is 4 characters and may start with 0. Enumerating the integers 1000 to 9999 misses these codes."),
    },
    {
        "label": L("只有一條 0A0B 線索", "A single 0A0B clue"),
        "kind": "edge",
        "input": fmt([("1357", "0A0B")]),
        "hint": L("剩下 6 個數字可以用，排列數是 6 × 5 × 4 × 3。密碼的 4 個數字必須都不同。",
                  "Six digits remain, giving 6 × 5 × 4 × 3 codes. The four digits of a code must all be different."),
    },
    {
        "label": L("全部數字都對但位置都錯", "All digits right but every position wrong"),
        "kind": "boundary",
        "input": fmt([("1234", "0A4B")]),
        "hint": L("B 只算位置不對的字元，A 與 B 不能重複計算。", "B counts only characters in the wrong place. A and B must not overlap."),
    },
    {
        "label": L("一次猜中", "Guessed exactly on the first try"),
        "kind": "boundary",
        "input": fmt([("4096", "4A0B"), ("9640", "0A4B")]),
    },
    {
        "label": L("很多條線索，只剩一個答案", "Many clues and a single answer"),
        "kind": "normal",
        "input": fmt(narrow("7031", 1)),
    },
    {
        "label": L("剩下好幾個可能的密碼", "Several codes remain possible"),
        "kind": "normal",
        "input": fmt(narrow("2580", 8)),
    },
    {
        "label": L("隨機的 3 條線索", "Three random clues"),
        "kind": "normal",
        "input": fmt(game("0619", 3)),
    },
]
