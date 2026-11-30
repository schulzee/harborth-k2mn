"""Independent exact product evaluation. Run from this directory with python -I."""

from fractions import Fraction as F
from itertools import permutations as perms, combinations as comb, product
from functools import cache
from collections import Counter
import math
import json
from pathlib import Path

DIRECTORY = Path(__file__).resolve().parent


def atlas():
    groups = json.loads((DIRECTORY / "atlas.json").read_text())
    return {
        tuple(part): [
            (tuple(c), tuple(map(tuple, r)), {tuple(q): 1 for q in marks})
            for c, r, marks in rows
        ]
        for part, rows in groups
    }


def cycle(q):
    i = q.index(min(q)) if q else 0
    return q[i:] + q[:i]


def cross(c, r, h):
    count = 0
    for q in comb(range(len(c)), 4):
        groups = [[v for v in q if c[v] == i] for i in range(3)]
        if sorted(map(len, groups)) != [1, 1, 2]:
            continue
        a, b = next(g for g in groups if len(g) == 2)
        x, y = [g[0] for g in groups if len(g) == 1]

        def pos(v, w):
            t = r[v]
            return (t.index(b) - t.index(a)) % len(t) < (t.index(w) - t.index(a)) % len(
                t
            )

        count += pos(x, y) == pos(y, x)
    return sum(h.values()), count


@cache
def roots(c, T):
    return [p for p in perms(range(len(c)), len(T)) if tuple(c[x] for x in p) == T]


@cache
def divs(m, p, d):
    free = set(range(m)) - set(p)
    return [(w, tuple(sorted(free - set(w)))) for w in comb(sorted(free), d)]


def products(obj, m, types, index):
    c, r, h = obj
    marks = {frozenset(k) for k, v in h.items() if v}
    counts = [Counter() for _ in types]
    for cp in perms(range(3)):
        colors = tuple(cp[x] for x in c)
        for mirror in [False, True]:

            @cache
            def geometry(p):
                ro = tuple(
                    cycle(
                        tuple(
                            p.index(w)
                            for w in (reversed(r[v]) if mirror else r[v])
                            if w in p
                        )
                    )
                    for v in p
                )
                bits = tuple(
                    tuple(i for i, v in enumerate(p) if v in q)
                    for q in marks
                    if q <= set(p)
                )
                return ro, tuple(sorted(bits))

            @cache
            def key(p, w):
                return min(
                    (tuple(colors[v] for v in p + t), *geometry(p + t))
                    for t in perms(w)
                )

            for i, (T, expected) in enumerate(types):
                d = (m - len(T)) // 2
                for p in roots(colors, T):
                    if geometry(p) != expected:
                        continue
                    for u, v in divs(m, p, d):
                        a = key(p, u)
                        b = key(p, v)
                        ids = index[i]
                        counts[i][
                            ids.setdefault(a, len(ids)), ids.setdefault(b, len(ids))
                        ] += 1
    return counts


def typelist(m):
    out = []
    for s in range(m % 2, m, 2):
        types = set()
        for c in product(range(3), repeat=s):
            if tuple(sorted(c)) != c or not c.count(0) >= c.count(1) >= c.count(2):
                continue
            nbr = [tuple(j for j in range(s) if c[i] != c[j]) for i in range(s)]
            for r in product(*[sorted({cycle(p) for p in perms(t)}) for t in nbr]):
                for marked in (
                    [(), (tuple(range(4)),)]
                    if s == 4 and c.count(0) == c.count(1) == 2
                    else [()]
                ):
                    variants = []
                    for p in perms(range(s)):
                        if any(
                            (c[p[i]] == c[p[j]]) != (c[i] == c[j])
                            for i, j in comb(range(s), 2)
                        ):
                            continue
                        for sign in [1, -1]:
                            variants.append(
                                tuple(
                                    cycle(tuple(p.index(w) for w in r[v][::sign]))
                                    for v in p
                                )
                            )
                    types.add((c, (min(variants), marked)))
        out.extend(sorted(types))
    return out


def probability(p):
    m = sum(p)
    return F(
        math.factorial(m) * len(set(perms(p))), 3**m * math.prod(map(math.factorial, p))
    )


def gram(f):
    u, d, n = f
    assert type(n) == int and n > 0 and all(type(z) == int and z >= 0 for z in d)
    assert all(len(v) == len(d) and all(type(z) == int for z in v) for v in u)
    return [[sum(a * b * z for a, b, z in zip(v, w, d)) for w in u] for v in u], n


def run():
    data = atlas()
    assert set(data) == {
        (a, b, 6 - a - b) for a in range(7) for b in range(a + 1) if 0 <= 6 - a - b <= b
    }
    assert sum(map(probability, data)) == 1
    types = typelist(6)
    ids = [{} for _ in types]
    certs = []
    for mode, target in (("pure", F(181897, 200000)), ("zar", F(37193, 40000))):
        t = json.loads((DIRECTORY / (mode + ".json")).read_text())
        matrices = [gram(factor) for factor in t["factors"]]
        assert len(matrices) == len(types) == 9
        multiplier = F(t["mu2"])
        assert multiplier >= 0 and (mode != "pure" or multiplier == 0)
        certs.append((matrices, multiplier, {}, target, F(t["bound_exact"])))
    for part, rows in data.items():
        for obj in rows:
            x, y = cross(*obj)
            counts = products(obj, 6, types, ids)
            for matrices, b, low, _, _ in certs:
                slack = (6 * (x + y) - b * (2 * x + y)) / 15
                for (T, _), ct, (Q, n) in zip(types, counts, matrices):
                    s = len(T)
                    denom = 12 * math.perm(6, s) * math.comb(6 - s, (6 - s) // 2)
                    slack -= F(sum(Q[i][j] * z for (i, j), z in ct.items()), denom * n)
                low[part] = min(low.get(part, slack), slack)
        print(part, len(rows), flush=True)
    for matrices, b, low, target, expected in certs:
        assert all(len(Q) == len(index) for (Q, _), index in zip(matrices, ids))
        value = sum(probability(p) * v for p, v in low.items()) + 2 * b / 9
        assert value == expected and value >= target
        print("multiplier", b, "certified bound", value, ">=", target)


if __name__ == "__main__":
    run()
