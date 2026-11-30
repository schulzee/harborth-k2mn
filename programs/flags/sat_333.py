"""Check the boosted weight-14 instance for independent odd pairs in K(3,3,3)."""

import tempfile
import subprocess
from fractions import Fraction as Fr
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool


def z(k):
    return (k // 2) * ((k - 1) // 2)


def Z(p, q):
    return z(p) * z(q)


def graph(sizes):
    cls = []
    for i, s in enumerate(sizes):
        cls += [i] * s
    V = len(cls)
    edges = [(i, j) for i in range(V) for j in range(i + 1, V) if cls[i] != cls[j]]
    return cls, V, edges


def three_line_points(sizes):
    dirs = [(1, 0), (0, 1), (-1, -1)]
    pts = []
    for i, ni in enumerate(sizes):
        a, b = (ni + 1) // 2, ni // 2
        dx, dy = dirs[i]
        for k in range(1, a + 1):
            r = Fr(k, a + 1)
            pts.append((r * dx, r * dy))
        for k in range(b):
            r = Fr(3 + k)
            pts.append((-r * dx, -r * dy))
    return pts


def orient(p, q, r):
    v = (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    assert v != 0
    return v > 0


def base_vector(sizes, edges):
    pts = three_line_points(sizes)
    pairs = []
    r0 = []
    for a in range(len(edges)):
        for b in range(a + 1, len(edges)):
            e, f = edges[a], edges[b]
            if set(e) & set(f):
                continue
            x = (
                orient(pts[e[0]], pts[e[1]], pts[f[0]])
                != orient(pts[e[0]], pts[e[1]], pts[f[1]])
            ) and (
                orient(pts[f[0]], pts[f[1]], pts[e[0]])
                != orient(pts[f[0]], pts[f[1]], pts[e[1]])
            )
            pairs.append((a, b))
            r0.append(int(x))
    return pairs, r0


def gauge(V, edges, pairs):
    pidx = {p: i for i, p in enumerate(pairs)}
    at = {v: [i for i, e in enumerate(edges) if v in e] for v in range(V)}
    cols = {}
    for a, e in enumerate(edges):
        for v in range(V):
            if v in e:
                continue
            mask = 0
            for b in at[v]:
                f = edges[b]
                if set(e) & set(f):
                    continue
                mask |= 1 << pidx[(min(a, b), max(a, b))]
            cols[(a, v)] = mask
    basis = {}
    free = []
    for key, mask in cols.items():
        m = mask
        while m:
            hb = m.bit_length() - 1
            if hb in basis:
                m ^= basis[hb]
            else:
                basis[hb] = m
                free.append(key)
                break
    return free, cols, basis


def add_xor(clauses, lits, rhs, vpool):
    if not lits:
        if rhs:
            clauses.append([])
        return
    if len(lits) == 1:
        clauses.append([lits[0] if rhs else -lits[0]])
        return
    cur = lits[0]
    for nxt in lits[1:-1]:
        aux = vpool.id()
        clauses.append([-aux, -cur, -nxt])
        clauses.append([-aux, cur, nxt])
        clauses.append([aux, -cur, nxt])
        clauses.append([aux, cur, -nxt])
        cur = aux
    last = lits[-1]
    if rhs == 1:
        clauses.append([cur, last])
        clauses.append([-cur, -last])
    else:
        clauses.append([cur, -last])
        clauses.append([-cur, last])


def seq_atmost_exact(lits, B, vpool, clauses):
    """Exact Sinz sequential counter for sum(lits) <= B, ALSO enforcing exact semantics
    s[i][j] <=> (sum_{t<=i} lits[t] >= j) so the final row s[n-1][1..B] are exact unary bits!
    """
    n = len(lits)
    assert B >= 1 and n >= B
    # s[i][j] for 0 <= i < n, 1 <= j <= B
    s = [[None] + [vpool.id() for _ in range(B)] for _ in range(n)]
    # i = 0: s[0][1] <=> lits[0], s[0][j] = False for j >= 2
    clauses.append([-lits[0], s[0][1]])
    clauses.append([lits[0], -s[0][1]])
    for j in range(2, B + 1):
        clauses.append([-s[0][j]])
    for i in range(1, n):
        x = lits[i]
        # Overflow prohibition: not(x and s[i-1][B])
        clauses.append([-x, -s[i - 1][B]])
        # j = 1: s[i][1] <=> s[i-1][1] OR x
        clauses.append([-s[i - 1][1], s[i][1]])
        clauses.append([-x, s[i][1]])
        clauses.append([-s[i][1], s[i - 1][1], x])
        # j >= 2: s[i][j] <=> s[i-1][j] OR (x AND s[i-1][j-1])
        for j in range(2, B + 1):
            clauses.append([-s[i - 1][j], s[i][j]])
            clauses.append([-x, -s[i - 1][j - 1], s[i][j]])
            clauses.append([-s[i][j], s[i - 1][j], x])
            clauses.append([-s[i][j], s[i - 1][j], s[i - 1][j - 1]])
    return s[n - 1]  # index 1..B: exact unary bits for (sum >= j)


def check():
    sizes = (3, 3, 3)
    k_bound = 14
    sub_bounds = [7, 7, 7]
    cls, V, edges = graph(sizes)
    pairs, r0 = base_vector(sizes, edges)
    free, cols, basis = gauge(V, edges, pairs)

    vpool = IDPool()
    xvars = [vpool.id(f"x_{i}") for i in range(len(free))]
    yvars = [vpool.id(f"y_{p}") for p in range(len(pairs))]
    clauses = []

    # 1. Parity equations
    for p in range(len(pairs)):
        lits = [yvars[p]]
        for i, key in enumerate(free):
            if (cols[key] >> p) & 1:
                lits.append(xvars[i])
        add_xor(clauses, lits, r0[p], vpool)

    # 2. Total weight <= k_bound
    clauses.extend(
        CardEnc.atmost(
            lits=yvars, bound=k_bound, vpool=vpool, encoding=EncType.seqcounter
        ).clauses
    )

    # 3. Vertex-deleted subgraphs + exact unary degree bits for symmetry breaking
    unary_deg = {}
    for v in range(V):
        sb = sub_bounds[cls[v]]
        B = k_bound - sb
        touch = [
            yvars[p] for p, (a, b) in enumerate(pairs) if v in edges[a] or v in edges[b]
        ]
        unary_deg[v] = (B, seq_atmost_exact(touch, B, vpool, clauses))

    # 4. Symmetry breaking: deg(v0) <= deg(v1) <= ... within each part, and between equal-sized parts!
    parts = [[v for v in range(V) if cls[v] == c] for c in range(3)]

    def enforce_deg_le(u, v):
        Bu, su = unary_deg[u]
        Bv, sv = unary_deg[v]
        for j in range(1, min(Bu, Bv) + 1):
            clauses.append([-su[j], sv[j]])
        for j in range(Bv + 1, Bu + 1):
            clauses.append([-su[j]])

    for c in range(3):
        for i in range(len(parts[c]) - 1):
            enforce_deg_le(parts[c][i], parts[c][i + 1])
    for c in range(2):
        if sizes[c] == sizes[c + 1]:
            enforce_deg_le(parts[c][0], parts[c + 1][0])

    # 5. Merged bipartite Zarankiewicz: K_{s_c, rest} >= Z(s_c, rest)
    for c in range(3):
        zb = Z(sizes[c], sum(sizes) - sizes[c])
        outside = []
        for p, (a, b) in enumerate(pairs):
            ea = {cls[edges[a][0]], cls[edges[a][1]]}
            eb = {cls[edges[b][0]], cls[edges[b][1]]}
            if not (c in ea and c in eb):
                outside.append(yvars[p])
        clauses.extend(
            CardEnc.atmost(
                lits=outside,
                bound=k_bound - zb,
                vpool=vpool,
                encoding=EncType.seqcounter,
            ).clauses
        )

    # 6. Pairwise bipartite Zarankiewicz: K_{s1, s2} >= Z(s1, s2)
    for c1 in range(3):
        for c2 in range(c1 + 1, 3):
            zb = Z(sizes[c1], sizes[c2])
            if zb > 0:
                inside = []
                for p, (a, b) in enumerate(pairs):
                    cset = {
                        cls[edges[a][0]],
                        cls[edges[a][1]],
                        cls[edges[b][0]],
                        cls[edges[b][1]],
                    }
                    if cset == {c1, c2}:
                        inside.append(yvars[p])
                clauses.extend(
                    CardEnc.atleast(
                        lits=inside, bound=zb, vpool=vpool, encoding=EncType.seqcounter
                    ).clauses
                )

    with tempfile.NamedTemporaryFile(mode="w", suffix=".cnf") as cnf:
        print("p cnf", vpool.top, len(clauses), file=cnf)
        for clause in clauses:
            print(*clause, 0, file=cnf)
        cnf.flush()
        print("variables", vpool.top, "clauses", len(clauses), flush=True)
        for solver in ("kissat", "cadical"):
            run = subprocess.run(
                [solver, "-q", cnf.name], capture_output=True, text=True, timeout=180
            )
            print(solver, run.stdout.strip(), flush=True)
            assert run.returncode == 20


if __name__ == "__main__":
    check()
