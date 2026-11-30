"""The grid scheme for K_{l,m,n}, general l (Remark 8.1 of the K_{2,m,n} paper), with free choice of the box.
Rows B+ = B + A (values U), columns C+ = C + A (values W).  Box: degrees (dx,du,dy,dv), dx+dy = M-3, du+dv = N-3.
A = A1 + A2.   a in A1:  P(x,u,s_a,v) divisible by (u+t_a) prod_{b != a}(v+t_b)
               a in A2:  P(s_a,u,y,v) divisible by (v+t_a) prod_{b != a}(u+t_b)
Computes dim S (GF(2^16), random values) and compares with the formula and with Harborth's number.
"""
import sys, itertools, random
import numpy as np, galois
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import common as cm
GF = galois.GF(2 ** 16, irreducible_poly=galois.Poly.Int(0x1100B), primitive_element=2, verify=False)
assert int(GF(1234) * GF(5678)) == cm.mul(1234, 5678)

def box(M, N, ox, ou):
    """ox = 0: dx = ceil((M-3)/2), dy = floor; ox = 1: reversed.  ou = 0: du = ceil((N-3)/2), dv = floor; ou = 1 reversed."""
    a, b = (M - 2) // 2, (M - 3) // 2      # ceil, floor of (M-3)/2
    c, d = (N - 2) // 2, (N - 3) // 2
    dx, dy = (a, b) if ox == 0 else (b, a)
    du, dv = (c, d) if ou == 0 else (d, c)
    return (dx, du, dy, dv)

class Scheme(cm.Model):
    def __init__(self, l, m, n, A1, A2, degs, seed=1):
        super().__init__(l, m, n, seed=seed, A1=A1, A2=A2)
        self.deg = degs
        self.mons = list(itertools.product(*(range(d + 1) for d in degs))) if min(degs) >= 0 else []
    def basis(self):
        if not self.mons: return GF.Zeros((0, 0))
        rows = self.condition_rows()
        if not rows: return GF.Identity(len(self.mons))
        return GF(rows).null_space()
    def eval_matrix(self, basis, pairs):
        if basis.shape[0] == 0: return GF.Zeros((0, len(pairs)))
        x = GF([self.pt[e][0] for (e, f) in pairs]); u = GF([self.pt[e][1] for (e, f) in pairs])
        y = GF([self.pt[f][0] for (e, f) in pairs]); v = GF([self.pt[f][1] for (e, f) in pairs])
        Mv = GF.Zeros((len(self.mons), len(pairs)))
        for r, (a, b, c, d) in enumerate(self.mons):
            Mv[r] = (x ** a) * (u ** b) * (y ** c) * (v ** d)
        return basis @ Mv
    def gvec(self, pairs):
        return GF([self.g(e, f) for (e, f) in pairs])

def z(k): return (k // 2) * ((k - 1) // 2)

def formula3(m, n, degs):
    """lower bound for dim S, l = 3, |A1| = 1, |A2| = 2 (see the report)"""
    dx, du, dy, dv = degs
    c1 = (du + 1) * (dv + 1) - max(du, 0) * max(dv - 1, 0)
    c2 = (du + 1) * (dv + 1) - max(du - 1, 0) * max(dv, 0)
    ov = (du + 1) * (dv + 1) - (du * dv - 1 if du >= 1 and dv >= 1 else 0)
    return cm.Z(m + 3, n + 3) - ((dx + 1) * c1 + 2 * (dy + 1) * c2 - 2 * ov)

if __name__ == "__main__":
    l = int(sys.argv[1]); nmax = int(sys.argv[2])
    print("l=%d.  columns: (m,n) H | for each |A1| = 0..l: max over the 4 boxes of dim S [box index ox,ou] | best | H - best" % l)
    for m in range(2, nmax + 1):
        for n in range(m, nmax + 1):
            H = cm.A3(l, m, n); out = []; best = 0
            for k in range(l + 1):
                vals = {}
                for ox in (0, 1):
                    for ou in (0, 1):
                        d = box(m + l, n + l, ox, ou)
                        sch = Scheme(l, m, n, list(range(k)), list(range(k, l)), d, seed=3)
                        vals[(ox, ou)] = sch.basis().shape[0]
                out.append(vals); best = max(best, max(vals.values()))
            s = " | ".join("k=%d: %s" % (k, " ".join("%d%d:%d" % (ox, ou, val) for (ox, ou), val in sorted(v.items()))) for k, v in enumerate(out))
            extra = ""
            if l == 3:
                extra = " formula(k=1) " + " ".join(str(formula3(m, n, box(m + 3, n + 3, ox, ou))) for ox in (0, 1) for ou in (0, 1))
            print("(%d,%d) H=%d | %s | best=%d deficit=%d%s" % (m, n, H, s, best, H - best, extra), flush=True)
