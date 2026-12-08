from random import Random


def L(zh, en):
    """多語言文字：zh-Hant 與 en 都必須提供。"""
    return {"zh-Hant": zh, "en": en}


rng = Random(20261209)


def fmt(lines, cmds):
    return f"{len(lines)} {len(cmds)}\n" + "".join(" ".join(x) + "\n" for x in lines) + "".join(c + "\n" for c in cmds)


def make_vocab(k, lo=3, hi=6):
    letters = "abcdefghijklmnopqrstuvwxyz"
    out = set()
    while len(out) < k:
        out.add("".join(rng.choice(letters) for _ in range(rng.randint(lo, hi))))
    return sorted(out)


def random_case(n_lines, per_line, n_cmds, vocab, weights):
    """weights：rp, cnt, get, dw, awa, c 的比例。只產生合法的位置。"""
    lines = [[rng.choice(vocab) for _ in range(per_line)] for _ in range(n_lines)]
    sizes = [per_line] * n_lines
    ops = ["rp", "cnt", "get", "dw", "awa", "c"]
    cmds = []
    while len(cmds) < n_cmds:
        op = rng.choices(ops, weights)[0]
        i = rng.randrange(n_lines)
        if op == "rp":
            cmds.append(f"rp {rng.choice(vocab)} {rng.choice(vocab)}")
        elif op == "cnt":
            cmds.append(f"cnt {rng.choice(vocab)}")
        elif op == "get" and sizes[i] > 0:
            cmds.append(f"get {i + 1} {rng.randint(1, sizes[i])}")
        elif op == "dw" and sizes[i] > 0:
            cmds.append(f"dw {i + 1} {rng.randint(1, sizes[i])}")
            sizes[i] -= 1
        elif op == "awa":
            cmds.append(f"awa {i + 1} {rng.randint(0, sizes[i])} {rng.choice(vocab)}")
            sizes[i] += 1
        elif op == "c":
            cmds.append("c")
    return fmt(lines, cmds)


def ping_pong(n_lines, per_line, n_cmds):
    """大部分的字都是 red，指令不斷把 red 換成 blue 再換回來。"""
    others = make_vocab(50)
    lines = [["red" if rng.random() < 0.8 else rng.choice(others) for _ in range(per_line)] for _ in range(n_lines)]
    cmds = []
    cur = "red"
    while len(cmds) < n_cmds:
        r = rng.random()
        if r < 0.8:
            nxt = "blue" if cur == "red" else "red"
            cmds.append(f"rp {cur} {nxt}")
            cur = nxt
        elif r < 0.9:
            cmds.append(f"cnt {rng.choice(['red', 'blue'])}")
        else:
            cmds.append(f"get {rng.randint(1, n_lines)} {rng.randint(1, per_line)}")
    return fmt(lines, cmds)


V1 = make_vocab(30)
V2 = make_vocab(400, 3, 4)

SAMPLES = [
    {
        "input": fmt([["the", "cat", "saw", "the", "dog"], ["a", "dog", "and", "a", "cat"]],
                     ["cnt the", "rp cat dog", "cnt dog", "get 2 5", "dw 1 1", "awa 2 0 big", "c", "get 2 1"]),
        "explain": L("rp cat dog 之後全文有 4 個 dog，第 2 行第 5 個字變成 dog。刪掉第 1 行第 1 個字、在第 2 行最前面插入 big 之後，總字數仍是 10。",
                     "After rp cat dog there are 4 dogs, and word 5 of line 2 is now dog. After deleting word 1 of line 1 and inserting big at the front of line 2, the total is still 10."),
    },
    {
        "input": fmt([["red", "blue", "red"], ["green"]],
                     ["rp red blue", "rp blue green", "cnt green", "rp green red", "get 1 2", "cnt blue"]),
        "explain": L("red 先變成 blue，再和原本的 blue 一起變成 green，最後全部變成 red。此時已經沒有 blue。",
                     "red becomes blue, then together with the original blue becomes green, and finally everything becomes red. No blue is left."),
    },
]

