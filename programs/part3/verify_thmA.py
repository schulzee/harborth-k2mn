"""Checks for Theorem A (l = 3):  iocr(K_{3,m,n}) >= Z(m+3,n+3) - kappa(m,n).   Evidence; not a part of the proof.
For each (m,n): the space S (A1 = {a1}, A2 = {a2,a3}, box (ceil(m/2), ceil(n/2), floor(m/2), floor(n/2))):
  (1) dim S (linear algebra over GF(2^16)) = Z(m+3,n+3) - kappa(m,n) = H - delta(m,n);
  (2) on several drawings D (optimal 3-line, random straight-line, with random edge-vertex switches):
      rank of the evaluation of S on T_D = dim S (injectivity), and sum_T g P(e,f) P'(f,e) = 0 (isotropy);
  (3) the localization at a row a in A2: P(s_a,u,s_a,v) is divisible by (v+t_a) prod_{b != a}(u+t_b) for P in S.
"""
import sys, numpy as np
from scheme3 import Scheme, GF, cm

def z(k): return (k // 2) * ((k - 1) // 2)
def kappa(m, n):
    return ((m + 1) // 2 + 1) * (2 * ((n + 1) // 2) + n // 2 + 1) + 2 * (m // 2 + 1) * ((n + 1) // 2 + 2 * (n // 2) + 1) - 2 * (n + 2)
def delta(m, n):
    return (m * n) // 2 + n - 2 + (n % 2) * ((m + 1) // 2)
def H3(m, n): return cm.A3(3, m, n)

if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    # formula identities for a large range
    for m in range(2, 60):
        for n in range(2, 60):
            assert cm.Z(m + 3, n + 3) - kappa(m, n) == H3(m, n) - delta(m, n)
            assert H3(m, n) == z(m) * z(n) + z(m + n) + z(m) * ((3 * n) // 2) + z(n) * ((3 * m) // 2)
            assert H3(m, n) == cm.Z(3, m + n) + cm.Z(m, n + 3) + cm.Z(n, m + 3) - z(3) * z(m) - z(3) * z(n) - z(m) * z(n)
    print("formulas: Z(m+3,n+3) - kappa = H - delta, and H = sum Z(star) - sum zz: OK for 2 <= m,n < 60")
    for m in range(lo, hi + 1):
        for n in range(lo, hi + 1):
            degs = ((m + 1) // 2, (n + 1) // 2, m // 2, n // 2)
            sch = Scheme(3, m, n, [0], [1, 2], degs, seed=5)
            B = sch.basis(); d = B.shape[0]
            ok_dim = (d == cm.Z(m + 3, n + 3) - kappa(m, n))
            res = []
            V, edges = sch.V, sch.edges
            for name, kind, seed, sw in [('opt', 'opt', 0, 0), ('rand', 'rand', 1, 0), ('rand+sw', 'rand', 3, 80), ('opt+sw', 'opt', 4, 10), ('opt+sw', 'opt', 6, 2)]:
                if kind == 'opt': pts, R = cm.optimal_drawing((3, m, n))
                else:
                    pts = cm.random_points(V, seed=seed); R = cm.pairing_matrix(pts, edges, gap_seed=seed)
                if sw: R = cm.switched(R, edges, V, sw, seed + 7)
                T = cm.odd_pairs(R, edges); Tsw = [(f, e) for (e, f) in T]
                if d:
                    E1 = sch.eval_matrix(B, T); E2 = sch.eval_matrix(B, Tsw); g = sch.gvec(T)
                    r = int(np.linalg.matrix_rank(E1)); iso = bool(np.all((E1 * g) @ E2.T == 0))
                else: r, iso = 0, True
                res.append((len(T) // 2, r == d, iso))
            # (3) divisibility at rows a in A2: P(s_a,u,s_a,v) vanishes at v = t_a and at u = t_b (b != a)
            div = True
            if d:
                rnd = np.random.default_rng(1)
                for a in (1, 2):
                    sa = sch.U[a]
                    for trial in range(3):
                        free = int(rnd.integers(2, 60000))
                        for (uu, vv) in [(free, sch.W[a])] + [(sch.W[b], free) for b in (0, 1, 2) if b != a]:
                            x = GF(sa); u = GF(uu); y = GF(sa); v = GF(vv)
                            mv = GF([int((x ** p) * (u ** q) * (y ** r_) * (v ** s)) for (p, q, r_, s) in sch.mons])
                            if np.any(B @ mv != 0): div = False
            assert ok_dim and div and all(injective and isotropic for _, injective, isotropic in res)
            print("K_{3,%d,%d}: H=%d dim S=%d (formula %s) deficit=%d | drawings (iocr, injective, isotropic): %s | divisibility at A2 rows: %s"
                  % (m, n, H3(m, n), d, "OK" if ok_dim else "MISMATCH", H3(m, n) - d, res, div), flush=True)
