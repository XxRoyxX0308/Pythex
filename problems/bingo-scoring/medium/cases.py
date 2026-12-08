from random import Random


def L(zh, en):
    """多語言文字：zh-Hant 與 en 都必須提供。"""
    return {"zh-Hant": zh, "en": en}


rng = Random(20261202)


def fmt(a, b, calls):
    def grid(g):
        return "".join(" ".join(map(str, row)) + "\n" for row in g)
    return f"{len(a)}\n{len(calls)}\n{grid(a)}{grid(b)}{' '.join(map(str, calls))}\n"


def shuffled(n):
    vals = list(range(1, n * n + 1))
    rng.shuffle(vals)
    return [vals[r * n:(r + 1) * n] for r in range(n)]


def sorted_grid(n):
    return [[r * n + c + 1 for c in range(n)] for r in range(n)]


def pick(card, pos):
    out = []
    for r, c in pos:
        if card[r][c] not in out:
            out.append(card[r][c])
    return out


def row(n, r):
    return [(r, c) for c in range(n)]


def col(n, c):
    return [(r, c) for r in range(n)]


def diag(n):
    return [(i, i) for i in range(n)]


def anti(n):
    return [(i, n - 1 - i) for i in range(n)]


# T 型：A 完成第 1 排與第 2、3 行（兩個 T）；B 完成第 1 排與第 1、N 行（不算 T）
TA, TB = shuffled(5), shuffled(5)
T_CALLS = pick(TA, row(5, 0) + col(5, 1) + col(5, 2))
T_CALLS += [v for v in pick(TB, row(5, 0) + col(5, 0) + col(5, 4)) if v not in T_CALLS]

# L 型 vs. 「第 1 排 + 第 N 行」
LA, LB = shuffled(4), shuffled(4)
L_CALLS = pick(LA, col(4, 0) + row(4, 3))
L_CALLS += [v for v in pick(LB, row(4, 0) + col(4, 3)) if v not in L_CALLS]

# X 型：A 兩條對角線（7 × 7），B 三條直行
XA, XB = shuffled(7), shuffled(7)
X_CALLS = pick(XA, diag(7) + anti(7))

# 同一張卡同時有 T、X、L
FULL6A, FULL6B = shuffled(6), shuffled(6)
ALL_SHAPES = pick(FULL6A, row(6, 0) + col(6, 0) + row(6, 5) + diag(6) + anti(6) + col(6, 3))

SAMPLES = [
    {
        "input": fmt(sorted_grid(3), [[1, 2, 5], [3, 7, 9], [4, 8, 6]], [1, 4, 7, 8, 9]),
        "explain": L("A 完成第 1 行（1 分）和第 3 排（1 分），兩者合起來是 L 型（3 分），共 5 分；B 沒有完成任何連線。",
                     "A completes column 1 (1 point) and row 3 (1 point), which together form an L-shape (3 points): 5 points in total. B completes nothing."),
    },
    {
        "input": fmt([[2, 5, 6], [1, 8, 7], [9, 3, 4]], [[8, 3, 7], [6, 5, 1], [9, 2, 4]], [2, 8, 4, 6, 9]),
        "explain": L("A 的兩條對角線 2 8 4、6 8 9 都完成：2 + X 型 3 = 5 分。B 的第 1 行 8 6 9 與第 3 排 9 2 4 完成：2 + L 型 3 = 5 分。平手。",
                     "A completes both diagonals 2 8 4 and 6 8 9: 2 + X-shape 3 = 5 points. B completes column 1 (8 6 9) and row 3 (9 2 4): 2 + L-shape 3 = 5 points. A tie."),
    },
    {
        "input": fmt([[15, 1, 2, 14], [9, 16, 4, 8], [3, 5, 13, 7], [10, 11, 6, 12]],
                     [[13, 15, 1, 16], [12, 14, 9, 11], [3, 8, 5, 6], [4, 10, 7, 2]],
                     [15, 1, 2, 14, 16, 5, 11, 4, 13, 6]),
        "explain": L("A 完成第 1 排、第 2 行、第 3 行：3 條連線 3 分，再加上兩個 T 型（第 1 排 + 第 2 行、第 1 排 + 第 3 行）各 2 分，共 7 分。B 完成第 1 排、第 4 行和左上到右下的對角線，共 3 分；第 4 行是最右邊的直行，不能和第 1 排組成 T 型。",
                     "A completes row 1, column 2 and column 3: 3 lines for 3 points, plus two T-shapes (row 1 + column 2, row 1 + column 3) worth 2 each, 7 points in total. B completes row 1, column 4 and the top-left to bottom-right diagonal: 3 points. Column 4 is the rightmost column, so it does not form a T-shape with row 1."),
    },
]

