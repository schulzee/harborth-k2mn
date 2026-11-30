"""Common code for the check programs (pure Python, no dependencies).

Contents
  1. the field GF(2^16) and linear algebra over it;
  2. the complete tripartite graph K_{l,m,n}, straight-line drawings, the intersection pairing R;
  3. the contracted bipartite model: cells, points, Lagrange weights, the polynomial spaces.

Notation follows the paper (paper/harborth_k2mn.md).  Vertices are numbered
  A = 0..l-1,  B = l..l+m-1,  C = l+m..l+m+n-1.
"""
import random
from fractions import Fraction as Fr
from functools import cmp_to_key
from itertools import product

# ------------------------------------------------------------------ 1. GF(2^16)
ORDER = 1 << 16
_POLY = 0x1100B                      # x^16 + x^12 + x^3 + x + 1
_Q = ORDER - 1
EXP = [0] * (4 * _Q + 1)
LOG = [0] * ORDER
_x = 1
for _i in range(_Q):
    EXP[_i] = _x
    LOG[_x] = _i
    _x <<= 1
    if _x & ORDER:
        _x ^= _POLY
assert _x == 1 and len(set(EXP[:_Q])) == _Q, "the polynomial is not primitive"
for _i in range(_Q, 2 * _Q):
    EXP[_i] = EXP[_i - _Q]
LOG[0] = 2 * _Q                      # then EXP[LOG[a] + LOG[b]] = 0 if a = 0 or b = 0


def mul(a, b):
    return EXP[LOG[a] + LOG[b]]


def inv(a):
    assert a != 0
    return EXP[_Q - LOG[a]]


def power(a, k):
    if k == 0:
        return 1
    if a == 0:
        return 0
    return EXP[(LOG[a] * k) % _Q]


def prod(values):
    r = 1
    for v in values:
        r = mul(r, v)
    return r


def echelon(rows):
    """Reduced row echelon form.  Returns (list of rows, list of pivot columns)."""
    rows = [list(r) for r in rows]
    out, piv = [], []
    ncols = len(rows[0]) if rows else 0
    for col in range(ncols):
        k = next((i for i, r in enumerate(rows) if r[col]), None)
        if k is None:
            continue
        p = rows.pop(k)
        lc = LOG[inv(p[col])]
        p = [EXP[lc + LOG[y]] for y in p]
        new = []
        for r in rows:
            if r[col]:
                lr = LOG[r[col]]
                r = [x ^ EXP[lr + LOG[y]] for x, y in zip(r, p)]
            new.append(r)
        rows = new
        for i, r in enumerate(out):
            if r[col]:
                lr = LOG[r[col]]
                out[i] = [x ^ EXP[lr + LOG[y]] for x, y in zip(r, p)]
        out.append(p)
        piv.append(col)
        if not rows:
            break
    return out, piv


def rank(rows):
    rows = [r for r in rows if any(r)]
    if not rows:
        return 0
    return len(echelon(rows)[1])


def nullspace(rows, ncols):
    """Basis of {c : sum_k row[k] c[k] = 0 for all rows}."""
    rows = [r for r in rows if any(r)]
    if not rows:
        return [[1 if i == j else 0 for j in range(ncols)] for i in range(ncols)]
    red, piv = echelon(rows)
    free = [c for c in range(ncols) if c not in set(piv)]
    basis = []
    for f in free:
        v = [0] * ncols
        v[f] = 1
        for r, p in zip(red, piv):
            v[p] = r[f]              # characteristic 2: no sign
        basis.append(v)
    return basis


