"""All labelled rotations, all C4 totals, independent cycle-equation solver."""

from pathlib import Path
import sys

# Isolated mode omits the script directory. Load the sibling verifier from this checkout.
if sys.flags.isolated:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from certificates import atlas, comb, perms, product, cycle, cache
from operator import xor
from functools import reduce


def check(part):
    c = tuple(i for i, n in enumerate(part) for _ in range(n))
    V = range(len(c))
    E = [e for e in comb(V, 2) if c[e[0]] != c[e[1]]]
    # Fundamental cycles from paths in the growing forest.
    tree = [[] for _ in V]
    cycles = []
    for i, (u, v) in enumerate(E):
        paths = {u: ()}
        queue = [u]
        for h in queue:
            for k, j in tree[h]:
                if k not in paths:
                    paths[k] = paths[h] + (j,)
                    queue.append(k)
        if v in paths:
            cycles.append(paths[v] + (i,))
        else:
            tree[u].append((v, i))
            tree[v].append((u, i))
    from collections import defaultdict

    diag = 0
    adj = defaultdict(int)
    edgepair = defaultdict(int)
    for b, (z, w) in enumerate(product(cycles, repeat=2)):
        bit = 1 << b
        for i, j in product(z, w):
            e, f = map(set, (E[i], E[j]))
            both = e & f
            if i == j:
                diag ^= bit
            elif both:
                adj[next(iter(both)), next(iter(e - f)), next(iter(f - e))] ^= bit
            else:
                edgepair[tuple(sorted((i, j)))] ^= bit
    quads = defaultdict(list)
    for i, j in comb(range(len(E)), 2):
        q = tuple(sorted(E[i] + E[j]))
        if len(set(q)) == 4:
            quads[q].append(edgepair[i, j])
    keys = sorted(quads, key=lambda q: len(set(c[i] for i in q)))
    bins = [q for q in keys if len(set(c[i] for i in q)) == 2]

    def options(v):
        nbr = tuple(w for w in V if c[w] != c[v])
        return sorted(set(cycle(t) for t in perms(nbr)))

    rotations = [options(v) for v in V]
    rows = [
        [reduce(xor, (adj[v, i, j] for i, j in comb(t, 2)), 0) for t in opts]
        for v, opts in enumerate(rotations)
    ]

    @cache
    def solve(active):
        base = {}
        off = 0
        for i, q in enumerate(keys):
            if (active >> i) & 1:
                a, b = quads[q]
                off ^= a
                z = a ^ b
                while z and z.bit_length() in base:
                    z ^= base[z.bit_length()]
                if z:
                    base[z.bit_length()] = z
        return off, base

    good = set()
    for idx in product(*(range(len(o)) for o in rotations)):
        r = tuple(o[j] for o, j in zip(rotations, idx))
        b = reduce(xor, (o[j] for o, j in zip(rows, idx)), diag)
        active = 0
        for i, q in enumerate(keys[len(bins) :], len(bins)):
            a, bv = next((v, w) for v, w in comb(q, 2) if c[v] == c[w])
            x, y = [v for v in q if v not in (a, bv)]

            def sign(v, t):
                rot = r[v]
                return (rot.index(bv) - rot.index(a)) % len(rot) < (
                    rot.index(t) - rot.index(a)
                ) % len(rot)

            active |= (sign(x, y) == sign(y, x)) << i
        for bits in range(1 << len(bins)):
            off, base = solve(active | bits)
            z = b ^ off
            while z and z.bit_length() in base:
                z ^= base[z.bit_length()]
            if not z:
                good.add((r, bits))

    def orbit(r, bits):
        ms = {frozenset(q) for i, q in enumerate(bins) if bits >> i & 1}
        for p in perms(V):
            if any((c[p[i]] == c[p[j]]) != (c[i] == c[j]) for i, j in comb(V, 2)):
                continue
            n = sum((frozenset(p[v] for v in q) in ms) << i for i, q in enumerate(bins))
            for d in (1, -1):
                yield tuple(cycle(tuple(p.index(w) for w in r[v][::d])) for v in p), n

    labelled = len(good)
    archive = atlas()[part]
    for colors, rotations, marks in archive:
        assert colors == c and all(q in bins for q in marks)
        bits = sum((q in marks) << i for i, q in enumerate(bins))
        members = set(orbit(rotations, bits))
        assert members <= good
        good -= members
    assert not good
    print(part, "labelled", labelled, "orbits", len(archive), flush=True)


if __name__ == "__main__":
    for part in [
        (6, 0, 0),
        (5, 1, 0),
        (4, 2, 0),
        (4, 1, 1),
        (3, 3, 0),
        (3, 2, 1),
        (2, 2, 2),
    ]:
        check(part)
