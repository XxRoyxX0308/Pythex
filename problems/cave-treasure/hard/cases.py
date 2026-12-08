from random import Random


def L(zh, en):
    """多語言文字：zh-Hant 與 en 都必須提供。"""
    return {"zh-Hant": zh, "en": en}


rng = Random(20261206)


def fmt(cap, rows):
    """rows[i] = (V, W, Y, Z)，代表 i + 1 號礦坑。"""
    return f"{len(rows)} {cap}\n" + "".join(f"{v} {w} {y} {z}\n" for v, w, y, z in rows)


def random_mine(n, vmax, wmin, wmax, reach1, reach2, zero_rate=0.05):
    rows = []
    for i in range(1, n + 1):
        def key(reach):
            j = i + rng.randint(1, reach)
            return 0 if j > n or rng.random() < zero_rate else j
        rows.append((rng.randint(0, vmax), rng.randint(wmin, wmax), key(reach1), key(reach2)))
    return rows


SAMPLES = [
    {
        "input": fmt(10, [(3, 2, 2, 3), (4, 5, 4, 0), (2, 1, 4, 5), (6, 4, 6, 0), (5, 6, 0, 0), (1, 1, 0, 0)]),
        "explain": L("從 1 號出發走 1 → 3 → 4 → 6，重量 2 + 1 + 4 + 1 = 8，價值 3 + 2 + 6 + 1 = 12。走 1 → 2 → 4 重量 11，超過 10。",
                     "Starting at 1, the route 1 → 3 → 4 → 6 weighs 2 + 1 + 4 + 1 = 8 and is worth 3 + 2 + 6 + 1 = 12. The route 1 → 2 → 4 would weigh 11, over 10."),
    },
    {
        "input": fmt(15, [(50, 1, 2, 0), (10, 5, 3, 4), (100, 10, 0, 0), (40, 2, 5, 0), (40, 2, 0, 0)]),
        "explain": L("從 2 號出發的最佳路線是 2 → 3（價值 110，重量 15）。但從 1 號出發時背包已經用掉 1，2 → 3 放不下，改走 1 → 2 → 4 → 5，價值 50 + 10 + 40 + 40 = 140，才是最好的。",
                     "From cave 2 alone, the best route is 2 → 3 (value 110, weight 15). Starting at 1, the backpack already holds 1, so 2 → 3 no longer fits. The route 1 → 2 → 4 → 5 is worth 50 + 10 + 40 + 40 = 140, the best overall."),
    },
]

HIDDEN = [
    {
        "label": L("只有一個礦坑", "There is only one cave"),
        "kind": "edge",
        "input": fmt(5, [(7, 5, 0, 0)]),
    },
    {
        "label": L("所有礦坑都沒有鑰匙", "No cave has any key"),
        "kind": "edge",
        "input": fmt(20, [(5, 3, 0, 0), (9, 30, 0, 0), (9, 20, 0, 0), (8, 1, 0, 0), (9, 4, 0, 0)]),
        "hint": L("價值 9 的礦坑有三個，其中 2 號太重放不進背包；平手時輸出編號最小的。",
                  "Three caves are worth 9, but cave 2 is too heavy. On a tie, print the smallest ID."),
    },
    {
        "label": L("最佳路線的重量剛好等於 M", "The best route weighs exactly M"),
        "kind": "edge",
        "input": fmt(12, [(1, 3, 2, 3), (5, 4, 4, 0), (2, 1, 4, 0), (9, 5, 0, 0)]),
    },
    {
        "label": L("最大價值同時出現在好幾個起點", "Several starting caves reach the same maximum"),
        "kind": "edge",
        "input": fmt(10, [(0, 1, 3, 0), (0, 1, 3, 0), (10, 9, 0, 0), (10, 10, 0, 0), (5, 5, 6, 0), (5, 5, 0, 0)]),
        "hint": L("1、2、3、4、5 號出發都能拿到 10，要輸出編號最小的 1。", "Caves 1 to 5 all lead to 10. Print the smallest ID, 1."),
    },
    {
        "label": L("價值最高的路線在前面加上起點後就放不下", "The most valuable route stops fitting once an earlier cave is added"),
        "kind": "boundary",
        "input": fmt(20, [(40, 4, 2, 0), (5, 4, 3, 4), (80, 13, 0, 0), (25, 4, 5, 0), (25, 4, 0, 0)]),
        "hint": L("只記錄每個礦坑「價值最高的那條路」不夠：前面已經用掉一些容量時，較輕但價值較低的路線反而更好。要把剩餘容量也當成狀態的一部分。",
                  "Remembering only the most valuable route from each cave is not enough. Once some capacity is already used, a lighter but cheaper route may be better. Make the remaining capacity part of the state."),
    },
    {
        "label": L("60 個礦坑的隨機資料", "Random data: 60 caves"),
        "kind": "normal",
        "input": fmt(30, random_mine(60, 50, 1, 8, 3, 6)),
    },
    {
        "label": L("200 個礦坑，背包容量 60", "200 caves, backpack limit 60"),
        "kind": "normal",
        "input": fmt(60, random_mine(200, 100, 1, 10, 4, 9)),
    },
    {
        "label": L("2500 個礦坑，路線很長", "2500 caves with very long routes"),
        "kind": "stress",
        "input": fmt(200, random_mine(2500, 100, 1, 3, 2, 3)),
        "hint": L("從每個起點列舉所有路線，數量會隨路線長度呈指數成長。改成「從編號大的往編號小的」算出每個 (礦坑, 剩餘容量) 的最佳值。",
                  "Enumerating every route from every start grows exponentially with route length. Instead, compute the best value for every (cave, remaining capacity) pair, going from the highest cave number down."),
    },
    {
        "label": L("2500 個礦坑，重量差異大", "2500 caves with widely varying weights"),
        "kind": "stress",
        "input": fmt(200, random_mine(2500, 1000, 1, 12, 4, 8)),
    },
]
