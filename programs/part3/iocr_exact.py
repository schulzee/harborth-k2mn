"""Referee 2 -- exact independent odd crossing number of small complete multipartite graphs.

Model (Tutte / Levow / Hanani-Tutte theory).  Let D0 be one drawing of G and r0 in F_2^{P} its vector of crossing
parities, P = unordered pairs of independent edges.  The parity vectors of ALL drawings of G in the plane are exactly
the coset  r0 + Im(delta),  delta: F_2^{(e,v): v not in e} -> F_2^P,
      delta(x)_{ {e,f} } = x_{e,f1} + x_{e,f2} + x_{f,e1} + x_{f,e2}        (f = f1 f2, e = e1 e2)
('edge e is pulled over vertex v' flips the parity of e with every edge at v).  Hence
      iocr(G) = min { weight(y) : y in r0 + Im(delta) }.
The decision problem 'weight <= k' is given to a SAT solver (kissat / cadical binaries, DIMACS file kept).

Reductions that keep exactness:
  * gauge: a set of columns of delta that is a basis of the column space is found by Gaussian elimination over F_2;
    the other variables x_{e,v} are fixed to 0 (the coset is unchanged).
  * implied constraints (optional, each is a true statement about every vector of the coset, because the restriction
    of a drawing of G to a subgraph is a drawing of the subgraph):
      - every K_{3,3} subgraph has >= 1 odd independent pair   (iocr(K_{3,3}) = 1; re-proved by this program: 0,3,3)
      - every sub-copy obtained by deletion of one vertex has >= (value computed before by this program) odd pairs.
    Runs with implied constraints are marked; runs without them are 'plain'.
Usage: iocr_exact.py l,m,n (k|exact) [--k33] [--sub] [--sym] [--solver kissat|cadical] [--time SEC] [--proof]
Result SAT  => iocr <= k (a parity vector is printed and verified to be in the coset)
Result UNSAT => iocr >= k+1.
"""
import sys, os, itertools, subprocess, json, time
from fractions import Fraction as Fr
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

HERE = os.path.dirname(os.path.abspath(__file__))
KNOWN = os.path.join(HERE, "iocr_known.json")


def graph(sizes):
    cls = []
    for i, s in enumerate(sizes): cls += [i] * s
    V = len(cls)
    edges = [(i, j) for i in range(V) for j in range(i + 1, V) if cls[i] != cls[j]]
    return cls, V, edges


def three_line_points(sizes):
    """points on up to 3 lines through 0 (for 2 classes: 2 lines); exact rationals"""
    dirs = [(1, 0), (0, 1), (-1, -1)]
    pts = []
    for i, ni in enumerate(sizes):
        a, b = (ni + 1) // 2, ni // 2; dx, dy = dirs[i]
        for k in range(1, a + 1):
            r = Fr(k, a + 1); pts.append((r * dx, r * dy))
        for k in range(b):
            r = Fr(3 + k); pts.append((-r * dx, -r * dy))
    return pts