HIDDEN = [
    {
        "label": L("替換成已經存在的字之後再替換", "Replace into an existing word, then replace again"),
        "kind": "edge",
        "input": fmt([["a", "b", "a", "b"], ["b", "c"]], ["rp a b", "cnt b", "rp b c", "cnt c", "get 1 2", "cnt b"]),
        "hint": L("old 換成 new 時，如果 new 已經存在，兩群字從此就是同一群；之後再替換 new，原本的 old 也要一起變。",
                  "When old is replaced by an existing new, the two groups become one. Replacing new later must also change the words that used to be old."),
    },
    {
        "label": L("替換不存在的字，或換成自己", "Replace a word that does not exist, or with itself"),
        "kind": "edge",
        "input": fmt([["x", "y"], ["y", "x"]], ["rp z x", "cnt x", "rp x x", "cnt x", "get 2 2", "c"]),
    },
    {
        "label": L("一行被刪空之後再插入", "A line is emptied and then filled again"),
        "kind": "edge",
        "input": fmt([["only"], ["two", "words"]], ["dw 1 1", "c", "awa 1 0 new", "awa 1 1 line", "get 1 2", "cnt only"]),
        "hint": L("awa i 0 word 代表插在第 i 行的最前面，空的行也可以這樣插入。",
                  "awa i 0 word inserts at the very front of line i, which also works for an empty line."),
    },
    {
        "label": L("被換掉的字又重新出現", "A replaced word appears again"),
        "kind": "boundary",
        "input": fmt([["a", "a", "b"]], ["rp a b", "awa 1 3 a", "cnt a", "cnt b", "rp a c", "get 1 1", "get 1 4"]),
        "hint": L("a 全部換成 b 之後，新插入的 a 是新的一群，和之前那些已經變成 b 的字無關。",
                  "After every a becomes b, a newly inserted a starts a new group that has nothing to do with the words that became b."),
    },
    {
        "label": L("名字繞一圈換回來", "Names go around in a circle"),
        "kind": "boundary",
        "input": fmt([["a", "b", "c"], ["c", "b", "a"]],
                     ["rp a d", "rp b a", "rp c b", "rp d c", "get 1 1", "get 1 2", "get 1 3", "cnt c"]),
    },
    {
        "label": L("刪除合併後的字", "Deleting words after a merge"),
        "kind": "boundary",
        "input": fmt([["p", "q", "p", "q", "p"]], ["rp p q", "dw 1 1", "dw 1 1", "cnt q", "rp q r", "cnt r", "c"]),
    },
    {
        "label": L("200 個隨機指令", "200 random commands"),
        "kind": "normal",
        "input": random_case(20, 8, 200, V1, [30, 20, 20, 10, 15, 5]),
    },
    {
        "label": L("兩萬個字、兩萬兩千個指令", "20,000 words and 22,000 commands"),
        "kind": "stress",
        "input": random_case(1000, 20, 22000, V2, [60, 15, 15, 4, 4, 2]),
        "hint": L("每次 rp 都掃描全文會太慢。讓每個位置記錄它屬於哪一「群」，rp 時只改群的名字或把兩群合併（並查集）。",
                  "Scanning the whole text on every rp is too slow. Let each position remember which group it belongs to, and on rp only rename a group or merge two groups (union-find)."),
    },
    {
        "label": L("大部分的字都一樣，來回替換一萬多次", "Most words are the same and get replaced back and forth over 10,000 times"),
        "kind": "stress",
        "input": ping_pong(1000, 20, 20000),
        "hint": L("就算只更新「是 old 的那些位置」，每次也要動到上千個字。改名字時能不能完全不碰那些位置？",
                  "Even updating only the positions holding old touches thousands of words each time. Can a rename avoid touching those positions at all?"),
    },
]
