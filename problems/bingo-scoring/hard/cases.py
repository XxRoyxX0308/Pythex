from random import Random


def L(zh, en):
    """多語言文字：zh-Hant 與 en 都必須提供。"""
    return {"zh-Hant": zh, "en": en}


rng = Random(20261203)


def fmt(k, cards, calls):
    n = len(cards[0])
    body = "".join(" ".join(map(str, row)) + "\n" for card in cards for row in card)
    return f"{len(cards)} {n} {k}\n{body}{len(calls)}\n{' '.join(map(str, calls))}\n"


def shuffled(n):
    vals = list(range(1, n * n + 1))
    rng.shuffle(vals)
    return [vals[r * n:(r + 1) * n] for r in range(n)]


def sorted_grid(n):
    return [[r * n + c + 1 for c in range(n)] for r in range(n)]


def full_order(n):
    vals = list(range(1, n * n + 1))
    rng.shuffle(vals)
    return vals


def seq(card, pos):
    out = []
    for r, c in pos:
        if card[r][c] not in out:
            out.append(card[r][c])
    return out


# 第 1 排最後才完成：完成的那一刻要一次補上之前所有直行的 T 型分數
G5 = sorted_grid(5)
ROW_LAST = seq(G5, [(r, c) for c in (1, 2, 3) for r in range(1, 5)] + [(0, c) for c in range(5)])
# 第 1 行在第 N 排之後才完成（L 型）
L_LATE = seq(G5, [(4, c) for c in range(5)] + [(r, 0) for r in range(5)])
# 圈一格同時完成第 1 排與第 3 行
SAME_CELL = seq(G5, [(r, 2) for r in range(1, 5)] + [(0, c) for c in (0, 1, 3, 4)] + [(0, 2)])

SAMPLES = [
    {
        "input": fmt(5, [sorted_grid(3), [[1, 2, 5], [3, 7, 9], [4, 8, 6]], [[3, 2, 1], [6, 5, 4], [9, 8, 7]]],
                     [1, 4, 7, 8, 9, 5, 3, 2, 6]),
        "explain": L("玩家 1 在第 5 個號碼（9）時完成第 1 行與第 3 排，加上 L 型共 5 分，達到 K = 5。全部號碼圈完後，三位玩家都是 4N + 4 = 16 分。",
                     "Player 1 completes column 1 and row 3 at call 5 (number 9). With the L-shape that is 5 points, reaching K = 5. After all calls, all three players have 4N + 4 = 16 points."),
    },
    {
        "input": fmt(3, [sorted_grid(4), shuffled(4)], [1, 2, 3, 4, 6, 10, 14]),
        "explain": L("玩家 1 在第 4 個號碼完成第 1 排（1 分），第 7 個號碼完成第 2 行，再加上 T 型 2 分，共 4 分，此時第一次達到 K = 3。",
                     "Player 1 completes row 1 at call 4 (1 point). At call 7 column 2 is completed, which adds 1 point plus 2 for the T-shape: 4 points, reaching K = 3 for the first time."),
    },
]

HIDDEN = [
    {
        "label": L("K = 1：第一條連線就達標", "K = 1: the first line is enough"),
        "kind": "edge",
        "input": fmt(1, [shuffled(6) for _ in range(5)], full_order(6)),
    },
    {
        "label": L("K 比可能的最高分還大", "K is larger than any possible score"),
        "kind": "edge",
        "input": fmt(200, [shuffled(7) for _ in range(4)], full_order(7)),
        "hint": L("沒有人達標時，第二行全部輸出 -1，但第一行的分數還是要算。",
                  "If nobody reaches K, the second line is all -1, but the scores on the first line still have to be computed."),
    },
    {
        "label": L("分數剛好等於 K", "A score exactly equal to K"),
        "kind": "edge",
        "input": fmt(5, [sorted_grid(4), shuffled(4)], [1, 5, 9, 13, 14, 15, 16]),
        "hint": L("「達到 K 分」是分數大於或等於 K。", "\"Reaching K\" means the score is greater than or equal to K."),
    },
    {
        "label": L("第 1 排在中間的直行之後才完成", "Row 1 is completed after the middle columns"),
        "kind": "boundary",
        "input": fmt(9, [G5, shuffled(5)], ROW_LAST),
        "hint": L("第 1 排完成的那一刻，之前已經完成的每一個中間直行都會組成 T 型，要一次加上去。",
                  "When row 1 is completed, every middle column that was already complete forms a T-shape. Add all of them at that moment."),
    },
    {
        "label": L("第 1 行在第 N 排之後才完成", "Column 1 is completed after row N"),
        "kind": "boundary",
        "input": fmt(5, [G5, shuffled(5)], L_LATE),
        "hint": L("L 型可能由第 N 排完成，也可能由第 1 行完成；兩種順序都要能加分。",
                  "An L-shape can be finished by row N or by column 1. Both orders must award the bonus."),
    },
    {
        "label": L("一個號碼同時完成第 1 排和中間的直行", "One number completes row 1 and a middle column at once"),
        "kind": "boundary",
        "input": fmt(4, [G5, shuffled(5)], SAME_CELL),
        "hint": L("同時完成兩條線時，T 型只能加一次。", "When two lines are completed at the same time, the T-shape is counted only once."),
    },
    {
        "label": L("10 張 8 × 8 卡片的隨機資料", "Random data: 10 cards of 8 × 8"),
        "kind": "normal",
        "input": fmt(12, [shuffled(8) for _ in range(10)], full_order(8)),
    },
    {
        "label": L("36 張 40 × 40 卡片，號碼全部圈完", "36 cards of 40 × 40, every number called"),
        "kind": "stress",
        "input": fmt(130, [shuffled(40) for _ in range(36)], full_order(40)),
        "hint": L("每圈一個號碼就重算整張卡的分數會太慢。只有經過那一格的橫排、直行、對角線可能剛完成，用計數器追蹤就好。",
                  "Recomputing the whole card after every call is too slow. Only the row, column and diagonals through that cell can have just been completed, so track them with counters."),
    },
    {
        "label": L("32 張 40 × 40 卡片，只圈 1560 個號碼", "32 cards of 40 × 40, only 1560 numbers called"),
        "kind": "stress",
        "input": fmt(20, [shuffled(40) for _ in range(32)], rng.sample(range(1, 1601), 1560)),
    },
]
