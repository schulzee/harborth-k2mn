#!/usr/bin/env python3
"""Arithmetic identities of the paper (exact integer arithmetic).

1. Harborth's bound for three classes, A(l,m,n), is equal to the closed forms of Theorems 1 and 2,
   and to the entries of the parity table of Section 5.
2. The published values for small parts (Asano; Huang-Zhao; Ho) are equal to the closed forms.
3. The two forms of the tripartite bound (Gethner et al.; Harborth, specialised) are equal.
4. Known implications from Zarankiewicz's formula for cr(K_{1,m,n}) (Ho; Yang-Wang).
5. The corollary for K_{1,1,m,n}: the three lower bounds of Yang, Lu, Chen and Yang give Harborth's
   number, with the corrected value of cr(K_{2,2r,2s+1}).
6. Harborth's general bound, in the form that is printed in the survey of Clancy, Haythorpe and
   Newcombe (Theorem 2.1 there), is equal to A(n1,n2,n3) for three classes and to
   Z(m+2,n+2) - mn + floor(m/2)floor(n/2) for K_{1,1,m,n}.  (Harborth's paper itself was not read.)
"""
from fractions import Fraction as Fr
from itertools import combinations
from common import Z, Z2, A3, claimed

LIMIT = 60


def harborth3(parts):
    return (sum(Z2(i) * Z2(sum(parts) - i) for i in parts)
            - sum(Z2(i) * Z2(j) for i, j in combinations(parts, 2)))