HIDDEN = [
    {
        "label": L("兩人都沒有任何連線", "Neither player completes a line"),
        "kind": "edge",
        "input": fmt(shuffled(4), shuffled(4), [1, 6, 11]),
        "hint": L("兩人都是 0 分時，輸出 0 0 和 Tie。", "When both have 0 points, print 0 0 and Tie."),
    },
    {
        "label": L("所有號碼都被圈選", "Every number is called"),
        "kind": "edge",
        "input": fmt(shuffled(5), shuffled(5), rng.sample(range(1, 26), 25)),
        "hint": L("全部圈滿時，所有連線與所有圖形都成立，兩人分數相同。",
                  "When every number is called, every line and every shape is complete, so both scores are equal."),
    },
    {
        "label": L("第 1 排加上最左、最右的直行不算 T 型", "Row 1 with the leftmost or rightmost column is not a T-shape"),
        "kind": "edge",
        "input": fmt(TA, TB, T_CALLS),
        "hint": L("T 型只算第 2 到第 N − 1 行的直行；同時完成好幾行時，每一個 T 型都要算 2 分。",
                  "A T-shape uses only columns 2 to N − 1. If several such columns are complete, each T-shape is worth 2 points."),
    },
    {
        "label": L("第 1 行 + 第 N 排，和第 1 排 + 第 N 行", "Column 1 + row N versus row 1 + column N"),
        "kind": "boundary",
        "input": fmt(LA, LB, L_CALLS),
        "hint": L("L 型是「第 1 個直行」加上「最後一個橫排」，其他角落的組合不算。",
                  "An L-shape is the first column plus the last row. Other corners do not count."),
    },
    {
        "label": L("X 型對上三條直行", "An X-shape against three columns"),
        "kind": "boundary",
        "input": fmt(XA, XB, X_CALLS + [v for v in pick(XB, col(7, 0) + col(7, 3) + col(7, 6)) if v not in X_CALLS]),
    },
    {
        "label": L("同一張卡同時有 T、X、L 型", "One card has T, X and L shapes at once"),
        "kind": "boundary",
        "input": fmt(FULL6A, FULL6B, ALL_SHAPES),
        "hint": L("圖形的分數是額外加上去的，組成圖形的每條連線仍然各算 1 分。",
                  "Shape points are a bonus. Each line that forms a shape still scores its own 1 point."),
    },
    {
        "label": L("N = 3 只有一個 T 型位置", "N = 3 has only one T-shape position"),
        "kind": "edge",
        "input": fmt(sorted_grid(3), [[3, 2, 1], [6, 5, 4], [9, 8, 7]], [1, 2, 3, 5, 8]),
    },
    {
        "label": L("N = 8 的隨機資料", "Random data: N = 8"),
        "kind": "normal",
        "input": fmt(shuffled(8), shuffled(8), rng.sample(range(1, 65), 50)),
    },
    {
        "label": L("N = 6 的隨機資料", "Random data: N = 6"),
        "kind": "normal",
        "input": fmt(shuffled(6), shuffled(6), rng.sample(range(1, 37), 30)),
    },
]
