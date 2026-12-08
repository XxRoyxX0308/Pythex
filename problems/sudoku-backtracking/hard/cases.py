def L(zh, en):
    """多語言文字：zh-Hant 與 en 都必須提供。"""
    return {"zh-Hant": zh, "en": en}


def batch(*puzzles):
    """每個題目是 81 個字元的字串（逐列由左到右，0 是空格）。"""
    text = f"{len(puzzles)}\n"
    for p in puzzles:
        for r in range(9):
            text += " ".join(p[r * 9:r * 9 + 9]) + "\n"
    return text


def dig(solved, cells):
    s = list(solved)
    for p in cells:
        s[p] = "0"
    return "".join(s)


# 30 個提示的題目：一般的回溯法就解得出來
B0 = "008051723000700408200040150000060300010000542500000090304080000980002000020036000"
B1 = "308400025000056300059082010000530060102860500000000098001000054000020006000940000"
B2 = "900436000080500000500000600295000810000009423000000960050904080008000070100807034"
B3 = "000100908000842500800000003000000000008900000560380072000000300347290080916000257"
B4 = "005000300394026080280000000038064010741908002006005400000000870009010005000000004"
B5 = "070000800020500946000002501000000005800000010050080000436250097905041002000063008"
SOL_B0 = "648951723159723468237648159492865317816397542573214896364189275981572634725436981"
SOL_B4 = "165847329394526781287391546538264917741938652926175438412659873879413265653782194"

# 17 到 19 個提示的題目：逐格從 1 試到 9 的暴力回溯會非常慢
A0 = "020010000100000000006090002070350000000000004003000870800000007000800000200105000"
A1 = "000010000060000010000000000100200000005036000023040800600020094000900000400800000"
A2 = "000010000050090000004000560792003006000007000400000380300000000000076000000000000"
A3 = "021000030000000100700040000007000400000080700004700050003009020000600000080000000"
A5 = "000000102060001000402300050091000800008070000006000070000000000000005008020000000"
A6 = "000000120000000000600008000006310850000000000000800090070001200003000000049000000"

DIAGONAL_CELLS = sorted({r * 9 + r for r in range(9)} | {r * 9 + 8 - r for r in range(9)})

SAMPLES = [
    {
        "input": batch(B1),
        "explain": L("只有一題。填好的盤面除了橫排、直行、3 × 3 區塊，兩條對角線也都剛好是 1 到 9。",
                     "One puzzle. In the completed grid, every row, column and 3 × 3 box, and both diagonals, contain 1 to 9 exactly once."),
    },
    {
        "input": batch(B2, B3),
        "explain": L("兩題，依輸入順序輸出，共 18 行，中間沒有空行。",
                     "Two puzzles, printed in input order: 18 lines with no blank line between them."),
    },
]

HIDDEN = [
    {
        "label": L("只有正中央一個空格", "Only the center cell is empty"),
        "kind": "edge",
        "input": batch(dig(SOL_B4, [40])),
        "hint": L("正中央的格子同時在兩條對角線上。", "The center cell lies on both diagonals."),
    },
    {
        "label": L("盤面已經填滿", "The grid is already full"),
        "kind": "edge",
        "input": batch(SOL_B0),
    },
    {
        "label": L("兩條對角線全部空白", "Both diagonals are completely empty"),
        "kind": "edge",
        "input": batch(dig(SOL_B4, DIAGONAL_CELLS)),
    },
    {
        "label": L("只看一般數獨規則會有很多種解", "Plain sudoku rules alone allow many solutions"),
        "kind": "normal",
        "input": batch(B0),
        "hint": L("這題只靠橫排、直行、區塊無法決定答案，兩條對角線的限制都要用上。",
                  "Rows, columns and boxes alone do not determine this answer. Both diagonal rules are needed."),
    },
    {
        "label": L("右上到左下的對角線決定答案", "The top-right to bottom-left diagonal decides the answer"),
        "kind": "boundary",
        "input": batch(B5),
        "hint": L("右上到左下那條對角線的格子滿足 r + c == 8。", "Cells on the top-right to bottom-left diagonal satisfy r + c == 8."),
    },
    {
        "label": L("一次 5 題，提示數較多", "5 puzzles with many clues"),
        "kind": "boundary",
        "input": batch(B0, B1, B4, B5, B3),
        "hint": L("每一題都要重新初始化所有記錄，前一題的狀態不能留下來。",
                  "Reset all your bookkeeping for each puzzle. Nothing from the previous puzzle may carry over."),
    },
    {
        "label": L("只有 18 個提示的題目", "A puzzle with only 18 clues"),
        "kind": "stress",
        "input": batch(A2),
        "hint": L("提示很少時，逐格從左上角開始、每格從 1 試到 9 會繞非常多遠路。試試每次先填「可以填的數字最少」的空格。",
                  "With so few clues, going cell by cell from the top-left and trying 1 to 9 wastes a huge amount of work. Try filling the cell with the fewest possible values first."),
    },
    {
        "label": L("3 題提示很少的題目", "3 puzzles with very few clues"),
        "kind": "stress",
        "input": batch(A1, A5, A6),
        "hint": L("用位元遮罩或集合記錄每排、每行、每區塊、每條對角線已經用過的數字，就不必每次重新掃描。",
                  "Track the numbers already used in each row, column, box and diagonal with bitmasks or sets, so you do not rescan every time."),
    },
    {
        "label": L("2 題提示很少的題目", "2 puzzles with very few clues"),
        "kind": "stress",
        "input": batch(A0, A3),
    },
]
