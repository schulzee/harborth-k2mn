#!/usr/bin/env python3
"""Numerical test of Lemmas 2.1, 3.2, 4.2, 5.1 and 6.1 on explicit drawings (field GF(2^16), random values).

For each graph K_{l,m,n} (l = 1, 2; and l = 0, the bipartite case of Remark 8.3) and each of seven drawings
   - the alternating 3-line drawing (optimal),
   - two random straight-line drawings (random cut of each rotation),
   - four drawings obtained from the first by 3, 10, 40, 200 random edge-vertex switches
     (adjacent edges cross, pairs of edges cross several times: the setting of iocr),
the program checks
   C  the cycle identity  z^T R z' = 0  for the pairing matrix R (Lemma 2.1);
   D  dim S = value of the theorem (Lemma 4.2);
   I  the rank of the evaluation of S on T_D is dim S (injectivity, Lemma 5.1);
   O  sum_{(e,f) in T} g(e,f) P(e,f) P'(f,e) = 0 for all P, P' in a basis of S (Lemma 6.1);
   L  (first two drawings only) for a random P in S, each j in B, random J1, J2 and Q:
      the sum of Lemma 3.2 for H = P (u+v) U(x) V(y) Q(u,v) over all ordered pairs of edges is 0,
      and H(e,f) = 0 for every dependent pair that is not a pair of distinct edges at j
      (Step 1 of the proof of Lemma 5.1).
Output per drawing: (number of independent pairs with an odd number of crossings, rank).

Usage: python3 check_identities.py [quick]
"""
import random
import sys
from common import (Model, optimal_drawing, pairing_matrix, random_points, switched, cycle_identity_holds,
                    odd_pairs, rank, claimed, independent, mul, power, inv, ORDER)

CASES = [(1, 1, 1), (1, 2, 2), (1, 2, 3), (1, 3, 3), (1, 2, 5), (1, 3, 4), (1, 4, 4), (1, 3, 6), (1, 4, 5),
         (1, 5, 5), (2, 1, 1), (2, 1, 3), (2, 2, 2), (2, 2, 3), (2, 3, 3), (2, 3, 4), (2, 4, 3), (2, 4, 4),
         (2, 3, 5), (2, 4, 5), (2, 5, 5), (0, 3, 4), (0, 4, 4), (0, 4, 5), (0, 5, 5)]
if len(sys.argv) > 1 and sys.argv[1] == "quick":
    CASES = [c for c in CASES if sum(c) <= 9]
elif len(sys.argv) > 1 and sys.argv[1] == "long":
    CASES += [(1, 6, 6), (1, 5, 7), (2, 5, 6), (2, 3, 7), (2, 6, 6), (2, 5, 7)]


def poly_value(model, coef, quad):
    s = 0
    for c, v in zip(coef, model.mono_values(quad)):
        s ^= mul(c, v)
    return s


def localization(model, R, basis, seed):
    """Test L.  Returns (identity holds, dependent terms vanish, number of tests)."""
    rnd = random.Random(seed)
    E = len(model.edges)
    dx, du, dy, dv = model.deg
    M, N = model.M, model.N
    ok1 = ok2 = True
    tests = 0
    for j in model.B:
        coef = [0] * len(model.mons)
        for b in basis:                                   # a random element of S
            c = rnd.randrange(ORDER)
            coef = [x ^ mul(c, y) for x, y in zip(coef, b)]
        rest = [p for p in model.B if p != j]
        rnd.shuffle(rest)
        s1, s2 = M - 2 - dx, M - 2 - dy
        J1 = model.A1 + rest[:s1 - len(model.A1)]          # A1 goes to J1, A2 goes to J2
        J2 = model.A2 + rest[s1 - len(model.A1):]
        assert len(J1) == s1 and len(J2) == s2
        qmons = [(a, b) for a in range(dv + 1) for b in range(du + 1)]      # Q has degree (dv, du) in (u, v)
        qcoef = [rnd.randrange(ORDER) for _ in qmons]
        uj = model.U[j]

        def UV(x, J):
            r = 1
            for h in J:
                r = mul(r, mul(x ^ model.U[h], inv(uj ^ model.U[h])))
            return r
        total = 0
        for e in range(E):
            for f in range(E):
                x, u = model.pt[e]
                y, v = model.pt[f]
                q = 0
                for (a, b), c in zip(qmons, qcoef):
                    q ^= mul(c, mul(power(u, a), power(v, b)))
                h = mul(mul(poly_value(model, coef, (x, u, y, v)), u ^ v), mul(mul(UV(x, J1), UV(y, J2)), q))
                if R[e][f]:
                    total ^= mul(mul(model.wt[e], model.wt[f]), h)
                at_j = e != f and j in model.edges[e] and j in model.edges[f]
                if h and not at_j and not independent(model.edges[e], model.edges[f]):
                    ok2 = False
        ok1 &= total == 0
        tests += 1
    return ok1, ok2, tests


allok = True
for sizes in CASES:
    l, m, n = sizes
    model = Model(l, m, n, seed=7)
    edges, V = model.edges, model.V
    basis = model.S1()
    H = claimed(l, m, n)
    pts0, R0 = optimal_drawing(sizes)
    drawings = [R0]
    for sd in range(2):
        drawings.append(pairing_matrix(random_points(V, seed=sd), edges, gap_seed=sd))
    for sd, k in enumerate((3, 10, 40, 200)):
        drawings.append(switched(R0, edges, V, k, sd))
    res = []
    ok = len(basis) == H
    loc_tests = 0
    for idx, R in enumerate(drawings):
        okC = cycle_identity_holds(R, V, edges)[0]
        T = odd_pairs(R, edges)
        okT = set(T) == set((f, e) for (e, f) in T)
        if basis and T:
            E1 = model.evaluate(basis, T)
            E2 = model.evaluate(basis, [(f, e) for (e, f) in T])
            r = rank(E1)
            gw = [model.g(e, f) for (e, f) in T]
            okO = True
            for row in E1:
                rg = [mul(a, b) for a, b in zip(row, gw)]
                for row2 in E2:
                    s = 0
                    for a, b in zip(rg, row2):
                        s ^= mul(a, b)
                    okO &= s == 0
        else:
            r, okO = 0, True
        okL = True
        if idx < 2 and basis:
            a, b, c = localization(model, R, basis, seed=idx)
            okL = a and b
            loc_tests += c
        ok &= okC and okT and okO and okL and r == H and 2 * H <= len(T)
        res.append((len(T) // 2, r))
    allok &= ok
    print("K_{%d,%d,%d}: value %d, dim S = %d; (odd independent pairs, rank on T): %s; localization tests: %d; %s"
          % (l, m, n, H, len(basis), " ".join("(%d,%d)" % x for x in res), loc_tests, "OK" if ok else "FAIL"), flush=True)
print("ALL OK" if allok else "SOME FAIL")
sys.exit(0 if allok else 1)
