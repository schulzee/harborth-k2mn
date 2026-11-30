#!/usr/bin/env python3
"""Numerical test of the local detector (Lemma 2.2, Theorem A.1; Schaefer-Stefankovic, arXiv:2611.21516, Theorem 3).

M_N(L)_{(a,b),(c,d)} = sum_{p != q} L_pq lambda_p lambda_q (w_p + w_q) w_p^(a+d) w_q^(b+c),
0 <= a, c <= ceil((N-3)/2), 0 <= b, d <= floor((N-3)/2), lambda_p = 1 / prod_{q != p} (w_p + w_q).

1. For random nodes in GF(2^16) the matrix is nonsingular: for ALL tournaments with N = 3, 4, 5, and for
   the transitive tournament and random tournaments with N = 6, ..., 10.  (A nonzero value of the
   determinant at one point proves that the determinant is not the zero rational function.)
2. The hypothesis "entries of L in F_2" is necessary: for N = 4 the program constructs a matrix L with
   entries in GF(2^16), L_pq + L_qp = 1, for which M_4(L) is singular (Remark A.7).
"""
import random
import sys
from itertools import product
from common import mul, inv, power, prod, rank, ORDER, LOG, EXP


def detector_matrix(L, w):
    N = len(w)
    s1, s2 = (N - 2) // 2, (N - 3) // 2           # ceil and floor of (N-3)/2
    lam = [inv(prod(w[p] ^ w[q] for q in range(N) if q != p)) for p in range(N)]
    idx = [(a, b) for a in range(s1 + 1) for b in range(s2 + 1)]
    kern = [[mul(L[p][q], mul(mul(lam[p], lam[q]), w[p] ^ w[q])) if p != q else 0 for q in range(N)] for p in range(N)]
    M = []
    for (a, b) in idx:
        row = []
        for (c, d) in idx:
            s = 0
            for p in range(N):
                for q in range(N):
                    if kern[p][q]:
                        s ^= mul(kern[p][q], mul(power(w[p], a + d), power(w[q], b + c)))
            row.append(s)
        M.append(row)
    return M


def tournament(bits, N):
    L = [[0] * N for _ in range(N)]
    k = 0
    for p in range(N):
        for q in range(p + 1, N):
            L[p][q] = bits[k]
            L[q][p] = 1 - bits[k]
            k += 1
    return L


ok = True
for N in (3, 4, 5):
    rnd = random.Random(N)
    w = rnd.sample(range(2, ORDER), N)
    cnt = 0
    for bits in product((0, 1), repeat=N * (N - 1) // 2):
        M = detector_matrix(tournament(bits, N), w)
        ok &= rank(M) == len(M)
        cnt += 1
    print("N = %d: matrix size %d, all %d tournaments: nonsingular: %s" % (N, len(M), cnt, ok))
for N in range(6, 11):
    good = True
    for trial in range(8):
        rnd = random.Random(100 * N + trial)
        pairs = N * (N - 1) // 2
        bits = [1] * pairs if trial == 0 else [rnd.randint(0, 1) for _ in range(pairs)]   # trial 0: transitive
        M = detector_matrix(tournament(bits, N), rnd.sample(range(2, ORDER), N))
        good &= rank(M) == len(M)
    ok &= good
    print("N = %d: matrix size %d, transitive and 7 random tournaments: nonsingular: %s" % (N, len(M), good))

# 2. a singular example with entries outside F_2 (N = 4, basis 1, X)
rnd = random.Random(4)
w = rnd.sample(range(2, ORDER), 4)
L0 = tournament([1] * 6, 4)
M0 = detector_matrix(L0, w)
lam = [inv(prod(w[p] ^ w[q] for q in range(4) if q != p)) for p in range(4)]
delta = mul(mul(lam[0], lam[1]), mul(w[0] ^ w[1], w[0] ^ w[1]))    # change of the off-diagonal entry per unit
root = power(mul(M0[0][0], M0[1][1]), ORDER // 2)                  # square root in GF(2^16)
c = mul(root ^ M0[0][1], inv(delta))
L1 = [row[:] for row in L0]
L1[0][1] ^= c
L1[1][0] ^= c
M1 = detector_matrix(L1, w)
sing = rank(M1) < 2 and all((L1[p][q] ^ L1[q][p]) == 1 for p in range(4) for q in range(4) if p != q)
print("N = 4, L_01 = 1 + c, L_10 = c with c = %d in GF(2^16) (not in F_2): L_pq + L_qp = 1 for all p != q, rank of M_4(L) = %d of 2: %s"
      % (c, rank(M1), "singular, as stated" if sing and c not in (0, 1) else "UNEXPECTED"))
ok &= sing and c not in (0, 1)
print("ALL OK" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
