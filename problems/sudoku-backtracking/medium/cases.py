def L(zh, en):
    """多語言文字：zh-Hant 與 en 都必須提供。"""
    return {"zh-Hant": zh, "en": en}


def grid(text):
    """'013060/006000/...' → 6 行輸入。"""
    return "".join(" ".join(row) + "\n" for row in text.split("/"))


SOLVED = "542631/163245/216354/354162/431526/625413"   # 一個正確的完整盤面

SAMPLES = [
    {
        "input": grid("012000/060003/000400/205060/000050/000100"),
        "explain": L("這份投稿剛好只有一種填法，輸出填好的盤面。",
                     "This submission has exactly one solution, so print the completed grid."),
    },
    {
        "input": grid("013060/006000/000405/000300/001600/025000"),
        "explain": L("有兩種不同的填法都符合規則，所以輸出 Multiple Solutions。",
                     "Two different fillings satisfy all the rules, so print Multiple Solutions."),
    },
    {
        "input": grid("060045/000600/500000/520300/000000/305010"),
        "explain": L("第 3、4 排的第 1 格都是 5，同一直行重複，怎麼填都不可能合法。",
                     "Rows 3 and 4 both have 5 in column 1. The column already repeats, so no filling can be valid."),
    },
]

HIDDEN = [
    {
        "label": L("盤面全部是空格", "The grid is completely empty"),
        "kind": "edge",
        "input": grid("000000/000000/000000/000000/000000/000000"),
        "hint": L("全空的盤面有非常多種填法。找到第二種解就可以停了，不需要全部數完。",
                  "An empty grid has a huge number of fillings. You can stop as soon as you find a second one."),
    },
    {
        "label": L("盤面已經填滿而且正確", "The grid is already full and correct"),
        "kind": "edge",
        "input": grid(SOLVED),
        "hint": L("沒有空格、也沒有衝突時，唯一的解就是盤面本身。",
                  "With no empty cells and no conflicts, the only solution is the grid itself."),
    },
    {
        "label": L("盤面已經填滿，但有兩格放錯", "The grid is full but two cells are wrong"),
        "kind": "edge",
        "input": grid("452631/163245/216354/354162/431526/625413"),
        "hint": L("沒有空格可以填，也要檢查題目本身是否合法。", "Even when there is nothing to fill, you must check that the grid itself is valid."),
    },
    {
        "label": L("題目給的數字在同一排重複", "Two given numbers repeat in the same row"),
        "kind": "edge",
        "input": grid("300300/100040/200050/004010/031000/020003"),
        "hint": L("題目給的數字已經衝突時，不管怎麼填都不合法，要輸出 No Solution。",
                  "If the given numbers already conflict, no filling can be valid. Print No Solution."),
    },
    {
        "label": L("給定數字只在區塊裡重複", "Two given numbers repeat only inside a section"),
        "kind": "edge",
        "input": grid("400000/004000/000000/000000/000000/000000"),
        "hint": L("這兩個 4 不在同一排、也不在同一直行，但在同一個 2 × 3 區塊裡。",
                  "The two 4s share neither a row nor a column, but they are in the same 2 × 3 section."),
    },
    {
        "label": L("剛好兩種解", "Exactly two solutions"),
        "kind": "boundary",
        "input": grid("000000/006050/500000/310560/030000/000302"),
        "hint": L("找到第一個解還不能結束，要繼續找看看有沒有第二個。",
                  "Finding the first solution is not the end. Keep searching for a second one."),
    },
    {
        "label": L("沒有直接衝突，但填不完", "No visible conflict, but it cannot be completed"),
        "kind": "boundary",
        "input": grid("300000/100040/200050/004010/031000/020003"),
        "hint": L("題目給的數字彼此沒有衝突，可是試遍所有可能都填不完，這時要輸出 No Solution。",
                  "The given numbers do not conflict, but every attempt gets stuck. Print No Solution."),
    },
    {
        "label": L("只差一格", "Only one cell is missing"),
        "kind": "boundary",
        "input": grid("542631/163245/216354/350162/431526/625413"),
    },
    {
        "label": L("需要多次回溯的唯一解", "A unique solution that needs a lot of backtracking"),
        "kind": "normal",
        "input": grid("000000/000360/600001/005000/001004/060200"),
    },
    {
        "label": L("一般的唯一解題目 (1)", "A regular puzzle with one solution (1)"),
        "kind": "normal",
        "input": grid("000000/100040/200050/004010/031000/020003"),
    },
    {
        "label": L("一般的唯一解題目 (2)", "A regular puzzle with one solution (2)"),
        "kind": "normal",
        "input": grid("060045/000600/500000/020300/000000/305010"),
    },
]
