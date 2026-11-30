import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from collections import Counter, defaultdict
from itertools import combinations as comb, permutations as perms
from common import six, seven
from functools import cache


@cache
def coords(c):
    n = len(c)
    T = []
    for v in range(n):
        for q in comb((i for i in range(n) if c[i] != c[v]), 3):
            T.append((v, *q))
    for q in comb(range(n), 4):
        if sorted(Counter(c[i] for i in q).values()) == [2, 2]:
            T.append((-1, *q))
    assert len(T) <= 64
    return T


def parity(p):
    return sum(a > b for a, b in comb(p, 2)) % 2


def bitrot(r, a, b, d):
    return (r.index(b) - r.index(a)) % len(r) < (r.index(d) - r.index(a)) % len(r)


def encode(c, r, h):
    return sum(
        1 << i
        for i, (v, *q) in enumerate(coords(c))
        if (bitrot(r[v], *q) if v >= 0 else h.get(tuple(q), 0))
    )


def transform(old, new, p, mir):
    # old vertex j maps to p[j]
    off = 0
    perm = []
    for v, *q in coords(old):
        w = tuple(p[i] for i in q)
        j = coords(new).index((p[v] if v >= 0 else -1, *sorted(w)))
        if v >= 0 and (parity(w) ^ mir):
            off |= 1 << j
        perm.append(j)
    return off, perm


def apply(tr, x):
    off, pp = tr
    while x:
        b = x & -x
        off ^= 1 << pp[b.bit_length() - 1]
        x -= b
    return off


def maps(old, new, verts):
    for p in perms(verts):
        if all(
            (old[i] == old[j]) == (new[p[i]] == new[p[j]])
            for i, j in comb(range(len(old)), 2)
        ):
            yield p


sixes = defaultdict(list)
for _, b, c, r, h in six():
    if not b:
        sixes[c].append(encode(c, r, h))


def ht(c):
    # Equation coordinates are ordered basis pairs i<=j. R+R^T vanishes on cycles.
    e = [p for p in comb(range(7), 2) if c[p[0]] != c[p[1]]]
    par = list(range(7))
    adj = [[] for _ in c]
    z = []

    def root(i):
        while par[i] != i:
            i = par[i]
        return i

    for i, (a, b) in enumerate(e):
        if root(a) != root(b):
            par[root(a)] = root(b)
            adj[a].append((b, i))
            adj[b].append((a, i))
        else:

            def path(v, prev):
                if v == b:
                    return []
                for u, j in adj[v]:
                    if u != prev:
                        p = path(u, v)
                        if p is not None:
                            return [j] + p

            z.append(set([i] + path(a, -1)))
    pairs = [(u, v) for i, u in enumerate(z) for v in z[i:]]

    def edge(i, j):
        return e.index(tuple(sorted((i, j))))

    def coeff(i, j):
        return sum(1 << k for k, (u, v) in enumerate(pairs) if i in u and j in v)

    def und(i, j):
        return coeff(i, j) ^ coeff(j, i)

    def sig(v, q):
        return coords(c).index((v, *sorted(q))), parity(q)

    base = 0
    delta = [0] * len(coords(c))
    blocks = []
    for i, p in enumerate(e):
        base ^= coeff(i, i)
        for j, q in enumerate(e):
            if i == j or not set(p) & set(q):
                continue
            (v,) = set(p) & set(q)
            (a,) = set(p) - {v}
            (b,) = set(q) - {v}
            m = min(x for x in range(7) if c[x] != c[v])
            if a == m:
                base ^= coeff(i, j)
            elif b != m:
                k, inv = sig(v, (m, a, b))
                delta[k] ^= coeff(i, j)
                if inv:
                    base ^= coeff(i, j)
    for q in comb(range(7), 4):
        g = [[v for v in q if c[v] == s] for s in range(3)]
        g.sort(key=len)
        if list(map(len, g)) not in ([0, 2, 2], [1, 1, 2]):
            continue
        a, b = g[-1]
        x, y = sorted(set(q) - {a, b})
        if len(g[0]) == 0:
            mask = 1 << coords(c).index((-1, *q))
            bias = 0
        else:
            k, u = sig(x, (a, b, y))
            j, v = sig(y, (a, b, x))
            mask = 1 << k | 1 << j
            bias = 1 ^ u ^ v
        A = und(edge(a, x), edge(b, y))
        B = und(edge(a, y), edge(b, x))
        blocks.append((mask, bias, A, A ^ B))
    return base, delta, blocks


P = [
    (7, 0, 0),
    (6, 1, 0),
    (5, 2, 0),
    (5, 1, 1),
    (4, 3, 0),
    (4, 2, 1),
    (3, 3, 1),
    (3, 2, 2),
]


def prep():
    with open("join.in", "w") as f:

        def emit(*s):
            print(*s, file=f)

        for part in P:
            c = tuple(s for s, n in enumerate(part) for _ in range(n))
            emit(len(coords(c)))
            base, delta, blocks = ht(c)
            emit(base, *delta, len(blocks))
            for t in blocks:
                emit(*t)
            G = {
                (off, tuple(p))
                for mir in (0, 1)
                for pi in maps(c, c, range(7))
                for off, p in [transform(c, c, pi, mir)]
            }
            emit(len(G))
            for off, p in G:
                emit(off, *p)
            for d in range(7):
                V = tuple(i for i in range(7) if i != d)
                old = tuple(
                    s
                    for s, n in enumerate(
                        sorted(Counter(c[i] for i in V).values(), reverse=True)
                    )
                    for _ in range(n)
                )
                vals = set()
                reps = set()
                used = set()
                for pi in maps(old, c, V):
                    for m in (0, 1):
                        tr = transform(old, c, pi, m)
                        images = [apply(tr, x) for x in sixes[old]]
                        key = tuple(c[pi[old.index(a)]] for a in sorted(set(old)))
                        if key not in used:
                            reps.update(images)
                            used.add(key)
                        vals.update(images)
                mask = sum(1 << i for i, q in enumerate(coords(c)) if d not in q)
                emit(mask, len(reps if d == 0 else vals), *(reps if d == 0 else vals))
    from contextlib import ExitStack

    with ExitStack() as stack:
        outs = [stack.enter_context(open(f"rows{i}", "w")) for i in range(8)]
        for c, r, h in seven():
            p = tuple(sorted((c.count(i) for i in range(3)), reverse=True))
            idx = P.index(p)
            vs = sorted(range(7), key=lambda v: (-c.count(c[v]), c[v], v))
            cc = tuple(s for s, n in enumerate(p) for _ in range(n))
            rr = [tuple(vs.index(u) for u in r[v]) for v in vs]
            hh = {tuple(sorted(vs.index(u) for u in q)): 1 for q in h}
            print(encode(cc, rr, hh), file=outs[idx])


if __name__ == "__main__":
    prep()
