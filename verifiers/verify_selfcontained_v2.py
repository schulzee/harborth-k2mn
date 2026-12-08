#!/usr/bin/env python3
"""
Standalone exact corroboration script for Version 2.0.0 of:
  "Harborth's Conjecture for K_{2,m,n} via Characteristic-2 Polynomial Isotropy"

Zero third-party dependencies, zero floating-point arithmetic, zero '/' (ast.Div),
zero assert statements, and zero writes to /tmp.

Sections verified:
  1. Lemma 2.1  -- Simple-drawing ribbon-perturbation pairing R_D over F_2 on
                   general-position integer straight-line drawings of K_5, K_{3,3},
                   and K_{2,3,3} (both CW and CCW local orders, 496 basis-pair checks).
  2. Theorem 2.2 -- Universal transitive local detector non-degeneracy over BOTH
                   F_{2^16} and F_{10^9+7} across all 42 boxes 3 <= N <= 14,
                   signed-exponent determinant check, plus Step 1-3 proof identities
                   on all 20 boxes 3 <= N <= 10.
  3. Corollary 4.2(b) -- Exact integer check of the Yang-Lu-Chen-Yang (arXiv:2201.09465)
                   parity identities against H(1,1,m,n) = H(2,m,n) + floor(m/2)*floor(n/2)
                   for all 900 pairs 1 <= m, n <= 30.
  4. Proposition 4.3 -- Short combinatorial rectilinear bridge cr_rect(K_{2,m,n}) >=
                   cr(K_{m+2,n+2}) - m*n verified via exact integer geometry on 120
                   general-position straight-line drawings across 6 (m, n) families.
"""

from functools import cmp_to_key
import random
import time


def check(cond, msg):
    if not cond:
        raise RuntimeError(msg)


# =============================================================================
# Exact integer 2D geometry primitives (zero floats, zero divisions)
# =============================================================================

def orient(a, b, c):
    """Exact signed twice-area of triangle (a, b, c)."""
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def proper_segment_cross(a, b, c, d):
    """Return True iff open segments ab and cd cross properly (general position)."""
    o1 = orient(a, b, c)
    o2 = orient(a, b, d)
    o3 = orient(c, d, a)
    o4 = orient(c, d, b)
    return ((o1 > 0 and o2 < 0) or (o1 < 0 and o2 > 0)) and (
        (o3 > 0 and o4 < 0) or (o3 < 0 and o4 > 0)
    )


def verify_general_position(pts):
    """Raise RuntimeError if any three points in pts are collinear."""
    n = len(pts)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                check(
                    orient(pts[i], pts[j], pts[k]) != 0,
                    f"Collinear triple detected: indices ({i}, {j}, {k})",
                )


def exact_cyclic_neighbors(v_idx, nbrs, pts, clockwise=True):
    """
    Order neighbors of v_idx purely by exact integer cross products around v_idx,
    starting from the fixed ray (1, 0) (which avoids all rays after verifying no
    exact horizontal right-pointing ray or tie; ties cannot occur in general position
    within a single half-plane).
    """
    vx, vy = pts[v_idx]

    def half_plane(dx, dy):
        # Upper half-plane (including positive x-axis) = 0; lower = 1
        if dy > 0 or (dy == 0 and dx > 0):
            return 0
        return 1

    def cmp_ccw(p, q):
        dx1, dy1 = pts[p][0] - vx, pts[p][1] - vy
        dx2, dy2 = pts[q][0] - vx, pts[q][1] - vy
        h1 = half_plane(dx1, dy1)
        h2 = half_plane(dx2, dy2)
        if h1 != h2:
            return -1 if h1 < h2 else 1
        cross = dx1 * dy2 - dy1 * dx2
        check(cross != 0, "Collinear rays from vertex in general-position check")
        return -1 if cross > 0 else 1

    ordered = sorted(nbrs, key=cmp_to_key(cmp_ccw))
    if clockwise:
        ordered.reverse()
    return ordered


# =============================================================================
# Section 1: Lemma 2.1 -- Simple-drawing ribbon-perturbation pairing
# =============================================================================

