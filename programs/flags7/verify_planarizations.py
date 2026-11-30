import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from itertools import combinations as comb, permutations as perms, product
from common import six


def witness(c, r, h):
    m = len(c)
    edges = [e for e in comb(range(m), 2) if c[e[0]] != c[e[1]]]
    blocks = []
    for q in comb(range(m), 4):
        counts = sorted([sum(c[i] == s for i in q) for s in range(3)])
        if counts == [0, 2, 2]:
            hit = any(set(key) == set(q) and v for key, v in h.items())
        elif counts == [1, 1, 2]:
            a, b = next((i, j) for i, j in comb(q, 2) if c[i] == c[j])
            x, y = sorted(set(q) - {a, b})

            def sign(i, k):
                p = r[i]
                return (p.index(b) - p.index(a)) % len(p) < (
                    p.index(k) - p.index(a)
                ) % len(p)

            hit = sign(x, y) == sign(y, x)
        else:
            continue
        if hit:
            blocks.append(
                [
                    (i, j)
                    for i, j in comb(range(len(edges)), 2)
                    if set(edges[i] + edges[j]) == set(q)
                ]
            )
    assert all(len(block) == 2 for block in blocks)
    for xs in product(*blocks):
        for orders in product(
            *(
                perms([m + i for i, pair in enumerate(xs) if e in pair])
                for e in range(len(edges))
            )
        ):
            rot = [{} for _ in range(m)]
            arms = [[] for _ in xs]
            for (a, b), order in zip(edges, orders):
                path = (a,) + order + (b,)
                rot[a][b] = path[1]
                rot[b][a] = path[-2]
                for i, v in enumerate(order, 1):
                    arms[v - m].append((path[i - 1], path[i + 1]))
            base = [tuple(rot[i][v] for v in r[i]) for i in range(m)]
            for flips in product((1, -1), repeat=len(xs)):
                extra = []
                for ((a, b), (u, v)), f in zip(arms, flips):
                    extra.append((a, u, b, v)[::f])
                ro = base + extra
                darts = {(i, j) for i, t in enumerate(ro) for j in t}
                E = len(darts) // 2
                faces = 0
                while darts:
                    i, j = next(iter(darts))
                    faces += 1
                    while (i, j) in darts:
                        darts.remove((i, j))
                        i, j = j, ro[j][(ro[j].index(i) + 1) % len(ro[j])]
                if len(ro) - E + faces == 2:
                    return True
    return False


for i, b, c, r, h in six():
    if b or i in (1, 7):
        ans = witness(c, r, h)
        print(i, b, ans, flush=True)
        assert ans == bool(1 - b)
