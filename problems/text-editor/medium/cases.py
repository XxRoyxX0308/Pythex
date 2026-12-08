from random import Random


def L(zh, en):
    """多語言文字：zh-Hant 與 en 都必須提供。"""
    return {"zh-Hant": zh, "en": en}


rng = Random(20261208)


def fmt(lines, cmds):
    return f"{len(lines)} {len(cmds)}\n" + "".join(s + "\n" for s in lines) + "".join(c + "\n" for c in cmds)


def random_case(m, q, vocab):
    """先放 q − 3 個只依位置操作的指令，最後再放會改變全文的 rp、ia 和 c。"""
    lines = [[rng.choice(vocab) for _ in range(rng.randint(2, 6))] for _ in range(m)]
    sizes = [len(x) for x in lines]
    cmds = []
    while len(cmds) < q - 3:
        op = rng.choice(["awf", "awa", "asf", "asa", "dw", "dl", "c"])
        i = rng.randrange(len(sizes))
        if op in ("awf", "awa") and sizes[i] > 0:
            cmds.append(f"{op} {i + 1} {rng.randint(1, sizes[i])} {rng.choice(vocab)}")
            sizes[i] += 1
        elif op in ("asf", "asa"):
            k = rng.randint(1, 3)
            cmds.append(f"{op} {i + 1} " + " ".join(rng.choice(vocab) for _ in range(k)))
            sizes[i] += k
        elif op == "dw" and sizes[i] > 1:
            cmds.append(f"dw {i + 1} {rng.randint(1, sizes[i])}")
            sizes[i] -= 1
        elif op == "dl" and len(sizes) > 2:
            cmds.append(f"dl {i + 1}")
            sizes.pop(i)
        elif op == "c":
            cmds.append("c")
    cmds += [f"rp {rng.choice(vocab)} {rng.choice(vocab)}", f"ia {rng.choice(vocab)} {rng.choice(vocab)}", "c"]
    return fmt([" ".join(x) for x in lines], cmds)


SAMPLES = [
    {
        "input": fmt(["Hello good morning", "This is my pen"],
                     ["awa 1 2 amazing", "c", "dl 1", "rp pen earth", "if is New", "c"]),
        "explain": L("第一個 c 時文章是 Hello good amazing morning / This is my pen，共 8 個字。刪掉第 1 行後，把 pen 換成 earth，再在 is 前面加上 New（This 不是 is，不會被影響），第二個 c 輸出 5。",
                     "At the first c the text is Hello good amazing morning / This is my pen: 8 words. After deleting line 1, pen becomes earth and New is added before is (This is not is, so it is unaffected). The second c prints 5."),
    },
    {
        "input": fmt(["Pen", "Pineapple", "Orange Pen", "Ugh", "Apple"],
                     ["dl 3", "awa 2 1 Pen", "ia Apple Pen", "awf 1 1 Apple", "asf 4 Pen Pineapple"]),
        "explain": L("刪掉第 3 行後剩 4 行。asf 4 是把 Pen Pineapple 加在第 4 行（Apple Pen）的最前面，不是新增一行。",
                     "After deleting line 3, four lines remain. asf 4 puts Pen Pineapple at the front of line 4 (Apple Pen). It does not add a new line."),
    },
]

HIDDEN = [
    {
        "label": L("一行的字全部被刪掉", "Every word of a line is deleted"),
        "kind": "edge",
        "input": fmt(["This is line one", "This is line two"], ["dw 1 1", "dw 1 2", "dw 1 2", "dw 1 1", "c"]),
        "hint": L("一行的字刪光後，那一行仍然存在，要輸出成一個空行。", "A line whose words are all deleted still exists. Print it as an empty line."),
    },
    {
        "label": L("插入的字和要找的字一樣", "The inserted word equals the key"),
        "kind": "edge",
        "input": fmt(["go go stop", "stop go"], ["ia go go", "if stop stop", "c"]),
        "hint": L("if / ia 只看原本的字；新插入的字不能再被當成 key 處理，否則會插個不停。",
                  "if / ia only look at the original words. A newly inserted word must not be treated as a key again, or the insertion never ends."),
    },
    {
        "label": L("只替換完整的字", "Only whole words are replaced"),
        "kind": "edge",
        "input": fmt(["is this his island", "Is is IS"], ["rp is was", "ia was too"]),
        "hint": L("this、his、island 裡面都有 is，但它們不是 is 這個字；Is 和 IS 的大小寫也不同。",
                  "this, his and island contain is but are not the word is. Is and IS differ in case."),
    },
    {
        "label": L("c 出現在中間，之後文章還會改變", "c appears in the middle and the text changes afterwards"),
        "kind": "boundary",
        "input": fmt(["Morning mom", "Morning dear", "What is for breakfast"],
                     ["c", "if Morning Good", "c", "dl 1", "c", "rp Morning night"]),
        "hint": L("c 要輸出「執行到這個指令時」的字數，所有 c 的輸出都在最後的文章之前。",
                  "c prints the word count at the moment it runs. All c outputs come before the final text."),
    },
    {
        "label": L("刪除行之後行號往前移", "Line numbers shift after a line is deleted"),
        "kind": "boundary",
        "input": fmt(["a b", "c d", "e f", "g h"], ["dl 2", "dl 2", "asa 2 end", "awf 1 2 x"]),
    },
    {
        "label": L("在最後一個字後面插入", "Insert after the last word"),
        "kind": "boundary",
        "input": fmt(["red green blue", "one"], ["awa 1 3 white", "awa 2 1 two", "awf 2 1 zero", "c"]),
    },
    {
        "label": L("替換後的字又被替換", "A replaced word is replaced again"),
        "kind": "normal",
        "input": fmt(["cat dog cat", "dog bird"], ["rp cat dog", "rp dog fish", "ia fish bowl", "c"]),
    },
    {
        "label": L("10 個隨機指令 (1)", "10 random commands (1)"),
        "kind": "normal",
        "input": random_case(4, 10, ["Apple", "Pen", "apple", "pen", "Pine"]),
    },
    {
        "label": L("10 個隨機指令 (2)", "10 random commands (2)"),
        "kind": "normal",
        "input": random_case(6, 10, ["is", "was", "This", "were", "ha"]),
    },
]
