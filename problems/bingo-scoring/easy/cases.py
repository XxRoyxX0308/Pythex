from random import Random


def L(zh, en):
    """多語言文字：zh-Hant 與 en 都必須提供。"""
    return {"zh-Hant": zh, "en": en}


rng = Random(20261201)


def fmt(card, visits):
    body = "".join(" ".join(map(str, row)) + "\n" for row in card)
    return f"{len(card)}\n{body}{len(visits)}\n{' '.join(map(str, visits))}\n"


def shuffled(n):
    vals = list(range(1, n * n + 1))
    rng.shuffle(vals)
    return [vals[r * n:(r + 1) * n] for r in range(n)]


def cells(card, pos):
    return [card[r][c] for r, c in pos]


def fill_with(card, pos):
    """蓋 pos 這些格子，順序打亂。"""
    vs = cells(card, pos)
    rng.shuffle(vs)
    return vs


SAMPLE_CARD = [[8, 1, 6], [3, 5, 7], [4, 9, 2]]

C5 = shuffled(5)
C6 = shuffled(6)
C8A = shuffled(8)
C8B = shuffled(8)
C4 = shuffled(4)
C7 = shuffled(7)

# 只蓋右上到左下的對角線
ANTI = fill_with(C6, [(i, 5 - i) for i in range(6)])
# 一個橫排 + 一個直行
ROW_COL = list(dict.fromkeys(cells(C5, [(2, c) for c in range(5)]) + cells(C5, [(r, 4) for r in range(5)])))
# 排序過的卡片被打亂後，前 N 個編號不再是同一排
SORTED_TRAP = [[r * 4 + c + 1 for c in range(4)] for r in range(4)]
rng.shuffle(SORTED_TRAP)
for row in SORTED_TRAP:
    rng.shuffle(row)
# 兩條對角線都完成，N 是奇數（中心格共用）
BOTH_DIAG = list(dict.fromkeys(cells(C7, [(i, i) for i in range(7)]) + cells(C7, [(i, 6 - i) for i in range(7)])))
ALL8 = [v for row in C8A for v in row]
rng.shuffle(ALL8)

SAMPLES = [
    {
        "input": fmt(SAMPLE_CARD, [8, 5, 6, 2, 1]),
        "explain": L("第一排 8 1 6 全部蓋章，左上到右下的對角線 8 5 2 也全部蓋章，共 2 條。",
                     "The first row 8 1 6 is fully stamped, and so is the diagonal 8 5 2. That makes 2 lines."),
    },
    {
        "input": fmt(SAMPLE_CARD, [6, 5, 4, 3, 7]),
        "explain": L("右上到左下的對角線 6 5 4 完成，中間的橫排 3 5 7 也完成，共 2 條。",
                     "The diagonal 6 5 4 (top-right to bottom-left) is complete, and so is the middle row 3 5 7. That makes 2 lines."),
    },
]

HIDDEN = [
    {
        "label": L("整張卡都蓋滿了", "The whole card is stamped"),
        "kind": "edge",
        "input": fmt(C8A, ALL8),
        "hint": L("全部蓋滿時，N 個橫排、N 個直行和 2 條對角線都完成，共 2N + 2 條。",
                  "When every cell is stamped, all N rows, N columns and both diagonals are complete: 2N + 2 lines."),
    },
    {
        "label": L("一條線都沒有完成", "No line is completed"),
        "kind": "edge",
        "input": fmt(C4, [C4[0][0], C4[1][2], C4[2][1], C4[3][3], C4[0][3]]),
    },
    {
        "label": L("只完成右上到左下的對角線", "Only the top-right to bottom-left diagonal is completed"),
        "kind": "edge",
        "input": fmt(C6, ANTI),
        "hint": L("右上到左下的對角線是 card[i][N - 1 - i]，不要只檢查左上到右下那條。",
                  "The top-right to bottom-left diagonal is card[i][N - 1 - i]. Do not check only the other diagonal."),
    },
    {
        "label": L("兩條對角線都完成，N 是奇數", "Both diagonals are completed and N is odd"),
        "kind": "boundary",
        "input": fmt(C7, BOTH_DIAG),
    },
    {
        "label": L("一個橫排加一個直行", "One row and one column"),
        "kind": "boundary",
        "input": fmt(C5, ROW_COL),
    },
    {
        "label": L("卡片上的數字沒有照順序排", "The numbers on the card are not in order"),
        "kind": "boundary",
        "input": fmt(SORTED_TRAP, [1, 2, 3, 4, 5, 9, 13]),
        "hint": L("不能用編號直接推算位置（例如 (v - 1) // N），要照卡片上實際的位置判斷。",
                  "You cannot compute a position from the number itself (such as (v - 1) // N). Use the actual position on the card."),
    },
    {
        "label": L("N = 8，逛了 48 個展區", "N = 8, 48 exhibits visited"),
        "kind": "normal",
        "input": fmt(C8B, rng.sample(range(1, 65), 48)),
    },
    {
        "label": L("N = 5，逛了 20 個展區", "N = 5, 20 exhibits visited"),
        "kind": "normal",
        "input": fmt(shuffled(5), rng.sample(range(1, 26), 20)),
    },
]