# ------------------------------------------------------------------ 2. graphs and drawings
def Z2(k):
    return (k // 2) * ((k - 1) // 2)


def Z(M, N):
    return Z2(M) * Z2(N)


def A3(n1, n2, n3):
    """The number of crossings of the alternating 3-line drawing (Gethner et al.), which is
    Harborth's bound for three classes."""
    n = (n1, n2, n3)
    tot = 0
    for i in range(3):
        j, k = [x for x in range(3) if x != i]
        tot += Z2(n[j]) * Z2(n[k]) + Z2(n[i]) * ((n[j] * n[k]) // 2)
    return tot


def claimed(l, m, n):
    """The values of Theorems 1.1 and 1.2 (and Z(m,n) for l = 0, the bipartite case of Remark 8.3)."""
    if l == 0:
        return Z(m, n)
    if l == 1:
        return Z(m + 1, n + 1) - (m // 2) * (n // 2)
    if l == 2:
        return Z(m + 2, n + 2) - m * n
    raise ValueError


def graph(l, m, n):
    cls = [0] * l + [1] * m + [2] * n
    V = l + m + n
    edges = [(i, j) for i in range(V) for j in range(i + 1, V) if cls[i] != cls[j]]
    return cls, edges


def independent(e, f):
    return not (set(e) & set(f))


def three_line_points(sizes, jitter=0, seed=0):
    """Alternating 3-line drawing: class c is on the line with direction d_c; ceil(n/2) points on the
    ray +d_c at the distances t/(a+1), floor(n/2) points on the ray -d_c at the distances 3, 4, ...
    The directions are rational approximations of the angles 0, 120, 240 degrees."""
    rnd = random.Random(seed)
    dirs = [(Fr(1), Fr(0)), (Fr(-1, 2), Fr(866, 1000)), (Fr(-1, 2), Fr(-866, 1000))]
    pts = []
    for c, n in enumerate(sizes):
        a, b = (n + 1) // 2, n // 2
        dx, dy = dirs[c]
        for t in range(1, a + 1):
            d = Fr(t, a + 1)
            pts.append((dx * d, dy * d))
        for t in range(b):
            d = Fr(3 + t)
            pts.append((-dx * d, -dy * d))
    if jitter:
        pts = [(x + Fr(rnd.randint(-jitter, jitter), 10 ** 6), y + Fr(rnd.randint(-jitter, jitter), 10 ** 6))
               for x, y in pts]
    return pts


def random_points(V, seed=0, grid=10 ** 4):
    rnd = random.Random(seed)
    return [(Fr(rnd.randint(0, grid)), Fr(rnd.randint(0, grid))) for _ in range(V)]


def orient(p, q, r):
    v = (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return (v > 0) - (v < 0)


class Degenerate(Exception):
    pass


def segments_cross(p1, p2, p3, p4):
    """Proper crossing of the segments p1p2 and p3p4 (four distinct end points).  Exact."""
    o1, o2, o3, o4 = orient(p1, p2, p3), orient(p1, p2, p4), orient(p3, p4, p1), orient(p3, p4, p2)
    if 0 in (o1, o2, o3, o4):
        raise Degenerate("three collinear points")
    return o1 != o2 and o3 != o4


def count_crossings(pts, edges):
    """Number of pairs of independent edges that cross in the straight-line drawing."""
    c = 0
    for a in range(len(edges)):
        for b in range(a + 1, len(edges)):
            e, f = edges[a], edges[b]
            if independent(e, f) and segments_cross(pts[e[0]], pts[e[1]], pts[f[0]], pts[f[1]]):
                c += 1
    return c


def _angle_cmp(v):
    def half(d):
        return 0 if (d[1] > 0 or (d[1] == 0 and d[0] > 0)) else 1

    def cmp(a, b):
        da = (a[0][0] - v[0], a[0][1] - v[1])
        db = (b[0][0] - v[0], b[0][1] - v[1])
        ha, hb = half(da), half(db)
        if ha != hb:
            return ha - hb
        cr = da[0] * db[1] - da[1] * db[0]
        if cr == 0:
            raise Degenerate("two edges leave a vertex in the same direction")
        return -1 if cr > 0 else 1
    return cmp


def pairing_matrix(pts, edges, gap_seed=None):
    """The pairing R (mod 2) of a straight-line drawing, as a list of lists:
       R[e][f] = 1 if e, f are independent and cross;
       R[e][f] = [e before f in the linear order at v] if e != f have the common vertex v;
       R[e][e] = 1.
    The linear order at v is the counter-clockwise rotation, cut at a gap (chosen by gap_seed)."""
    E, V = len(edges), len(pts)
    nb = {v: [] for v in range(V)}
    for idx, (i, j) in enumerate(edges):
        nb[i].append((pts[j], idx))
        nb[j].append((pts[i], idx))
    rnd = random.Random(gap_seed)
    pos = {}
    for v in range(V):
        lst = sorted(nb[v], key=cmp_to_key(_angle_cmp(pts[v])))
        if gap_seed is not None and lst:
            s = rnd.randrange(len(lst))
            lst = lst[s:] + lst[:s]
        for k, (_, idx) in enumerate(lst):
            pos[(v, idx)] = k
    R = [[0] * E for _ in range(E)]
    for a in range(E):
        R[a][a] = 1
        for b in range(a + 1, E):
            ea, eb = edges[a], edges[b]
            common = set(ea) & set(eb)
            if common:
                v = common.pop()
                R[a][b] = 1 if pos[(v, a)] < pos[(v, b)] else 0
                R[b][a] = 1 - R[a][b]
            else:
                c = segments_cross(pts[ea[0]], pts[ea[1]], pts[eb[0]], pts[eb[1]])
                R[a][b] = R[b][a] = 1 if c else 0
    return R


def switched(R, edges, V, k, seed):
    """k random edge-vertex switches: the edge e is moved over the vertex v (v not on e).  This changes
    the parity of the crossings of e with every edge at v.  The result is the pairing of a drawing in
    which adjacent edges can cross and pairs of edges can cross several times."""
    rnd = random.Random(seed)
    R = [row[:] for row in R]
    E = len(edges)
    for _ in range(k):
        e = rnd.randrange(E)
        v = rnd.randrange(V)
        if v in edges[e]:
            continue
        for f in range(E):
            if f != e and v in edges[f]:
                R[e][f] ^= 1
                R[f][e] ^= 1
    return R


def cycle_identity_holds(R, V, edges):
    """z^T R z' = 0 for all z, z' in a basis of the cycle space over F_2."""
    E = len(edges)
    # cycle space = null space of the incidence matrix over F_2 (bit sets)
    piv = {}
    for v in range(V):
        r = 0
        for idx, e in enumerate(edges):
            if v in e:
                r |= 1 << idx
        for p, b in piv.items():
            if (r >> p) & 1:
                r ^= b
        if r:
            p = r.bit_length() - 1
            for q in list(piv):
                if (piv[q] >> p) & 1:
                    piv[q] ^= r
            piv[p] = r
    basis = []
    for fcol in (c for c in range(E) if c not in piv):
        z = 1 << fcol
        for p, b in piv.items():
            if (b >> fcol) & 1:
                z |= 1 << p
        basis.append(z)
    Rrow = [sum(R[a][b] << b for b in range(E)) for a in range(E)]
    Rz = []                                   # R z' as bit sets
    for z in basis:
        v = 0
        for a in range(E):
            if bin(Rrow[a] & z).count("1") & 1:
                v |= 1 << a
        Rz.append(v)
    ok = all(bin(z & w).count("1") % 2 == 0 for z in basis for w in Rz)
    return ok, len(basis)


def odd_pairs(R, edges):
    """T = ordered pairs (e, f) of independent edges with R(e, f) = 1."""
    E = len(edges)
    return [(a, b) for a in range(E) for b in range(E) if a != b and R[a][b] and independent(edges[a], edges[b])]


# ------------------------------------------------------------------ 3. the contracted model
class Model:
    """K_{l,m,n} in the contracted bipartite model, with random field values for the variables.

    Rows  B+ = B + A  with the values U (u_p for p in B, s_a for a in A).
    Columns C+ = C + A with the values W (w_c for c in C, t_a for a in A).
    Edge pc -> cell (p, c);  edge ac -> cell (a, c);  edge ap -> cell (p, a).
    A1, A2: the partition of A used for the vanishing conditions (A1 goes to J1, A2 to J2).
    Default: the spaces S of Definition 4.1 (l = 1: A2 = A; l = 2: A1 = {a}, A2 = {a'}); l = 0: no conditions.
    """

    def __init__(self, l, m, n, seed=1, A1=None, A2=None):
        self.l, self.m, self.n = l, m, n
        self.M, self.N = m + l, n + l
        self.cls, self.edges = graph(l, m, n)
        self.V = l + m + n
        self.A = list(range(l))
        self.B = list(range(l, l + m))
        self.C = list(range(l + m, l + m + n))
        if A1 is None and A2 is None:
            A1, A2 = ([], [0]) if l == 1 else ([0], [1]) if l == 2 else ([], list(range(l)))
        self.A1, self.A2 = list(A1), list(A2)
        assert sorted(self.A1 + self.A2) == self.A
        rnd = random.Random(seed)
        vals = rnd.sample(range(2, ORDER), 2 * self.V)
        self.U = {v: vals[v] for v in self.A + self.B}             # s_a, u_p
        self.W = {v: vals[self.V + v] for v in self.A + self.C}    # t_a, w_c
        self.rows, self.cols = self.B + self.A, self.C + self.A
        self.beta = {i: inv(prod(self.U[i] ^ self.U[h] for h in self.rows if h != i)) for i in self.rows}
        self.gamma = {j: inv(prod(self.W[j] ^ self.W[h] for h in self.cols if h != j)) for j in self.cols}
        self.cell = []
        for (i, j) in self.edges:                # i < j, classes in the order A, B, C
            ci, cj = self.cls[i], self.cls[j]
            if (ci, cj) == (1, 2):
                self.cell.append((i, j))
            elif (ci, cj) == (0, 2):
                self.cell.append((i, j))         # a is the row
            else:
                self.cell.append((j, i))         # (0, 1): a is the column
        self.pt = [(self.U[r], self.W[c]) for (r, c) in self.cell]
        self.wt = [mul(self.beta[r], self.gamma[c]) for (r, c) in self.cell]
        M, N = self.M, self.N
        # degree bounds (dx, du, dy, dv) = (ceil, floor, floor, ceil) of (M-3)/2, (N-3)/2, (M-3)/2, (N-3)/2
        self.deg = ((M - 2) // 2, (N - 3) // 2, (M - 3) // 2, (N - 2) // 2)
        self.mons = list(product(*(range(d + 1) for d in self.deg))) if min(self.deg) >= 0 else []

    # --- the vanishing conditions; a condition fixes two of the four variables (index: 0=x,1=u,2=y,3=v)
    def conditions(self):
        s, t = self.U, self.W
        out = []
        for a in self.A1:
            out.append({1: t[a], 2: s[a]})                       # P(x, t_a, s_a, v) = 0
            out += [{2: s[a], 3: t[b]} for b in self.A if b != a]  # P(x, u, s_a, t_b) = 0
        for a in self.A2:
            out.append({0: s[a], 3: t[a]})                       # P(s_a, u, y, t_a) = 0
            out += [{0: s[a], 1: t[b]} for b in self.A if b != a]  # P(s_a, t_b, y, v) = 0
        return out

    def condition_rows(self):
        """Linear equations for the coefficient vector (one equation for each monomial in the free variables)."""
        rows = []
        index = {mon: k for k, mon in enumerate(self.mons)}
        for cond in self.conditions():
            fixed = sorted(cond)
            free = [i for i in range(4) if i not in cond]
            for ef in product(*(range(self.deg[i] + 1) for i in free)):
                row = [0] * len(self.mons)
                for eg in product(*(range(self.deg[i] + 1) for i in fixed)):
                    mon = [0] * 4
                    for i, e in zip(free, ef):
                        mon[i] = e
                    val = 1
                    for i, e in zip(fixed, eg):
                        mon[i] = e
                        val = mul(val, power(cond[i], e))
                    row[index[tuple(mon)]] = val
                rows.append(row)
        return rows

    def S1(self):
        """A basis of S1 (coefficient vectors with respect to self.mons)."""
        if not self.mons:
            return []
        return nullspace(self.condition_rows(), len(self.mons))

    def mono_values(self, quad):
        """Values of all monomials at the point quad = (x, u, y, v)."""
        pw = [[power(quad[i], e) for e in range(self.deg[i] + 1)] for i in range(4)]
        return [EXP[LOG[EXP[LOG[pw[0][a]] + LOG[pw[1][b]]]] + LOG[EXP[LOG[pw[2][c]] + LOG[pw[3][d]]]]]
                for (a, b, c, d) in self.mons]

    def evaluate(self, basis, pairs):
        """Matrix (basis element) x (ordered pair (e, f)) of the values P(e, f)."""
        cols = [self.mono_values(self.pt[e] + self.pt[f]) for (e, f) in pairs]
        out = []
        for coef in basis:
            lc = [LOG[c] for c in coef]
            row = []
            for mv in cols:
                s = 0
                for a, y in zip(lc, mv):
                    s ^= EXP[a + LOG[y]]
                row.append(s)
            out.append(row)
        return out

    def g(self, e, f):
        """The weight g(e, f) = wt(e) wt(f) (U_e + U_f)(W_e + W_f) of Lemma 6.1."""
        return mul(mul(self.wt[e], self.wt[f]), mul(self.pt[e][0] ^ self.pt[f][0], self.pt[e][1] ^ self.pt[f][1]))


def optimal_drawing(sizes):
    """The alternating 3-line drawing; a small perturbation is used if the position is degenerate."""
    cls, edges = graph(*sizes)
    for jit in (0, 50, 51, 52, 53):
        pts = three_line_points(sizes, jitter=jit, seed=1)
        try:
            return pts, pairing_matrix(pts, edges)
        except Degenerate:
            continue
    raise RuntimeError("no position found")
