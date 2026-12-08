from random import Random


def L(zh, en):
    """多語言文字：zh-Hant 與 en 都必須提供。"""
    return {"zh-Hant": zh, "en": en}


rng = Random(20261204)


def fmt(rows):
    """rows[i] = (分數, 步道 1, 步道 2)，代表第 i + 1 站。"""
    return f"{len(rows)}\n" + "".join(f"{v} {y} {z}\n" for v, y, z in rows)


def random_trails(n, vmax=100, zero_rate=0.2):
    rows = []
    for i in range(1, n + 1):
        def pick():
            return 0 if rng.random() < zero_rate else rng.randint(1, n)
        rows.append((rng.randint(0, vmax), pick(), pick()))
    return rows


SAMPLES = [
    {
        "input": fmt([(3, 2, 3), (5, 4, 0), (4, 4, 5), (6, 0, 0), (9, 0, 0)]),
        "explain": L("1 → 3 → 5 得到 3 + 4 + 9 = 16 分，是所有路線中最高的。1 → 2 → 4 只有 14 分。",
                     "1 → 3 → 5 scores 3 + 4 + 9 = 16, the best of all routes. 1 → 2 → 4 scores only 14."),
    },
    {
        "input": fmt([(1, 2, 0), (2, 3, 0), (3, 1, 4), (10, 2, 0)]),
        "explain": L("1 → 2 → 3 之後，3 號站的步道通往已經去過的 1 號站，那條不能走；改走 4 號站，共 1 + 2 + 3 + 10 = 16 分。4 號站通往的 2 號站也去過了，健行結束。",
                     "After 1 → 2 → 3, one trail from station 3 leads back to station 1, which was already visited, so take the other trail to station 4: 1 + 2 + 3 + 10 = 16. Station 4 leads to station 2, also visited, so the hike ends."),
    },
]

HIDDEN = [
    {
        "label": L("1 號站沒有任何步道", "Station 1 has no trails"),
        "kind": "edge",
        "input": fmt([(7, 0, 0), (50, 1, 3), (40, 0, 0)]),
        "hint": L("沒有路可以走時，答案就是 1 號站自己的分數。", "With nowhere to go, the answer is just station 1's own score."),
    },
    {
        "label": L("所有站的分數都是 0", "Every station scores 0"),
        "kind": "edge",
        "input": fmt([(0, 2, 3), (0, 3, 1), (0, 1, 2)]),
    },
    {
        "label": L("兩條步道通往同一站，還有一條通往自己", "Both trails lead to the same station, and one leads back to itself"),
        "kind": "edge",
        "input": fmt([(2, 2, 2), (3, 2, 3), (4, 0, 0)]),
        "hint": L("通往自己的步道等於回到去過的站，不能走。", "A trail back to the same station leads to a visited station, so it cannot be used."),
    },
    {
        "label": L("分數高的下一站不一定比較好", "The higher-scoring next station is not always better"),
        "kind": "boundary",
        "input": fmt([(1, 2, 3), (9, 0, 0), (1, 4, 0), (1, 5, 0), (20, 0, 0)]),
        "hint": L("只看下一站的分數做決定是貪心法，會錯過後面分數更高的路。每一條路都要試。",
                  "Choosing by the next station's score alone is greedy and misses better routes further on. Try every route."),
    },
    {
        "label": L("另一條路線要經過先前試過的站", "Another route needs a station that an earlier attempt passed through"),
        "kind": "boundary",
        "input": fmt([(0, 2, 3), (1, 4, 0), (1, 2, 0), (10, 0, 0)]),
        "hint": L("走完一條路線回頭時，要把那些站從「已造訪」裡移除，不然換另一條路線時會以為它們去過了。",
                  "When you come back from a route, remove its stations from the visited set. Otherwise another route will think they were already visited."),
    },
    {
        "label": L("每一站都能走回 1 號站", "Every station has a trail back to station 1"),
        "kind": "boundary",
        "input": fmt([(5, 2, 3), (6, 1, 4), (7, 1, 4), (8, 1, 5), (9, 1, 6), (10, 1, 0)]),
    },
    {
        "label": L("10 站的隨機步道 (1)", "Random trails with 10 stations (1)"),
        "kind": "normal",
        "input": fmt(random_trails(10)),
    },
    {
        "label": L("10 站的隨機步道 (2)", "Random trails with 10 stations (2)"),
        "kind": "normal",
        "input": fmt([(rng.randint(0, 100), 2, 3)] + random_trails(10, zero_rate=0.05)[1:]),
    },
]