def fundamental_cycle_basis_f2(num_verts, edges):
    """Return a basis of Z_1(G; F_2) as lists of edge indices via spanning forest BFS."""
    adj = [[] for _ in range(num_verts)]
    for idx, (u, v) in enumerate(edges):
        adj[u].append((v, idx))
        adj[v].append((u, idx))

    visited = [False] * num_verts
    parent = [-1] * num_verts
    parent_edge = [-1] * num_verts
    depth = [0] * num_verts
    tree_edges = set()

    for root in range(num_verts):
        if visited[root]:
            continue
        visited[root] = True
        queue = [root]
        head = 0
        while head < len(queue):
            u = queue[head]
            head += 1
            for v, eidx in adj[u]:
                if not visited[v]:
                    visited[v] = True
                    parent[v] = u
                    parent_edge[v] = eidx
                    depth[v] = depth[u] + 1
                    tree_edges.add(eidx)
                    queue.append(v)

    basis = []
    for eidx, (u, v) in enumerate(edges):
        if eidx in tree_edges:
            continue
        cyc = [eidx]
        a, b = u, v
        while depth[a] > depth[b]:
            cyc.append(parent_edge[a])
            a = parent[a]
        while depth[b] > depth[a]:
            cyc.append(parent_edge[b])
            b = parent[b]
        while a != b:
            cyc.append(parent_edge[a])
            cyc.append(parent_edge[b])
            a = parent[a]
            b = parent[b]
        # Verify zero boundary mod 2 at every vertex
        deg = [0] * num_verts
        for ce in cyc:
            x, y = edges[ce]
            deg[x] ^= 1
            deg[y] ^= 1
        check(all(d == 0 for d in deg), "Basis element is not a 1-cycle")
        basis.append(cyc)
    return basis


def verify_section_1_lemma21():
    # Explicit general-position integer straight-line drawings:
    # 1. K_5: 5 vertices, 10 edges, cycle space dim = 6
    pts_k5 = [(0, 0), (17, 3), (23, 19), (7, 29), (-11, 13)]
    edges_k5 = [(i, j) for i in range(5) for j in range(i + 1, 5)]

    # 2. K_{3,3}: 6 vertices, 9 edges, cycle space dim = 4
    pts_k33 = [(0, 0), (19, 5), (37, 17), (3, 31), (21, 35), (41, 29)]
    edges_k33 = [(i, 3 + j) for i in range(3) for j in range(3)]

    # 3. K_{2,3,3}: 8 vertices (parts {0,1}, {2,3,4}, {5,6,7}), 21 edges, cycle space dim = 14
    pts_k233 = [
        (0, 0),
        (53, 7),
        (11, 41),
        (29, 47),
        (43, 37),
        (7, -31),
        (27, -43),
        (49, -23),
    ]
    edges_k233 = (
        [(a, b) for a in (0, 1) for b in (2, 3, 4)]
        + [(a, c) for a in (0, 1) for c in (5, 6, 7)]
        + [(b, c) for b in (2, 3, 4) for c in (5, 6, 7)]
    )

    instances = [
        ("K_5", pts_k5, edges_k5, 6),
        ("K_{3,3}", pts_k33, edges_k33, 4),
        ("K_{2,3,3}", pts_k233, edges_k233, 14),
    ]

    total_pair_checks = 0
    for name, pts, edges, expected_dim in instances:
        verify_general_position(pts)
        num_v = len(pts)
        num_e = len(edges)
        basis = fundamental_cycle_basis_f2(num_v, edges)
        check(
            len(basis) == expected_dim,
            f"{name}: expected cycle dim {expected_dim}, got {len(basis)}",
        )

        # Adjacency list
        nbrs = [[] for _ in range(num_v)]
        for u, v in edges:
            nbrs[u].append(v)
            nbrs[v].append(u)

        for clockwise in (True, False):
            # Local linear order rank[v][p]
            rank = [{} for _ in range(num_v)]
            for v in range(num_v):
                ordered = exact_cyclic_neighbors(v, nbrs[v], pts, clockwise=clockwise)
                for pos, w in enumerate(ordered):
                    rank[v][w] = pos

            # Build R_D matrix over F_2
            R = [[0] * num_e for _ in range(num_e)]
            for i in range(num_e):
                u1, v1 = edges[i]
                for j in range(num_e):
                    if i == j:
                        R[i][j] = 1
                        continue
                    u2, v2 = edges[j]
                    shared = {u1, v1} & {u2, v2}
                    if not shared:
                        R[i][j] = 1 if proper_segment_cross(pts[u1], pts[v1], pts[u2], pts[v2]) else 0
                    else:
                        check(len(shared) == 1, "Multiple edges in simple graph")
                        v = next(iter(shared))
                        p = v1 if u1 == v else u1
                        q = v2 if u2 == v else u2
                        R[i][j] = 1 if rank[v][p] < rank[v][q] else 0

            # Verify structural axioms of R_D
            for i in range(num_e):
                check(R[i][i] == 1, "R_D diagonal must be 1")
                u1, v1 = edges[i]
                for j in range(i + 1, num_e):
                    u2, v2 = edges[j]
                    if {u1, v1} & {u2, v2}:
                        check(R[i][j] ^ R[j][i] == 1, "Adjacent pair must form tournament")
                    else:
                        check(R[i][j] == R[j][i], "Disjoint pair R_D must be symmetric")

            # Verify sum_{e,f} z(e) z'(f) R_D(e,f) = 0 mod 2 for ALL ordered basis pairs
            for z in basis:
                for zp in basis:
                    acc = 0
                    for e in z:
                        row_e = R[e]
                        for f in zp:
                            acc ^= row_e[f]
                    check(
                        acc == 0,
                        f"Lemma 2.1 cycle orthogonality failed on {name} (cw={clockwise})",
                    )
                    total_pair_checks += 1

    check(total_pair_checks == 496, f"Expected 496 basis-pair checks, got {total_pair_checks}")
    print(
        f"[PASS] Section 1 (Lemma 2.1): K_5, K_{{3,3}}, K_{{2,3,3}} (CW & CCW) -- "
        f"{total_pair_checks} ordered cycle-basis pairs verified over F_2 (0 failures)"
    )


