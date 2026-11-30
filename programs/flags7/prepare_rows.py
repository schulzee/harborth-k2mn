import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from collections import Counter
from itertools import combinations as comb
from functools import cache
from math import comb as choose
import json, struct
from common import six, seven
from enumerate7 import P, maps, coords, transform, encode, apply, parity


@cache
def projection(c, d):
    V = tuple(i for i in range(7) if i != d)
    old = tuple(
        a
        for a, n in enumerate(sorted(Counter(c[i] for i in V).values(), reverse=True))
        for _ in range(n)
    )
    basis = [(i, encode(b, r, h)) for i, _, b, r, h in six() if b == old]
    table = {}
    for pi in maps(old, c, V):
        for mir in (0, 1):
            tr = transform(old, c, pi, mir)
            for i, x in basis:
                table[apply(tr, x)] = i
    return sum(1 << i for i, q in enumerate(coords(c)) if d not in q), table


@cache
def mixed(c):
    rows = []
    for q in comb(range(7), 4):
        g = sorted(([v for v in q if c[v] == a] for a in range(3)), key=len)
        if list(map(len, g)) == [1, 1, 2]:
            a, b = g[2]
            (s,) = g[0]
            (t,) = g[1]
            j = (a, b, t)
            k = (a, b, s)
            rows.append(
                (
                    (1 << coords(c).index((s, *sorted(j))))
                    | (1 << coords(c).index((t, *sorted(k)))),
                    parity(j) ^ parity(k),
                )
            )
    return rows


with open("rows.jsonl", "w") as meta, open("flags_m7.bin", "wb") as binary:
    for i, (c, r, h) in enumerate(seven()):
        v = encode(c, r, h)
        part = tuple(sorted((c.count(a) for a in range(3)), reverse=True))
        x = len(h)
        y = sum((v & m).bit_count() % 2 == a for m, a in mixed(c))
        dels = []
        for d in range(7):
            mask, table = projection(c, d)
            dels.append(table[v & mask])
        L = sum(choose(a, 2) * choose(7 - a, 2) for a in part)
        print(
            json.dumps([P.index(part), x, y, dels, 6 * (4 * (2 * x + y) - L)]),
            file=meta,
        )
        marks = sum(1 << j for j, q in enumerate(comb(range(7), 4)) if q in h)
        binary.write(
            struct.pack(
                "<i7B7B49B5xQ",
                7,
                *c,
                *map(len, r),
                *(w for rotation in r for w in rotation + (0,) * (7 - len(rotation))),
                marks,
            )
        )
assert i + 1 == 164909
print(i + 1, "rows with objective, deletions and cut")
