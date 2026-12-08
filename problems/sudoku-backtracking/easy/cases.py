def L(zh, en):
    """多語言文字：zh-Hant 與 en 都必須提供。"""
    return {"zh-Hant": zh, "en": en}


def grid(text):
    """'0200/3002/4000/0003' → 4 行輸入。"""
    return "".join(" ".join(row) + "\n" for row in text.split("/"))


def blank(solved, cells):
    """把完成的花圃 solved 中 cells 列出的格子挖空。"""
    rows = [list(r) for r in solved.split("/")]
    for r, c in cells:
        rows[r][c] = "0"
    return grid("/".join("".join(r) for r in rows))


SAMPLES = [
    {
        "input": grid("0200/3002/4000/0003"),
        "explain": L("左上角那格：同一排已經有 2，同一直行已經有 3、4，只剩 1 可以填。依這樣逐格推下去，只有一種填法。",
                     "Look at the top-left cell: its row already has 2 and its column already has 3 and 4, so only 1 fits. Reasoning cell by cell like this leads to exactly one filling."),
    },
    {
        "input": grid("0000/1403/4300/0000"),
        "explain": L("第一排和最後一排全空，但直行與區塊的限制讓答案仍然唯一。",
                     "The first and last rows are completely empty, but the column and section rules still force a single answer."),
    },
]

HIDDEN = [
    {
        "label": L("只剩一個空格", "Only one empty cell"),
        "kind": "edge",
        "input": blank("3412/1243/4321/2134", [(2, 1)]),
    },
    {
        "label": L("花圃已經種滿，沒有空格", "The bed is already full"),
        "kind": "edge",
        "input": grid("4321/2134/3412/1243"),
        "hint": L("沒有空格時，直接把原本的花圃印出來。你的遞迴有沒有正確處理「一開始就沒有空格」？",
                  "With no empty cells, print the bed as it is. Does your recursion handle the case where there is nothing to fill?"),
    },
    {
        "label": L("只有 4 格種了花", "Only 4 cells are planted"),
        "kind": "edge",
        "input": grid("0020/0040/0400/0100"),
        "hint": L("只看橫排與直行時，這題有好幾種填法；少了 2 × 2 區塊的檢查就會填錯。",
                  "Looking only at rows and columns, this bed has several fillings. Without the 2 × 2 section check you will fill it wrong."),
    },
    {
        "label": L("第一整排都是空格", "The whole first row is empty"),
        "kind": "boundary",
        "input": blank("1243/4321/3412/2134", [(0, c) for c in range(4)]),
    },
    {
        "label": L("右下區塊全部空白", "The bottom-right section is empty"),
        "kind": "boundary",
        "input": blank("1234/3421/4312/2143", [(2, 2), (2, 3), (3, 2), (3, 3)]),
        "hint": L("檢查右下區塊時，區塊左上角應該是 (2, 2)。確認你算區塊起點的公式。",
                  "When checking the bottom-right section, its top-left corner is (2, 2). Check how you compute where a section starts."),
    },
    {
        "label": L("下半部的區塊決定答案", "The bottom sections decide the answer"),
        "kind": "normal",
        "input": grid("1003/4000/0010/0000"),
        "hint": L("第 3、4 排屬於下面兩個區塊，區塊的起點是 r // 2 * 2，不是 r // 2。",
                  "Rows 3 and 4 belong to the bottom sections. A section starts at r // 2 * 2, not r // 2."),
    },
    {
        "label": L("前兩排幾乎全空", "The first two rows are almost empty"),
        "kind": "normal",
        "input": grid("0000/0100/3010/0040"),
    },
    {
        "label": L("四個角落提示", "Clues in the four corners"),
        "kind": "normal",
        "input": grid("3000/0000/0001/2004"),
    },
]
