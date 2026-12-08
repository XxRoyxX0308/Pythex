from random import Random


def L(zh, en):
    """多語言文字：zh-Hant 與 en 都必須提供。"""
    return {"zh-Hant": zh, "en": en}


rng = Random(20261210)
CHARS = "ABCDEFGHabcdefgh0123456789@#$!_"


def fmt(pairs):
    return f"{len(pairs)}\n" + "".join(f"{s} {g}\n" for s, g in pairs)


def rand_word(k):
    return "".join(rng.sample(CHARS, k))


def related(secret):
    """和 secret 有部分相同字元的猜測。"""
    k = len(secret)
    pool = list(secret) + rng.sample([c for c in CHARS if c not in secret], k)
    return "".join(rng.sample(pool, k))


SAMPLES = [
    {
        "input": fmt([("1234", "1243"), ("Ab3!", "b!A9"), ("xyz", "xyz")]),
        "explain": L("1234 與 1243：1、2 位置也對（2A），3、4 有出現但位置不對（2B）。Ab3! 與 b!A9：b、!、A 都有出現但位置都不對，所以 0A3B。",
                     "1234 vs 1243: 1 and 2 are in the right places (2A), 3 and 4 appear but in the wrong places (2B). Ab3! vs b!A9: b, ! and A appear but all in the wrong places, so 0A3B."),
    },
]

HIDDEN = [
    {
        "label": L("完全沒有相同的字元", "No characters in common"),
        "kind": "edge",
        "input": fmt([("abcd", "1234"), ("@#", "$!")]),
    },
    {
        "label": L("只有一個字元", "Single-character strings"),
        "kind": "edge",
        "input": fmt([("a", "a"), ("a", "b"), ("Z", "z")]),
        "hint": L("大寫和小寫是不同的字元。", "Uppercase and lowercase letters are different characters."),
    },
    {
        "label": L("字元全部相同但順序完全打亂", "Same characters, completely different order"),
        "kind": "edge",
        "input": fmt([("abcd", "dcba"), ("12345", "51234")]),
        "hint": L("B 只算「有出現但位置不對」的字元，位置也對的已經算在 A 裡，不能重複計算。",
                  "B counts only characters that appear in the wrong place. Characters in the right place are already counted in A and must not be counted again."),
    },
    {
        "label": L("大小寫不同的字母", "Letters that differ only in case"),
        "kind": "boundary",
        "input": fmt([("aBcD", "AbCd"), ("Ab12", "aB12")]),
    },
    {
        "label": L("每一組都是完全猜中", "Every pair is an exact match"),
        "kind": "boundary",
        "input": fmt([("Q", "Q"), ("12", "12"), ("a@b#", "a@b#")]),
        "hint": L("每一組都要從 0 開始重新計算，不能沿用上一組的數字。", "Start counting from 0 for every pair. Do not reuse the numbers from the previous pair."),
    },
    {
        "label": L("長度 10 的字串", "Strings of length 10"),
        "kind": "boundary",
        "input": fmt([(s, related(s)) for s in (rand_word(10) for _ in range(5))]),
    },
    {
        "label": L("20 組隨機資料", "20 random pairs"),
        "kind": "normal",
        "input": fmt([(s, related(s)) for s in (rand_word(rng.randint(3, 8)) for _ in range(20))]),
    },
]
