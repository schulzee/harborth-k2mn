#!/usr/bin/env python3
"""The dimension of the space S of Definition 4.1 (Lemma 4.2), by two independent computations.

(a) Exact count over F_2.  After the translation of each variable by its prescribed value, the
    conditions say that certain coefficients are zero.  The program lists the monomials of the box and
    removes the forbidden ones.  This is the proof of Lemma 4.2 as a program.
(b) Linear algebra over GF(2^16) with random values for the variables s_a, t_a: the null space of the
    conditions as they are stated (no translation).

Both numbers are compared with the values of Theorems 1.1 and 1.2.
Usage: python3 check_dimension.py [LIMIT_A] [LIMIT_B]     (defaults 30 and 7)
"""
import sys
from itertools import product
from common import Model, claimed, Z

LIMIT_A = int(sys.argv[1]) if len(sys.argv) > 1 else 30
LIMIT_B = int(sys.argv[2]) if len(sys.argv) > 2 else 7


def degrees(l, m, n):
    M, N = m + l, n + l
    return ((M - 2) // 2, (N - 3) // 2, (M - 3) // 2, (N - 2) // 2)       # (dx, du, dy, dv)


def exact_dimension(l, m, n):
    deg = degrees(l, m, n)
    if min(deg) < 0:
        return 0
    # each condition fixes two variables; after translation it kills the monomials with exponent 0 in both
    planes = [(0, 3)] if l == 1 else [(0, 1), (2, 3), (1, 2), (0, 3)]     # (i), (ii), (iii), (iv)
    count = 0
    for mon in product(*(range(d + 1) for d in deg)):
        if not any(mon[i] == 0 and mon[j] == 0 for (i, j) in planes):
            count += 1
    return count


ok = True
cnt = 0
for l in (1, 2):
    for m in range(1, LIMIT_A + 1):
        for n in range(1, LIMIT_A + 1):
            d = degrees(l, m, n)
            box = 1
            for x in d:
                box *= max(x + 1, 0)
            ok &= box == Z(m + l, n + l) and exact_dimension(l, m, n) == claimed(l, m, n)
            cnt += 1
print("(a) exact count: dim of the box = Z(m+l,n+l) and dim S = value of the theorem, l = 1, 2, m, n <= %d: %d cases, %s"
      % (LIMIT_A, cnt, "all equal" if ok else "FAIL"))

for l in (1, 2):
    print("(b) GF(2^16), l = %d: dim S for m = 1..%d (rows), n = 1..%d (columns)" % (l, LIMIT_B, LIMIT_B))
    for m in range(1, LIMIT_B + 1):
        row = []
        for n in range(1, LIMIT_B + 1):
            d = len(Model(l, m, n, seed=100 * m + n).S1())
            ok &= d == claimed(l, m, n)
            row.append(d)
        print("  " + " ".join("%4d" % x for x in row))
print("ALL OK" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
