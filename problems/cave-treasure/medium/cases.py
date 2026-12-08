from random import Random


def L(zh, en):
    """多語言文字：zh-Hant 與 en 都必須提供。"""
    return {"zh-Hant": zh, "en": en}


rng = Random(20261205)


def fmt(cap, caves):
    """caves: (編號, 價值, 重量, Y, Z) 的串列，依給定順序輸出。"""
    return f"{len(caves)}\n{cap}\n" + "".join(" ".join(map(str, c)) + "\n" for c in caves)


def random_caves(n, cap, wmax, vmax=100):
    ids = rng.sample(range(1, 100), n)
    caves = []
    for cid in ids:
        def pick():
            return 0 if rng.random() < 0.15 else rng.choice(ids)
        caves.append((cid, rng.randint(0, vmax), rng.randint(0, wmax), pick(), pick()))
    if all(c[2] > cap for c in caves):
        c = caves[0]
        caves[0] = (c[0], c[1], cap, c[3], c[4])
    return caves


SAMPLES = [
    {
        "input": fmt(15, [(1, 4, 3, 2, 3), (2, 6, 6, 4, 0), (3, 5, 4, 4, 5), (4, 7, 7, 0, 0), (5, 3, 2, 1, 0)]),
        "explain": L("從 3 號出發走 3 → 5 → 1 → 2，重量 4 + 2 + 3 + 6 = 15，剛好裝滿背包，價值 5 + 3 + 4 + 6 = 18。從 1 號出發最好是 1 → 3 → 4，價值 16（1 → 2 → 4 重量 16，超過 15）。",
                     "Starting at 3, the route 3 → 5 → 1 → 2 weighs 4 + 2 + 3 + 6 = 15, exactly filling the backpack, and is worth 5 + 3 + 4 + 6 = 18. Starting at 1, the best route is 1 → 3 → 4, worth 16 (1 → 2 → 4 would weigh 16, over 15)."),
    },
    {
        "input": fmt(10, [(8, 5, 5, 0, 0), (3, 5, 5, 0, 0), (6, 2, 11, 3, 8)]),
        "explain": L("6 號山洞重 11，背包裝不下，不能當起點。3 號與 8 號都能拿到 5，價值相同時輸出編號較小的 3。",
                     "Cave 6 weighs 11, which does not fit, so it cannot be a starting cave. Caves 3 and 8 both give 5. On a tie, print the smaller ID, 3."),
    },
]

HIDDEN = [
    {
        "label": L("好幾個起點的總價值相同", "Several starting caves give the same total"),
        "kind": "edge",
        "input": fmt(20, [(40, 10, 5, 0, 0), (25, 5, 5, 40, 0), (12, 15, 10, 0, 0), (31, 1, 1, 0, 0)]),
        "hint": L("總價值相同時要輸出編號最小的山洞。輸入的順序不一定照編號排列。",
                  "On a tie, print the smallest cave ID. The input is not necessarily sorted by ID."),
    },
    {
        "label": L("總重量剛好等於背包容量", "The total weight is exactly the backpack limit"),
        "kind": "edge",
        "input": fmt(30, [(1, 10, 10, 2, 3), (2, 10, 10, 3, 0), (3, 10, 10, 0, 0), (4, 25, 31, 0, 0)]),
        "hint": L("「不超過」背包容量就可以，重量剛好相等也能放進去。", "The weight must not exceed the limit. A total exactly equal to the limit is fine."),
    },
    {
        "label": L("價值最高的山洞太重，連起點都進不去", "The most valuable cave is too heavy to even start in"),
        "kind": "edge",
        "input": fmt(12, [(1, 100, 13, 2, 0), (2, 4, 4, 3, 0), (3, 4, 4, 0, 0)]),
        "hint": L("起點的黃金也要放進背包，所以起點本身也必須放得下。", "The gold in the starting cave goes into the backpack too, so the starting cave itself must fit."),
    },
    {
        "label": L("能進去的山洞價值都是 0", "Every cave that fits is worth 0"),
        "kind": "edge",
        "input": fmt(5, [(9, 0, 0, 2, 0), (2, 0, 5, 0, 0), (1, 50, 6, 2, 9)]),
    },
    {
        "label": L("通道繞成一圈", "The tunnels form a cycle"),
        "kind": "boundary",
        "input": fmt(100, [(1, 3, 1, 2, 0), (2, 4, 1, 3, 0), (3, 5, 1, 1, 4), (4, 6, 1, 2, 0)]),
        "hint": L("已經去過的山洞不能再進去，否則會繞圈繞不停。", "A visited cave cannot be entered again, or you would loop forever."),
    },
    {
        "label": L("太重的山洞擋在高價值山洞前面", "A heavy cave stands before a valuable one"),
        "kind": "boundary",
        "input": fmt(20, [(1, 1, 1, 2, 3), (2, 2, 15, 4, 0), (3, 1, 5, 4, 0), (4, 30, 10, 0, 0)]),
    },
    {
        "label": L("重量為 0 的山洞", "Caves that weigh 0"),
        "kind": "boundary",
        "input": fmt(1, [(5, 3, 0, 6, 7), (6, 4, 0, 7, 0), (7, 8, 1, 0, 5)]),
    },
    {
        "label": L("12 個山洞的隨機資料", "Random data: 12 caves"),
        "kind": "normal",
        "input": fmt(60, random_caves(12, 60, 20)),
    },
    {
        "label": L("12 個山洞，背包很小", "12 caves with a small backpack"),
        "kind": "normal",
        "input": fmt(15, random_caves(12, 15, 12)),
    },
]
