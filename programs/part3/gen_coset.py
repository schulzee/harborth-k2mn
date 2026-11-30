"""Write the coset model of a complete multipartite graph for anneal.c.
Parity vectors of all drawings = r0 + span(switch(e,v)); r0 = Harborth 3-line straight drawing (exact rationals).
Output file: P nm / r0 bits / for each move: count idx...   Usage: gen_coset.py l,m,n out.txt
"""
import sys
from fractions import Fraction as Fr

def graph(sizes):
    cls = []
    for i, s in enumerate(sizes): cls += [i] * s
    V = len(cls)
    edges = [(i, j) for i in range(V) for j in range(i + 1, V) if cls[i] != cls[j]]
    return cls, V, edges

def pts3(sizes):
    dirs = [(1, 0), (0, 1), (-1, -1)]
    pts = []
    for i, ni in enumerate(sizes):
        a, b = (ni + 1) // 2, ni // 2; dx, dy = dirs[i]
        for k in range(1, a + 1):
            r = Fr(k, a + 1) + Fr(i + 1, 1000 + 7 * k); pts.append((r * dx, r * dy))
        for k in range(b):
            r = Fr(3 + k) + Fr(i + 1, 900 + 11 * k); pts.append((-r * dx, -r * dy))
    return pts

def orient(p, q, r):
    v = (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    assert v != 0
    return v > 0

def model(sizes):
    cls, V, edges = graph(sizes)
    pts = pts3(sizes)
    pairs = []; r0 = []
    for a in range(len(edges)):
        for b in range(a + 1, len(edges)):
            e, f = edges[a], edges[b]
            if set(e) & set(f): continue
            x = (orient(pts[e[0]], pts[e[1]], pts[f[0]]) != orient(pts[e[0]], pts[e[1]], pts[f[1]])) and \
                (orient(pts[f[0]], pts[f[1]], pts[e[0]]) != orient(pts[f[0]], pts[f[1]], pts[e[1]]))
            pairs.append((a, b)); r0.append(int(x))
    pid = {}
    for i, (a, b) in enumerate(pairs): pid[(a, b)] = i; pid[(b, a)] = i
    at = [[i for i, e in enumerate(edges) if v in e] for v in range(V)]
    moves = []; flips = []
    for a, e in enumerate(edges):
        for v in range(V):
            if v in e: continue
            fl = [pid[(a, b)] for b in at[v] if not (set(e) & set(edges[b]))]
            moves.append((a, v)); flips.append(fl)
    return cls, V, edges, pairs, r0, moves, flips

def z(k): return (k // 2) * ((k - 1) // 2)
def A3(l, m, n):
    return z(m)*z(n) + z(l)*(m*n//2) + z(l)*z(n) + z(m)*(l*n//2) + z(l)*z(m) + z(n)*(l*m//2)

if __name__ == "__main__":
    sizes = tuple(int(x) for x in sys.argv[1].split(','))
    cls, V, edges, pairs, r0, moves, flips = model(sizes)
    with open(sys.argv[2], "w") as f:
        f.write("%d %d\n" % (len(pairs), len(moves)))
        f.write(" ".join(map(str, r0)) + "\n")
        for fl in flips: f.write("%d %s\n" % (len(fl), " ".join(map(str, fl))))
    print(sizes, "pairs", len(pairs), "moves", len(moves), "weight r0", sum(r0), "H", A3(*sizes) if len(sizes) == 3 else None)