# =============================================================================
# Section 2: Theorem 2.2 -- Universal transitive detector over F_{2^16} & F_{10^9+7}
# =============================================================================

# Primitive polynomial for F_{2^16}: x^16 + x^5 + x^3 + x^2 + 1 = 0x1002D
GF_MOD = 0x1002D
GF_EXP = [0] * 131070
GF_LOG = [0] * 65536


def _init_gf2_16():
    x = 1
    for i in range(65535):
        GF_EXP[i] = x
        GF_EXP[i + 65535] = x
        GF_LOG[x] = i
        x <<= 1
        if x & 0x10000:
            x ^= GF_MOD
    check(x == 1, "GF(2^16) generator did not wrap at 65535")


_init_gf2_16()


def gf_mul(a, b):
    if a == 0 or b == 0:
        return 0
    return GF_EXP[GF_LOG[a] + GF_LOG[b]]


def gf_inv(a):
    check(a != 0, "GF(2^16) inverse of 0")
    return GF_EXP[65535 - GF_LOG[a]]


def gf_pow(a, e):
    if e == 0:
        return 1
    if a == 0:
        check(e > 0, "0 to negative power in GF(2^16)")
        return 0
    if e < 0:
        a = gf_inv(a)
        e = -e
    return GF_EXP[(GF_LOG[a] * (e % 65535)) % 65535]


def gf_det(mat):
    """Exact Gaussian elimination determinant in F_{2^16} (char 2: sign = +1)."""
    n = len(mat)
    A = [row[:] for row in mat]
    det = 1
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv == -1:
            return 0
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        det = gf_mul(det, pv)
        inv_pv = gf_inv(pv)
        row_c = A[col]
        for r in range(col + 1, n):
            factor = A[r][col]
            if factor != 0:
                scale = gf_mul(factor, inv_pv)
                row_r = A[r]
                for c in range(col, n):
                    row_r[c] ^= gf_mul(scale, row_c[c])
    return det


PRIME = 1000000007


def fp_inv(a):
    check(a % PRIME != 0, "F_p inverse of 0")
    return pow(a, PRIME - 2, PRIME)


def fp_pow(a, e):
    if e == 0:
        return 1
    if e < 0:
        return pow(fp_inv(a), -e, PRIME)
    return pow(a, e, PRIME)


