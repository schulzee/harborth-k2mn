#!/usr/bin/env python3
"""Why the method stops at l = 3 (Remarks 8.1 and 8.2): the dimension deficit.  This is a computation, not a proof.

The vanishing conditions of the paper have a direct analogue for every l: split A = A1 + A2 and require
   for a in A1:  P(x, t_a, s_a, v) = 0  and  P(x, u, s_a, t_b) = 0 for all b in A, b != a;
   for a in A2:  P(s_a, u, y, t_a) = 0  and  P(s_a, t_b, y, v) = 0 for all b in A, b != a.
(l = 1: A2 = A.  l = 2: |A1| = |A2| = 1.  These are the spaces of the paper.)
For l = 3 the program computes the dimension for each size of A1 and compares it with Harborth's number
A(3, m, n).  It also reports the rank of the evaluation on T_D for the 3-line drawing, and, for l = 2,
the dimension of the symmetric variant (A1 empty) of Remark 8.2.
"""
import sys
from common import Model, A3, Z, optimal_drawing, odd_pairs, rank

CASES = [(3, 2, 2), (3, 3, 3), (3, 3, 4), (3, 4, 4), (3, 4, 6), (3, 5, 5)]
print("graph: Harborth's number H, dim of the box Z(m+3,n+3), dim of the space for |A1| = 0, 1, 2, 3, deficit H - max dim")
for (l, m, n) in CASES:
    H = A3(l, m, n)
    dims = []
    for k in range(l + 1):
        model = Model(l, m, n, seed=3, A1=list(range(k)), A2=list(range(k, l)))
        dims.append(len(model.S1()))
    print("K_{%d,%d,%d}: H = %d, Z = %d, dim = %s, deficit = %d" % (l, m, n, H, Z(m + l, n + l), dims, H - max(dims)))

l, m, n = 3, 4, 4
model = Model(l, m, n, seed=3)
basis = model.S1()
pts, R = optimal_drawing((l, m, n))
T = odd_pairs(R, model.edges)
print("K_{3,4,4}, A1 empty, 3-line drawing with %d crossings: rank of the evaluation of the space on T = %d (dimension %d)"
      % (len(T) // 2, rank(model.evaluate(basis, T)), len(basis)))

print("l = 2, Remark 8.2: value of Theorem 1.2, dim S (Definition 4.1), dim of the symmetric variant (A1 empty)")
for (m, n) in [(3, 3), (3, 4), (4, 4), (5, 5), (4, 5), (5, 6)]:
    print("K_{2,%d,%d}: %d, %d, %d" % (m, n, A3(2, m, n), len(Model(2, m, n, seed=3).S1()),
                                   len(Model(2, m, n, seed=3, A1=[], A2=[0, 1]).S1())))