def harborth_general(x):
    """Harborth's bound as printed in Clancy-Haythorpe-Newcombe, Theorem 2.1."""
    k, s = len(x), sum(x)
    c = sum(v % 2 for v in x)
    four = sum(3 * x[i] * x[j] * x[p] * x[q] for i, j, p, q in combinations(range(k), 4))
    h = c // 2
    even = sum(x[i] * x[j] for i, j in combinations(range(k), 2) if x[i] % 2 == 0 and x[j] % 2 == 0)
    mixed = sum(x[i] * x[j] for i, j in combinations(range(k), 2) if x[i] % 2 != x[j] % 2)
    odd = sum(x[i] * x[j] for i, j in combinations(range(k), 2) if x[i] % 2 == 1 and x[j] % 2 == 1)
    bracket = four + 3 * (h * (h - 1) // 2) - (c // 2) * even - ((c - 1) // 2) * mixed - ((c - 2) // 2) * odd
    assert bracket % 8 == 0
    return (bracket // 8 + sum(Z2(v) * Z2(s - v) for v in x)
            - sum(Z2(x[i]) * Z2(x[j]) for i, j in combinations(range(k), 2)))


def table(l, a, b, e, d):
    if l == 1:
        return {(0, 0): a * a * b * b, (0, 1): a * a * b * (b + 1), (1, 0): a * (a + 1) * b * b,
                (1, 1): a * (a + 1) * b * (b + 1)}[(e, d)] - a * b
    m, n = 2 * a + e, 2 * b + d
    return {(0, 0): a * (a + 1) * b * (b + 1), (0, 1): a * (a + 1) * (b + 1) ** 2,
            (1, 0): (a + 1) ** 2 * b * (b + 1), (1, 1): (a + 1) ** 2 * (b + 1) ** 2}[(e, d)] - m * n


cnt = 0
for l in (1, 2):
    for m in range(1, LIMIT + 1):
        for n in range(1, LIMIT + 1):
            v = claimed(l, m, n)
            assert A3(l, m, n) == v == harborth3((l, m, n)) == table(l, m // 2, n // 2, m % 2, n % 2)
            assert v == claimed(l, n, m)
            cnt += 1
print("1. A(l,m,n) = closed form = parity table, l = 1, 2 and 1 <= m, n <= %d: %d cases, all equal" % (LIMIT, cnt))

for n in range(1, LIMIT + 1):
    assert claimed(1, 3, n) == 2 * Z2(n) + n // 2          # Asano 1986
    assert claimed(2, 3, n) == 4 * Z2(n) + n               # Asano 1986
    assert claimed(1, 4, n) == n * (n - 1)                 # Huang-Zhao 2008, Ho 2008
    assert claimed(2, 4, n) == 6 * Z2(n) + 2 * n           # Ho 2013
print("2. published formulas for K_{1,3,n}, K_{2,3,n}, K_{1,4,n}, K_{2,4,n}, n <= %d: all equal" % LIMIT)

cnt = 0
for p in range(1, 13):
    for q in range(1, 13):
        for r in range(1, 13):
            assert A3(p, q, r) == harborth3((p, q, r))
            cnt += 1
print("3. A(n1,n2,n3) = sum_i Z2(n_i) Z2(n - n_i) - sum_{i<j} Z2(n_i) Z2(n_j), parts <= 12: %d cases, all equal" % cnt)

cnt = 0
for m in range(1, LIMIT + 1):
    for n in range(1, LIMIT + 1):
        target = claimed(1, m, n)
        if m % 2 == 0 and n % 2 == 0:      # Ho 2008, first bound
            assert Z(m + 1, n + 1) - (n * (m // 2) * ((m + 1) // 2)) // m == target
        if m % 2 == 0:                     # Ho 2008, second bound (m even)
            lb = Fr(Z(m + 1, n + 2) + Z(m + 1, n) - Fr(m, 2) * (Fr(m, 2) + n - 1), 2)
            if n % 2 == 1:
                assert lb == target
            assert lb <= target
        if m % 2 == 1 and n % 2 == 1:      # Yang-Wang 2021
            assert Fr(Z(m + 2, n) + Z(m, n + 2) - (m // 2) ** 2 - (n // 2) ** 2, 2) == target
        cnt += 1
print("4. Ho / Yang-Wang bounds with Zarankiewicz's formula give the value of Theorem 1 for cr(K_{1,m,n}): checked, m, n <= %d" % LIMIT)

cnt = 0
for r in range(0, 31):
    for s in range(0, 31):
        # both even: m = 2r, n = 2s (r, s >= 1)
        if r >= 1 and s >= 1:
            m, n = 2 * r, 2 * s
            lb = Fr(Z(m + 1, n + 3) + Z(m + 3, n + 1) - m * n - Fr(m * m + n * n, 4), 2)
            assert lb == Z(m + 2, n + 2) - m * n + r * s
        # both odd: m = 2r+1, n = 2s+1
        m, n = 2 * r + 1, 2 * s + 1
        lb = Fr(claimed(1, m + 1, n + 1) + claimed(2, m, n) - Fr((m + 1) * (n + 1), 4) + 1, 2)
        assert lb == Z(m + 2, n + 2) - m * n + r * s
        # m even, n odd: m = 2r, n = 2s+1 (r >= 1)
        if r >= 1:
            m, n = 2 * r, 2 * s + 1
            k2 = claimed(2, m, n)
            assert k2 == r * (r + 1) * (s + 1) ** 2 - 2 * r * (2 * s + 1)        # the corrected value
            lb = Fr(Z(m + 1, n + 2) + Z(m + 3, n + 2) + 2 * k2 - m * (n + 1) - Fr((n + 1) ** 2, 4), 4)
            assert lb == Z(m + 2, n + 2) - m * n + r * s == r * (r + 1) * (s + 1) ** 2 - r * (3 * s + 2)
        cnt += 1
print("5. K_{1,1,m,n}: the three lower bounds give Z(m+2,n+2) - mn + floor(m/2)floor(n/2): checked, r, s <= 30")
for p in range(1, 13):
    for q in range(1, 13):
        for r in range(1, 13):
            assert harborth_general((p, q, r)) == A3(p, q, r)
for m in range(1, LIMIT + 1):
    for n in range(1, LIMIT + 1):
        assert harborth_general((1, 1, m, n)) == Z(m + 2, n + 2) - m * n + (m // 2) * (n // 2)
        assert harborth_general((m, n)) == Z(m, n)
print("6. Harborth's general bound (as printed in the survey): equal to A for three classes (parts <= 12), to Z(m,n) for two classes and to Z(m+2,n+2) - mn + floor(m/2)floor(n/2) for K_{1,1,m,n} (m, n <= %d)" % LIMIT)
print("ALL OK")