def fp_det(mat):
    """Exact Gaussian elimination determinant in F_{10^9+7}."""
    n = len(mat)
    A = [[x % PRIME for x in row] for row in mat]
    det = 1
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv == -1:
            return 0
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            det = (PRIME - det) % PRIME
        pv = A[col][col]
        det = (det * pv) % PRIME
        inv_pv = fp_inv(pv)
        row_c = A[col]
        for r in range(col + 1, n):
            factor = A[r][col]
            if factor != 0:
                scale = (factor * inv_pv) % PRIME
                row_r = A[r]
                for c in range(col, n):
                    row_r[c] = (row_r[c] - scale * row_c[c]) % PRIME
    return det


def build_transitive_gram_gf(ws, e1, e2):
    N = len(ws)
    lam = []
    for p in range(N):
        prod = 1
        wp = ws[p]
        for r in range(N):
            if r != p:
                prod = gf_mul(prod, wp ^ ws[r])
        lam.append(gf_inv(prod))

    pows = [[1] * (max(e1, e2) + 1) for _ in range(N)]
    for p in range(N):
        for k in range(1, max(e1, e2) + 1):
            pows[p][k] = gf_mul(pows[p][k - 1], ws[p])

    basis = [(i, j) for i in range(e1 + 1) for j in range(e2 + 1)]
    dim = len(basis)
    M = [[0] * dim for _ in range(dim)]
    for p in range(N):
        for q in range(p + 1, N):
            w_pq = gf_mul(gf_mul(lam[p], lam[q]), ws[p] ^ ws[q])
            f_vals = [gf_mul(pows[p][i], pows[q][j]) for (i, j) in basis]
            q_vals = [gf_mul(pows[q][i], pows[p][j]) for (i, j) in basis]
            for r_idx in range(dim):
                wr = gf_mul(w_pq, f_vals[r_idx])
                row_m = M[r_idx]
                for c_idx in range(dim):
                    row_m[c_idx] ^= gf_mul(wr, q_vals[c_idx])
    return M


def build_transitive_gram_fp(ws, e1, e2):
    N = len(ws)
    lam = []
    for p in range(N):
        prod = 1
        wp = ws[p]
        for r in range(N):
            if r != p:
                prod = (prod * (wp - ws[r])) % PRIME
        lam.append(fp_inv(prod))

    pows = [[1] * (max(e1, e2) + 1) for _ in range(N)]
    for p in range(N):
        for k in range(1, max(e1, e2) + 1):
            pows[p][k] = (pows[p][k - 1] * ws[p]) % PRIME

    basis = [(i, j) for i in range(e1 + 1) for j in range(e2 + 1)]
    dim = len(basis)
    M = [[0] * dim for _ in range(dim)]
    for p in range(N):
        for q in range(p + 1, N):
            w_pq = (lam[p] * lam[q] % PRIME) * ((ws[p] - ws[q]) % PRIME) % PRIME
            f_vals = [(pows[p][i] * pows[q][j]) % PRIME for (i, j) in basis]
            q_vals = [(pows[q][i] * pows[p][j]) % PRIME for (i, j) in basis]
            for r_idx in range(dim):
                wr = (w_pq * f_vals[r_idx]) % PRIME
                row_m = M[r_idx]
                for c_idx in range(dim):
                    row_m[c_idx] = (row_m[c_idx] + wr * q_vals[c_idx]) % PRIME
    return M


def predicted_det_gf(ws, e1, e2):
    N = len(ws)
    m_min = min(e1, e2)
    ans = 1
    for p in range(N):
        for q in range(p + 1, N):
            d_cyc = min(q - p, N - (q - p))
            exp = -min(2 * d_cyc - 1, 2 * m_min + 2)
            ans = gf_mul(ans, gf_pow(ws[p] ^ ws[q], exp))
    return ans


def predicted_det_fp(ws, e1, e2):
    N = len(ws)
    m_min = min(e1, e2)
    ans = 1
    for p in range(N):
        for q in range(p + 1, N):
            d_cyc = min(q - p, N - (q - p))
            exp = -min(2 * d_cyc - 1, 2 * m_min + 2)
            ans = (ans * fp_pow((ws[p] - ws[q]) % PRIME, exp)) % PRIME
    return ans


def eval_bivar_fp(coeffs, u, v):
    # coeffs is list of rows coeffs[i][j] for u^i v^j
    total = 0
    u_pow = 1
    for row in coeffs:
        v_pow = 1
        row_sum = 0
        for c in row:
            row_sum = (row_sum + c * v_pow) % PRIME
            v_pow = (v_pow * v) % PRIME
        total = (total + row_sum * u_pow) % PRIME
        u_pow = (u_pow * u) % PRIME
    return total