def orient(p, q, r):
    v = (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    assert v != 0
    return v > 0


def base_vector(sizes, edges):
    pts = three_line_points(sizes)
    pairs = []; r0 = []
    for a in range(len(edges)):
        for b in range(a + 1, len(edges)):
            e, f = edges[a], edges[b]
            if set(e) & set(f): continue
            x = (orient(pts[e[0]], pts[e[1]], pts[f[0]]) != orient(pts[e[0]], pts[e[1]], pts[f[1]])) and \
                (orient(pts[f[0]], pts[f[1]], pts[e[0]]) != orient(pts[f[0]], pts[f[1]], pts[e[1]]))
            pairs.append((a, b)); r0.append(int(x))
    return pairs, r0


def gauge(V, edges, pairs):
    """returns the list of free variables (e,v) forming a column basis of delta, and all columns as bitmasks"""
    pidx = {p: i for i, p in enumerate(pairs)}
    at = {v: [i for i, e in enumerate(edges) if v in e] for v in range(V)}
    cols = {}
    for a, e in enumerate(edges):
        for v in range(V):
            if v in e: continue
            mask = 0
            for b in at[v]:
                f = edges[b]
                if set(e) & set(f): continue
                mask |= 1 << pidx[(min(a, b), max(a, b))]
            cols[(a, v)] = mask
    basis = {}   # pivot bit -> reduced vector
    free = []
    for key, mask in cols.items():
        m = mask
        while m:
            hb = m.bit_length() - 1
            if hb in basis: m ^= basis[hb]
            else:
                basis[hb] = m; free.append(key); break
    return free, cols, basis


def in_coset(y, r0, basis):
    m = 0
    for i, (a, b) in enumerate(zip(y, r0)):
        if a != b: m |= 1 << i
    while m:
        hb = m.bit_length() - 1
        if hb not in basis: return False
        m ^= basis[hb]
    return True


def k33_copies(cls, V):
    out = set()
    for X in itertools.combinations(range(V), 3):
        cx = {cls[v] for v in X}
        rest = [v for v in range(V) if cls[v] not in cx and v > X[0]]
        for Y in itertools.combinations(rest, 3):
            out.add((X, Y))
    return sorted(out)


def load_known():
    if os.path.exists(KNOWN):
        return {tuple(json.loads(k)): v for k, v in json.load(open(KNOWN)).items()}
    return {}


def save_known(sizes, val):
    d = load_known(); d[tuple(sorted(sizes))] = val
    json.dump({json.dumps(list(k)): v for k, v in sorted(d.items())}, open(KNOWN, "w"), indent=0)


def build(sizes, k, use_k33, use_sub, use_sym=False):
    cls, V, edges = graph(sizes)
    pairs, r0 = base_vector(sizes, edges)
    free, cols, basis = gauge(V, edges, pairs)
    freeset = set(free)
    pool = IDPool(); clauses = []
    yv = [pool.id(('y', i)) for i in range(len(pairs))]
    for i, (a, b) in enumerate(pairs):
        e, f = edges[a], edges[b]
        lits = [yv[i]]
        for (ed, vs) in ((a, f), (b, e)):
            for v in vs:
                if (ed, v) in freeset: lits.append(pool.id(('x', ed, v)))
        rhs = r0[i]
        nl = len(lits)
        for signs in itertools.product([0, 1], repeat=nl):
            if sum(signs) % 2 != rhs:
                clauses.append([(-l if sg else l) for l, sg in zip(lits, signs)])
    info = dict(V=V, E=len(edges), pairs=len(pairs), weight_r0=sum(r0), xvars_all=len(cols), xvars_free=len(free))
    pidx = {p: i for i, p in enumerate(pairs)}
    def pairs_inside(vs):
        vs = set(vs)
        return [yv[i] for i, (a, b) in enumerate(pairs) if set(edges[a]) <= vs and set(edges[b]) <= vs]
    nk33 = 0
    if use_k33:
        for (X, Y) in k33_copies(cls, V):
            vs = set(X) | set(Y)
            # only the edges between X and Y
            lits = [yv[i] for i, (a, b) in enumerate(pairs)
                    if all(((ed[0] in X and ed[1] in Y) or (ed[0] in Y and ed[1] in X)) for ed in (edges[a], edges[b]))]
            assert len(lits) == 18
            clauses.append(lits); nk33 += 1
    info['k33_clauses'] = nk33
    subs = []
    if use_sub:
        known = load_known()
        for v in range(V):
            sz = list(sizes); sz[cls[v]] -= 1
            key = tuple(sorted(s for s in sz))
            key0 = tuple(sorted(s for s in sz if s > 0))
            h = known.get(key, known.get(key0))
            if h is None or h == 0: continue
            lits = pairs_inside(set(range(V)) - {v})
            enc = CardEnc.atleast(lits=lits, bound=h, vpool=pool, encoding=EncType.totalizer)
            clauses += enc.clauses; subs.append((v, h))
    info['sub_constraints'] = subs
    nsym = 0
    if use_sym:
        # Symmetry breaking (exact): the set {y in coset, weight <= k} is invariant under Aut(G) (the image of a
        # drawing under a relabelling of the vertices is a drawing).  If it is not empty, its lexicographically
        # smallest element y satisfies y <=_lex pi(y) for every automorphism pi.  We add this constraint for the
        # transpositions of two consecutive vertices of one class (and for nothing else).
        eidx = {e: i for i, e in enumerate(edges)}
        for v in range(V - 1):
            if cls[v] != cls[v + 1]: continue
            perm = list(range(V)); perm[v], perm[v + 1] = v + 1, v
            def pe(a):
                x, y_ = perm[edges[a][0]], perm[edges[a][1]]
                return eidx[(min(x, y_), max(x, y_))]
            img = []
            for i, (a, b) in enumerate(pairs):
                a2, b2 = pe(a), pe(b)
                img.append(pidx[(min(a2, b2), max(a2, b2))])
            prev = None   # literal 'prefix equal'; None = true
            for i in range(len(pairs)):
                j = img[i]
                if j == i: continue
                yi, zi = yv[i], yv[j]            # constraint  y <= z  where z_i = y_{img(i)}
                base = [] if prev is None else [-prev]
                clauses.append(base + [-yi, zi])
                e_new = pool.id(('lex', v, i))
                clauses.append(base + [-yi, -zi, e_new])
                clauses.append(base + [yi, zi, e_new])
                prev = e_new
            nsym += 1
    info['sym_transpositions'] = nsym
    enc = CardEnc.atmost(lits=yv, bound=k, vpool=pool, encoding=EncType.totalizer)
    clauses += enc.clauses
    return clauses, pool.top, yv, r0, basis, info


def run(sizes, k, use_k33=False, use_sub=False, solver="kissat", tlimit=1150, proof=False, tag="", use_sym=False):
    t0 = time.time()
    clauses, nv, yv, r0, basis, info = build(sizes, k, use_k33, use_sub, use_sym)
    name = "K_" + "_".join(map(str, sizes)) + "_le%d" % k + ("_k33" if use_k33 else "") + ("_sub" if use_sub else "") + ("_sym" if use_sym else "") + ("_" + solver if solver != "kissat" else "") + tag
    cnf = os.path.join(HERE, "cnf", name + ".cnf"); os.makedirs(os.path.dirname(cnf), exist_ok=True)
    with open(cnf, "w") as fh:
        fh.write("p cnf %d %d\n" % (nv, len(clauses)))
        for c in clauses: fh.write(" ".join(map(str, c)) + " 0\n")
    cmd = [solver, "-q", cnf] if solver == "kissat" else [solver, "-q", cnf]
    if solver == "kissat": cmd = ["kissat", "-q", "--time=%d" % tlimit, cnf]
    else: cmd = ["cadical", "-q", "-t", str(tlimit), cnf]
    if proof: cmd.append(cnf[:-4] + ".drat")
    p = subprocess.run(cmd, capture_output=True, text=True)
    out = p.stdout
    status = "UNKNOWN"
    if "s UNSATISFIABLE" in out: status = "UNSAT"
    elif "s SATISFIABLE" in out: status = "SAT"
    res = dict(sizes=sizes, k=k, status=status, solver=solver, k33=use_k33, sub=use_sub, sym=use_sym, vars=nv, clauses=len(clauses),
               seconds=round(time.time() - t0, 1), **info)
    if status == "SAT":
        model = set()
        for line in out.splitlines():
            if line.startswith("v "): model.update(int(t) for t in line[2:].split())
        y = [1 if v in model else 0 for v in yv]
        assert sum(y) <= k and in_coset(y, r0, basis), "model check failed"
        res['weight_found'] = sum(y); res['model_verified_in_coset'] = True
    print(json.dumps(res), flush=True)
    return status


if __name__ == "__main__":
    sizes = tuple(int(x) for x in sys.argv[1].split(','))
    args = sys.argv[2:]
    def opt(name, default=None):
        if name in args:
            i = args.index(name); return args[i + 1]
        return default
    solver = opt("--solver", "kissat"); tl = int(opt("--time", "1150"))
    k33 = "--k33" in args; sub = "--sub" in args; proof = "--proof" in args; sym = "--sym" in args
    if args[0] == "exact":
        # value H is the weight of the base drawing; prove '<= H-1' UNSAT
        cls, V, edges = graph(sizes); pairs, r0 = base_vector(sizes, edges); H = sum(r0)
        if H == 0:
            print(json.dumps(dict(sizes=sizes, iocr=0, note="base drawing has no odd independent pair"))); save_known(sizes, 0); sys.exit()
        st = run(sizes, H - 1, k33, sub, solver, tl, proof, use_sym=sym)
        if st == "UNSAT":
            save_known(sizes, H); print(json.dumps(dict(sizes=sizes, iocr=H)), flush=True)
        elif st == "SAT":
            print(json.dumps(dict(sizes=sizes, iocr_at_most=H - 1, ALERT="below the weight of the 3-line drawing")), flush=True)
    else:
        run(sizes, int(args[0]), k33, sub, solver, tl, proof, use_sym=sym)
