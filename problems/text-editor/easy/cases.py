from random import Random


def L(zh, en):
    """多語言文字：zh-Hant 與 en 都必須提供。"""
    return {"zh-Hant": zh, "en": en}


rng = Random(20261207)


def fmt(text, cmds):
    return f"{text}\n{len(cmds)}\n" + "".join(c + "\n" for c in cmds)


def random_case(n_words, n_cmds, vocab):
    words = [rng.choice(vocab) for _ in range(n_words)]
    cur = len(words)
    cmds = []
    for _ in range(n_cmds):
        op = rng.choice(["ins", "ins", "del", "rep", "rep", "cnt"])
        if op == "del" and cur == 0:
            op = "ins"
        if op == "ins":
            cmds.append(f"ins {rng.randint(1, cur + 1)} {rng.choice(vocab)}")
            cur += 1
        elif op == "del":
            cmds.append(f"del {rng.randint(1, cur)}")
            cur -= 1
        elif op == "rep":
            cmds.append(f"rep {rng.choice(vocab)} {rng.choice(vocab)}")
        else:
            cmds.append("cnt")
    return fmt(" ".join(words), cmds)


SAMPLES = [
    {
        "input": fmt("Welcome to the night market", ["ins 4 busy", "del 2", "cnt", "rep the our"]),
        "explain": L("插入後是 Welcome to the busy night market；刪掉第 2 個字 to，剩 5 個字；最後把 the 換成 our。",
                     "After the insert: Welcome to the busy night market. Deleting word 2 (to) leaves 5 words. Finally the becomes our."),
    },
    {
        "input": fmt("Sale", ["del 1", "cnt", "ins 1 Closed", "ins 2 today", "rep Sale Open"]),
        "explain": L("刪掉唯一的字之後字數是 0，接著在最前面插入 Closed，再插在第 2 個位置（也就是最後面）。最後一個指令找不到 Sale，不會改變任何字。",
                     "After deleting the only word, the count is 0. Then Closed is inserted first, and today goes to position 2, the end. The last command finds no Sale, so nothing changes."),
    },
]

HIDDEN = [
    {
        "label": L("所有字都被刪掉", "Every word is deleted"),
        "kind": "edge",
        "input": fmt("Grand Opening", ["del 2", "del 1", "cnt"]),
        "hint": L("看板上一個字都沒有時，最後要輸出 Empty。", "When the marquee has no words left, print Empty at the end."),
    },
    {
        "label": L("替換只比對完整的字", "Replacing matches whole words only"),
        "kind": "edge",
        "input": fmt("This is his island", ["rep is IS", "rep land sea"]),
        "hint": L("This、his、island 裡面都有 is，但它們不是 is 這個字。不要對整行字串用 replace。",
                  "This, his and island all contain is, but none of them is the word is. Do not call replace on the whole line."),
    },
    {
        "label": L("大小寫不同的字", "Words that differ only in case"),
        "kind": "edge",
        "input": fmt("Tea tea TEA tea", ["rep tea coffee", "cnt"]),
    },
    {
        "label": L("插在最後面 (n = 字數 + 1)", "Insert at the very end (n = word count + 1)"),
        "kind": "boundary",
        "input": fmt("Fresh juice", ["ins 3 here", "ins 1 Get", "ins 5 now"]),
        "hint": L("ins n w 是插在第 n 個字前面，n 從 1 開始；n 等於字數 + 1 代表接在最後。",
                  "ins n w inserts before word n, counting from 1. n equal to the word count + 1 means appending at the end."),
    },
    {
        "label": L("新字換回舊字", "A replacement is replaced back"),
        "kind": "boundary",
        "input": fmt("A B A B", ["rep A B", "cnt", "rep B C", "rep C A"]),
    },
    {
        "label": L("同一個位置連續刪除", "Deleting the same position repeatedly"),
        "kind": "boundary",
        "input": fmt("one two three four five", ["del 2", "del 2", "del 2", "cnt"]),
    },
    {
        "label": L("30 個隨機指令", "30 random commands"),
        "kind": "normal",
        "input": random_case(8, 30, ["big", "Big", "sale", "fish", "tea", "hot", "is"]),
    },
    {
        "label": L("50 個隨機指令", "50 random commands"),
        "kind": "normal",
        "input": random_case(15, 50, ["a", "b", "c", "ab", "A"]),
    },
]