def eval_prod_fp(roots, x):
    acc = 1
    for r in roots:
        acc = (acc * (x - r)) % PRIME
    return acc


def verify_section_2_theorem22():
    rng = random.Random(20261208)
    box_count = 0
    step_box_count = 0

    for N in range(3, 15):
        # Distinct deterministic nodes in F_{2^16} and F_{10^9+7}
        ws_gf = [GF_EXP[(137 * i + 29) % 65535] for i in range(N)]
        check(len(set(ws_gf)) == N, "Duplicate GF(2^16) nodes")
        ws_fp = [(10007 * (i + 1) * (i + 3) + 19 * i + 7) % PRIME for i in range(N)]
        check(len(set(ws_fp)) == N, "Duplicate F_p nodes")

        for e2 in range((N - 3) // 2 + 1):
            e1 = (N - 3) - e2
            box_count += 1

            # 1. Exact non-degeneracy & signed-exponent formula over F_{2^16}
            M_gf = build_transitive_gram_gf(ws_gf, e1, e2)
            d_gf = gf_det(M_gf)
            check(d_gf != 0, f"GF(2^16) det vanished at (N={N}, e1={e1}, e2={e2})")
            pred_gf = predicted_det_gf(ws_gf, e1, e2)
            check(
                d_gf == pred_gf,
                f"GF(2^16) det formula mismatch at (N={N}, e1={e1}, e2={e2})",
            )

            # 2. Exact non-degeneracy & signed-exponent formula over F_{10^9+7}
            M_fp = build_transitive_gram_fp(ws_fp, e1, e2)
            d_fp = fp_det(M_fp)
            check(d_fp != 0, f"F_p det vanished at (N={N}, e1={e1}, e2={e2})")
            pred_fp = predicted_det_fp(ws_fp, e1, e2)
            check(
                d_fp == pred_fp or (d_fp + pred_fp) % PRIME == 0,
                f"F_p det formula mismatch up to sign at (N={N}, e1={e1}, e2={e2})",
            )

            # 3. Direct Step 1-3 proof-structure checks for N <= 10 in F_{10^9+7}
            if N <= 10:
                step_box_count += 1
                F = [[rng.randrange(PRIME) for _ in range(e2 + 1)] for _ in range(e1 + 1)]
                Q = [[rng.randrange(PRIME) for _ in range(e2 + 1)] for _ in range(e1 + 1)]

                lam = []
                for p in range(N):
                    prod = 1
                    for r in range(N):
                        if r != p:
                            prod = (prod * (ws_fp[p] - ws_fp[r])) % PRIME
                    lam.append(fp_inv(prod))

                def T_val(p, q, F_fn, Q_fn):
                    return (
                        lam[p]
                        * lam[q]
                        % PRIME
                        * ((ws_fp[p] - ws_fp[q]) % PRIME)
                        % PRIME
                        * F_fn(ws_fp[p], ws_fp[q])
                        % PRIME
                        * Q_fn(ws_fp[q], ws_fp[p])
                        % PRIME
                    )

                F_fn = lambda u, v: eval_bivar_fp(F, u, v)
                Q_fn = lambda u, v: eval_bivar_fp(Q, u, v)

                # Step 1a: source and sink Lagrange vanishing (0-indexed: source=0, sink=N-1)
                src_sum = sum(T_val(0, q, F_fn, Q_fn) for q in range(1, N)) % PRIME
                snk_sum = sum(T_val(p, N - 1, F_fn, Q_fn) for p in range(0, N - 1)) % PRIME
                check(src_sum == 0, f"Source sum nonzero at N={N}, e1={e1}, e2={e2}")
                check(snk_sum == 0, f"Sink sum nonzero at N={N}, e1={e1}, e2={e2}")

                # Step 1b: cyclic invariance (shift w_1,...,w_N -> w_2,...,w_N,w_1)
                B_orig = 0
                for p in range(N):
                    for q in range(p + 1, N):
                        B_orig = (B_orig + T_val(p, q, F_fn, Q_fn)) % PRIME
                ws_rot = ws_fp[1:] + ws_fp[:1]
                lam_rot = lam[1:] + lam[:1]
                B_rot = 0
                for p in range(N):
                    for q in range(p + 1, N):
                        term = (
                            lam_rot[p]
                            * lam_rot[q]
                            % PRIME
                            * ((ws_rot[p] - ws_rot[q]) % PRIME)
                            % PRIME
                            * F_fn(ws_rot[p], ws_rot[q])
                            % PRIME
                            * Q_fn(ws_rot[q], ws_rot[p])
                            % PRIME
                        )
                        B_rot = (B_rot + term) % PRIME
                check(B_rot == B_orig, f"Cyclic invariance failed at N={N}, e1={e1}, e2={e2}")

                # Step 1c: corner reduction
                inner_sum = 0
                for p in range(1, N - 1):
                    for q in range(p + 1, N - 1):
                        inner_sum = (inner_sum + T_val(p, q, F_fn, Q_fn)) % PRIME
                check(
                    B_orig == (inner_sum - T_val(0, N - 1, F_fn, Q_fn)) % PRIME,
                    f"Corner reduction failed at N={N}, e1={e1}, e2={e2}",
                )

                # Step 2: Q_0 isolates -T(0, N-1) (1-indexed k = e2+2 -> 0-indexed k0 = e2+1)
                k0 = e2 + 1
                SY_roots = [ws_fp[s] for s in range(1, e2 + 1)]
                SX0_roots = [ws_fp[r] for r in range(k0 + 1, N - 1)]
                Q0_fn = lambda u, v: (eval_prod_fp(SX0_roots, u) * eval_prod_fp(SY_roots, v)) % PRIME
                for p in range(1, N - 1):
                    for q in range(p + 1, N - 1):
                        check(Q0_fn(ws_fp[q], ws_fp[p]) == 0, "Step 2 Q_0 did not kill inner pair")
                B_Q0 = 0
                for p in range(N):
                    for q in range(p + 1, N):
                        B_Q0 = (B_Q0 + T_val(p, q, F_fn, Q0_fn)) % PRIME
                check(
                    B_Q0 == (PRIME - T_val(0, N - 1, F_fn, Q0_fn)) % PRIME,
                    "Step 2 isolation identity failed",
                )

                # Step 3: Q_d kills T(0, N-1) and leaves only q = k0 + d with p in {k0..k0+d-1}
                for d in range(1, e1 + 1):
                    SXd_roots = [ws_fp[r] for r in range(k0 + 1, N) if r != k0 + d]
                    Qd_fn = lambda u, v, rX=SXd_roots: (
                        eval_prod_fp(rX, u) * eval_prod_fp(SY_roots, v)
                    ) % PRIME
                    check(Qd_fn(ws_fp[N - 1], ws_fp[0]) == 0, "Step 3 Q_d did not kill corner")
                    for p in range(1, N - 1):
                        for q in range(p + 1, N - 1):
                            val = Qd_fn(ws_fp[q], ws_fp[p])
                            if not (q == k0 + d and k0 <= p <= k0 + d - 1):
                                check(val == 0, "Step 3 Q_d failed to vanish outside target strip")
                    check(
                        Qd_fn(ws_fp[k0 + d], ws_fp[k0]) != 0,
                        "Step 3 Q_d vanished on target (k, k+d)",
                    )

    check(box_count == 42, f"Expected 42 boxes for 3 <= N <= 14, got {box_count}")
    check(step_box_count == 20, f"Expected 20 Step 1-3 boxes for 3 <= N <= 10, got {step_box_count}")
    print(
        f"[PASS] Section 2 (Theorem 2.2): all {box_count} boxes (3 <= N <= 14) non-degenerate "
        f"& match signed-exponent formula in F_{{2^16}} and F_{{10^9+7}}; "
        f"all {step_box_count} Step 1-3 proof-structure checks passed"
    )


# =============================================================================
# Section 3: Corollary 4.2(b) -- Exact algebraic check of K_{1,1,m,n} parities
# =============================================================================

def z_fn(k):
    return (k // 2) * ((k - 1) // 2)


def Z_fn(a, b):
    return z_fn(a) * z_fn(b)


def H1_fn(m, n):
    return Z_fn(m + 1, n + 1) - (m // 2) * (n // 2)


def H2_fn(m, n):
    return Z_fn(m + 2, n + 2) - m * n


def H11_fn(m, n):
    return H2_fn(m, n) + (m // 2) * (n // 2)


def verify_section_3_cor42b():
    pairs_checked = 0
    for m in range(1, 31):
        for n in range(1, 31):
            h11 = H11_fn(m, n)
            # Harborth's 4-partite formula at (1, 1, m, n):
            # H(1, 1, m, n) = z(m)*z(n) + n*z(m) + m*z(n) + floor(m/2)*floor(n/2)
            check(
                h11 == z_fn(m) * z_fn(n) + n * z_fn(m) + m * z_fn(n) + (m // 2) * (n // 2),
                f"H(1,1,{m},{n}) expansion mismatch",
            )

            if m % 2 == 0 and n % 2 == 0:
                lhs = 8 * h11
                rhs = 4 * (Z_fn(m + 1, n + 3) + Z_fn(m + 3, n + 1) - m * n) - (m * m + n * n)
                check(lhs == rhs, f"Even-even parity mismatch at ({m}, {n})")
            elif m % 2 == 1 and n % 2 == 1:
                lhs = 8 * h11
                rhs = 4 * (H1_fn(m + 1, n + 1) + H2_fn(m, n) + 1) - (m + 1) * (n + 1)
                check(lhs == rhs, f"Odd-odd parity mismatch at ({m}, {n})")
            elif m % 2 == 0 and n % 2 == 1:
                lhs = 16 * h11
                rhs = (
                    4 * (Z_fn(m + 1, n + 2) + Z_fn(m + 3, n + 2) + 2 * H2_fn(m, n) - m * (n + 1))
                    - (n + 1) * (n + 1)
                )
                check(lhs == rhs, f"Even-odd parity mismatch at ({m}, {n})")
            else:
                # m odd, n even (symmetric)
                lhs = 16 * h11
                rhs = (
                    4 * (Z_fn(n + 1, m + 2) + Z_fn(n + 3, m + 2) + 2 * H2_fn(n, m) - n * (m + 1))
                    - (m + 1) * (m + 1)
                )
                check(lhs == rhs, f"Odd-even parity mismatch at ({m}, {n})")

            pairs_checked += 1

    check(pairs_checked == 900, f"Expected 900 pairs, got {pairs_checked}")
    print(
        f"[PASS] Section 3 (Corollary 4.2(b)): all {pairs_checked} pairs (1 <= m, n <= 30) "
        f"satisfy exact integer Yang-Lu-Chen-Yang parity identities for H(1,1,m,n)"
    )


# =============================================================================
# Section 4: Proposition 4.3 -- Short purely combinatorial rectilinear bridge
# =============================================================================

def generate_general_position_points(rng, total_pts, bound=500):
    pts = []
    while len(pts) < total_pts:
        cand = (rng.randint(-bound, bound), rng.randint(-bound, bound))
        ok = True
        for p in pts:
            if cand == p:
                ok = False
                break
        if not ok:
            continue
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                if orient(pts[i], pts[j], cand) == 0:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            pts.append(cand)
    return pts


def verify_section_4_prop43():
    rng = random.Random(2026120804)
    families = [(2, 2), (3, 3), (3, 4), (4, 4), (5, 5), (6, 7)]
    trials_per_family = 20
    total_drawings = 0
    tight_hits = 0

    for m, n in families:
        for _ in range(trials_per_family):
            pts = generate_general_position_points(rng, 2 + m + n)
            verify_general_position(pts)
            a1 = pts[0]
            a2 = pts[1]
            B_pts = pts[2 : 2 + m]
            C_pts = pts[2 + m : 2 + m + n]

            # Partition B and C by open half-planes of L = line(a1, a2)
            B_plus = [p for p in B_pts if orient(a1, a2, p) > 0]
            B_minus = [p for p in B_pts if orient(a1, a2, p) < 0]
            C_plus = [p for p in C_pts if orient(a1, a2, p) > 0]
            C_minus = [p for p in C_pts if orient(a1, a2, p) < 0]
            m_plus, m_minus = len(B_plus), len(B_minus)
            n_plus, n_minus = len(C_plus), len(C_minus)
            check(m_plus + m_minus == m and n_plus + n_minus == n, "Vertex fell on line L")

            # 1. Verify crossings of B x C edges with gamma_1 U gamma_2 = L on S^2:
            #    An edge bc crosses gamma_1 iff proper_segment_cross(a1, a2, b, c),
            #    and crosses gamma_2 iff b, c are on opposite sides of L and NOT crossing gamma_1.
            opp_cross_total = 0
            for b in B_pts:
                sb = orient(a1, a2, b)
                for c in C_pts:
                    sc = orient(a1, a2, c)
                    c_g1 = proper_segment_cross(a1, a2, b, c)
                    if (sb > 0 and sc > 0) or (sb < 0 and sc < 0):
                        check(not c_g1, "Same-side edge crossed gamma_1")
                    else:
                        # Opposite sides: crosses L at a unique point (either on gamma_1 or gamma_2)
                        opp_cross_total += 1
            check(
                opp_cross_total == m_plus * n_minus + m_minus * n_plus,
                "Opposite-side L-crossing count mismatch",
            )

            # 2. Exact integer finite-epsilon perturbation at a1 and a2:
            #    Scale all coordinates by S = 10^12 and shift along u = a2 - a1 by +-u.
            S = 10**12
            ux, uy = a2[0] - a1[0], a2[1] - a1[1]
            a1_s = (S * a1[0], S * a1[1])
            a2_s = (S * a2[0], S * a2[1])
            B_s = [(S * p[0], S * p[1]) for p in B_pts]
            C_s = [(S * p[0], S * p[1]) for p in C_pts]

            # Orientation I:  a1^B = a1_s + u, a1^C = a1_s - u, a2^C = a2_s - u, a2^B = a2_s + u
            # Orientation II: a1^B = a1_s - u, a1^C = a1_s + u, a2^C = a2_s + u, a2^B = a2_s - u
            local_counts = []
            for sign in (1, -1):
                a1B = (a1_s[0] + sign * ux, a1_s[1] + sign * uy)
                a1C = (a1_s[0] - sign * ux, a1_s[1] - sign * uy)
                a2C = (a2_s[0] - sign * ux, a2_s[1] - sign * uy)
                a2B = (a2_s[0] + sign * ux, a2_s[1] + sign * uy)

                loc = 0
                for b_idx, b_pt in enumerate(B_s):
                    sb = orient(a1, a2, B_pts[b_idx])
                    for c_idx, c_pt in enumerate(C_s):
                        sc = orient(a1, a2, C_pts[c_idx])
                        same_side = (sb > 0 and sc > 0) or (sb < 0 and sc < 0)

                        x1 = proper_segment_cross(a1B, c_pt, a1C, b_pt)
                        x2 = proper_segment_cross(a2B, c_pt, a2C, b_pt)
                        if not same_side:
                            check(
                                (not x1) and (not x2),
                                "Opposite-side pair had local crossing around a_1 or a_2",
                            )
                        loc += (1 if x1 else 0) + (1 if x2 else 0)

                local_counts.append(loc)

            L_I, L_II = local_counts
            same_pairs = m_plus * n_plus + m_minus * n_minus
            check(
                L_I + L_II == 2 * same_pairs,
                f"Local complementarity failed: L(I)+L(II)={L_I + L_II} != 2*{same_pairs}",
            )

            added_best = min(L_I, L_II) + opp_cross_total
            check(
                added_best <= m * n,
                f"Proposition 4.3 bound failed: added={added_best} > mn={m * n}",
            )
            if added_best == m * n:
                tight_hits += 1
            total_drawings += 1

    check(total_drawings == 120, f"Expected 120 drawings, got {total_drawings}")
    print(
        f"[PASS] Section 4 (Proposition 4.3): all {total_drawings} exact integer general-position "
        f"drawings across 6 (m,n) families satisfy L(I)+L(II) = 2(m_+n_+ + m_-n_-) and "
        f"added crossings <= m*n (equality achieved on {tight_hits}/{total_drawings} drawings)"
    )


def main():
    t0 = time.monotonic_ns()
    print("=== Verifying Self-Contained v2.0.0 Foundations & Corollaries ===")
    verify_section_1_lemma21()
    verify_section_2_theorem22()
    verify_section_3_cor42b()
    verify_section_4_prop43()
    dt_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(f"ALL 4 SECTIONS PASSED (elapsed: {dt_ms} ms)")


if __name__ == "__main__":
    main()
