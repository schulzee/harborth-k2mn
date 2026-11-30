from itertools import combinations as comb
from fractions import Fraction as F
from collections import Counter


def det(p, q):
    return p[0] * q[1] - p[1] * q[0]


def sub(p, q):
    return tuple(a - b for a, b in zip(p, q))


def intersections(P, c, general=True):
    E = [(i, j) for i, j in comb(range(len(c)), 2) if c[i] != c[j]]
    if general:
        assert all(
            det(sub(P[j], P[i]), sub(P[k], P[i])) for i, j, k in comb(range(len(c)), 3)
        )
    out = {}
    for e, f in comb(E, 2):
        i, j = e
        k, l = f
        if len({i, j, k, l}) != 4:
            continue
        u = sub(P[j], P[i])
        v = sub(P[l], P[k])
        w = sub(P[k], P[i])
        den = det(u, v)
        if den:
            a, b = F(det(w, v), den), F(det(w, u), den)
            if 0 < a < 1 and 0 < b < 1:
                point = tuple(x + a * y for x, y in zip(P[i], u))
                assert point not in out.values()
                out[e, f] = point
    return out


examples = [
    [
        (2, -2),
        (-4, -1),
        (24, -31),
        (1, 3),
        (3, -3),
        (15, 36),
        (-3, -1),
        (1, 4),
        (-39, -5),
    ],
    [
        (3, 13),
        (7, -26),
        (-74, 4),
        (2, 1),
        (-9, 12),
        (19, -60),
        (0, -7),
        (-17, 0),
        (15, 20),
        (38, 41),
    ],
    [
        (-10, 3),
        (12, 24),
        (-35, -4),
        (-26, -3),
        (-1, 7),
        (21, -20),
        (27, -43),
        (-3, -3),
        (2, -11),
        (21, 41),
        (13, 30),
    ],
]
if __name__ == "__main__":
    for P in examples:
        b = 4 if len(P) == 11 else 3
        c = [0] * 3 + [1] * b + [2] * (len(P) - 3 - b)
        out = intersections(P, c)
        print(
            len(out),
            [sum(i not in e + f for e, f in out) for i in range(len(c))],
            Counter(tuple(sorted(c[i] for i in e + f)) for e, f in out),
        )

    rays = [
        (s * x, s * y) for x, y in [(1, 0), (0, 1), (-1, -1)] for s in (100, 101, -300)
    ]
    out = intersections(rays, [i // 3 for i in range(9)], False)
    print(
        "Three-line construction",
        len(out),
        [sum(i not in e + f for e, f in out) for i in range(9)],
    )
