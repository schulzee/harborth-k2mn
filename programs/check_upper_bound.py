#!/usr/bin/env python3
"""The upper bound: explicit straight-line drawings and a crossing counter (exact rational arithmetic).

For l = 1, 2 and all 1 <= m, n <= LIMIT the program makes the alternating 3-line drawing of K_{l,m,n}
(Gethner, Hogben, Lidicky, Pfender, Ruiz, Young; a rectilinear form of Harborth's drawing), verifies
that no three vertices of different position are collinear in a way that makes the drawing degenerate,
counts the pairs of crossing edges, and compares the count with the closed form of Theorems 1 and 2.

The last part concerns Corollary 1.4: the drawing of K_{2,m,n} is extended to a drawing of K_{1,1,m,n}.
The new edge aa' is drawn on the line of the class A, on the side that does not contain the centre (from
a outwards, through the point at infinity, to a'); its crossings with the other edges are counted.

Usage: python3 check_upper_bound.py [LIMIT]      (default LIMIT = 9)
"""
import sys
from fractions import Fraction as Fr
from common import graph, three_line_points, count_crossings, claimed, Degenerate, A3, Z, segments_cross

LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 9


def crossings_of_three_line_drawing(sizes):
    cls, edges = graph(*sizes)
    for jit in (0, 50, 51, 52):
        pts = three_line_points(sizes, jitter=jit, seed=1)
        try:
            return count_crossings(pts, edges), jit
        except Degenerate:
            continue
    raise RuntimeError("no position found")


ok = True
perturbed = 0
for l in (1, 2):
    print("l = %d: number of crossings of the drawing of K_{%d,m,n}; rows m = 1..%d, columns n = 1..%d" % (l, l, LIMIT, LIMIT))
    for m in range(1, LIMIT + 1):
        row = []
        for n in range(1, LIMIT + 1):
            c, jit = crossings_of_three_line_drawing((l, m, n))
            perturbed += 1 if jit else 0
            good = c == claimed(l, m, n) == A3(l, m, n)
            ok &= good
            row.append("%d%s" % (c, "" if good else "(!=%d)" % claimed(l, m, n)))
        print("  " + " ".join("%4s" % x for x in row))
print("drawings that needed a perturbation (degenerate position):", perturbed)

# K_{1,1,m,n}: the 3-line drawing of K_{2,m,n} (A = {0, 1} on the x-axis, a = (1/2, 0), a' = (-3, 0)) and the edge aa'.
print("K_{1,1,m,n}: crossings of the drawing of K_{2,m,n} with the added edge aa'; rows m = 1..%d, columns n = 1..%d" % (LIMIT, LIMIT))
FAR = Fr(10 ** 9)
for m in range(1, LIMIT + 1):
    row = []
    for n in range(1, LIMIT + 1):
        cls, edges = graph(2, m, n)
        pts = three_line_points((2, m, n))
        assert pts[0] == (Fr(1, 2), Fr(0)) and pts[1] == (Fr(-3), Fr(0))
        base = count_crossings(pts, edges)
        extra = 0
        for (i, j) in edges:
            if i in (0, 1):
                assert pts[j][1] != 0        # the edge meets the x-axis only in its end vertex a or a'
                continue
            assert pts[i][1] != 0 and pts[j][1] != 0
            extra += segments_cross(pts[0], (FAR, Fr(0)), pts[i], pts[j])
            extra += segments_cross(pts[1], (-FAR, Fr(0)), pts[i], pts[j])
        total = base + extra
        good = total == Z(m + 2, n + 2) - m * n + (m // 2) * (n // 2) and extra == (m // 2) * (n // 2)
        ok &= good
        row.append("%d%s" % (total, "" if good else "(!)"))
    print("  " + " ".join("%4s" % x for x in row))
print("ALL OK: every count is equal to the value of Theorem 1.1 / Theorem 1.2 / Corollary 1.4" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
