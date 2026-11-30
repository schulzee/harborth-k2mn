# Check programs

The original six checks use pure Python (3.9 or later; the recorded outputs were made with Python 3.12.12). No dependencies: the
arithmetic of the field GF(2^16), the linear algebra and the geometry with exact rational numbers are in
`common.py`.

The programs test the statements of the paper on examples. **They are not a part of the proof.** A test with
random field values can pass by chance when the tested identity is false; the probability is very small for
each test (the field has 65536 elements), and each test runs on many drawings. A result "full rank" or
"nonsingular" is exact: it proves the corresponding statement for that example.

Run each program in this directory, for example `python3 check_identities.py`. Exit status 0 means that all
checks passed. The numbering of lemmas is that of `paper/harborth_k2mn.pdf`.

| Program | What it checks | Recorded output | Time |
|---|---|---|---|
| `check_formulas.py` | Exact integer arithmetic. (1) `A(l,m,n)`, the closed forms of Theorems 1.1 and 1.2 and the parity table of Section 4 are equal for `l = 1, 2` and `m, n ≤ 60`. (2) The published formulas for `K_{1,3,n}`, `K_{2,3,n}`, `K_{1,4,n}`, `K_{2,4,n}`. (3) Two forms of the tripartite bound. (4) Section 7.4: the bounds of Ho and of Yang–Wang with Zarankiewicz's formula. (5) Section 7.3: the three substitutions for `K_{1,1,m,n}`, with the corrected value of `cr(K_{2,2r,2s+1})`. (6) Harborth's general bound, as printed in the survey of Clancy, Haythorpe and Newcombe, for 2, 3 and 4 classes. | `outputs/check_formulas.txt` | < 1 s |
| `check_upper_bound.py [LIMIT]` | The alternating 3-line drawing of `K_{l,m,n}` (`l = 1, 2`) with exact rational coordinates; the number of pairs of crossing edges is the value of Lemma 7.1 for all `m, n ≤ LIMIT`. Then the drawing of `K_{1,1,m,n}` of Section 7.3. The program stops with an error if three vertices are in a degenerate position; this did not occur. | `outputs/check_upper_bound.txt` (LIMIT = 12) | 15 s |
| `check_dimension.py` | Lemma 4.2. (a) The count of the monomials (the proof as a program), `m, n ≤ 30`. (b) The null space of the conditions as stated, over GF(2^16), `m, n ≤ 7`. | `outputs/check_dimension.txt` | 3 s |
| `check_detector.py` | Lemma 2.2 / Theorem A.1: the matrix of the bilinear form is nonsingular for all tournaments with `N = 3, 4, 5` and for the transitive and seven random tournaments with `N = 6, …, 10`. Remark A.7: an example with entries outside `F_2` for which the matrix is singular. | `outputs/check_detector.txt` | 1 s |
| `check_identities.py [quick\|long]` | For each graph and each of seven drawings (the optimal drawing; two random straight-line drawings; four drawings after 3, 10, 40, 200 random moves of an edge over a vertex, so that adjacent edges cross and pairs cross several times): the cycle identity of Lemma 2.1; `dim S` (Lemma 4.2); the rank of the evaluation of `S` on `T_D` is `dim S` (Lemma 5.1); the orthogonality of Lemma 6.1; and, for the first two drawings, the identity of Lemma 3.2 for the localization polynomial at each vertex of `B`, with the vanishing of every term that the proof of Lemma 5.1 says is zero. Default: 21 tripartite graphs and 4 bipartite graphs (the case `l = 0` of Remark 8.3). `long`: 6 more graphs, up to `K_{2,6,6}` and `K_{2,5,7}`. | `outputs/check_identities.txt` (`long`) | 10 s; `long` 2 min |
| `explore_l3.py` | Section 8: sample dimensions of the analogous spaces for `l = 3`, and of the symmetric variant for `l = 2`. A computation, not a proof. | `outputs/explore_l3.txt` | 1 s |

How to read `outputs/check_identities.txt`: each line is one graph; the pairs are (number of pairs of
independent edges that cross an odd number of times in the drawing, rank of the evaluation of `S` on these
pairs). The first pair of each line belongs to the optimal drawing; there the two numbers are equal to the
value of the theorem, so the bound is attained. In the other drawings the rank stays equal to `dim S`.

The drawings with moves of edges over vertices are given by their crossing parities only (the matrix `R` of
Lemma 2.1). Such a move changes the parity of the crossings of the edge with every edge at the vertex; each
matrix that is obtained in this way is the matrix of a drawing.

## Part of size three (version 1.2)

Run these commands from `programs/part3` with Python, a C compiler, and the
`cadical` and `kissat` executables on PATH. The recorded package versions
were NumPy 2.5.5, SciPy 1.18.1, galois 0.4.11 and python-sat 1.9.dev25.

```sh
export NUMBA_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 verify_thmA.py 2 5
python3 scheme3.py 3 5
PLAIN_SECONDS=110 SAT_SECONDS=45 ./reproduce.sh
python3 iocr_exact.py 3,3,3 14 --sym --sub --solver kissat --time 110
cc -O2 anneal.c -lm -o anneal
for graph in 3,3,4 3,3,5 3,4,4 3,4,5 3,5,5; do
    python3 gen_coset.py "$graph" model.txt
    ./anneal model.txt 200 400000 1 3 0.05 > best.txt
done
```

- `verify_thmA.py` tests the two formula identities up to 59 in each part,
  the dimension and slice divisors for 16 ordered sizes, and rank and
  isotropy for five drawings per size. `scheme3.py` also compares the four
  degree orientations and the possible assignments of slice constraints.
- `reproduce.sh` runs the referee's GF(256) check on 32 drawings, the rational
  counting certificates, the plain SAT encoder, an audit of its switch space
  and CNF, a separate necessary-condition encoding, and their combination.
  It regenerates the DIMACS inputs in this directory. The audit compares the
  plain CNF's SHA-256 digest with the writer's original. The default time
  limits are 240 seconds for CaDiCaL and 150 and 500 seconds for the two
  Kissat checks. The commands above use the version 1.2 rerun limits.
- For the writer's constrained (3,3,3) instance, the supplied deletion
  value seven comes independently from Theorem 1.2. The plain instance
  uses no deletion values. The earlier (3,3,4) constrained instances in
  the recorded logs also used the values 12 for (2,3,4) and 15 for (3,3,3).
- The annealer prints the histogram to standard error and a best vector to
  standard output. The 200 restarts per graph are evidence only.

[Recorded output](outputs/part3/) distinguishes the writer's solver records
(`sat_333_*` and `sat_334_*`) and the referee's original UNKNOWN records
(`sat_plain.txt`, `sat_local.txt`, `combined.txt`) from the version 1.2 runs.
`reproduction.txt` records the referee script rerun. `counting.txt` includes
the separate ordinary crossing intervals obtained from the published base
case. `kissat.txt` records the bounded rerun of the writer's constrained instance.

## Six-vertex certificates and finite witnesses (version 1.3)

From the repository root, with standard Python 3.9 or later and assertions enabled:

```sh
nice -n 15 python3 -I programs/flags/enumerate_flags.py
nice -n 15 python3 -I programs/flags/certificates.py
nice -n 15 python3 -I programs/flags/drawings.py
```

The first program enumerates all labelled solutions to the three axioms and exhausts them with pairwise disjoint orbits. The second reconstructs rooted products and verifies both inequalities in exact arithmetic. Run both. The third tests segment intersections with rational arithmetic and prints all single-vertex deletion counts.

The UTF-8 JSON atlas is an ordered list of pairs: sorted part sizes and the list of orbit representatives. A representative contains the six colours, six cyclic lists, and the sorted vertex indices of each marked two-colour four-set (zero-based). The files `pure.json` and `zar.json` store blocks in type order. Each block is a triple of an integer row matrix, nonnegative integer diagonal weights and a positive integer denominator. The fields `mu2` and `bound_exact` are rational strings. Within a type, flag indices start at zero in first-occurrence order as the verifier traverses the atlas. Partition minima and rooted products are recomputed; neither is trusted as input.

For the separate COMPUTED independent-odd input, install Python package `python-sat` and put Kissat and CaDiCaL on PATH. Run `nice -n 15 python3 -I programs/flags/sat_333.py`. Each engine receives the same boosted CNF with a 180-second limit. The solver return codes do not constitute a checked proof trace. See [the recorded outputs](outputs/flags/).

## Seven-vertex certificates (version 1.4)

See the [complete replay instructions](flags7/README.md) and [recorded outputs](outputs/flags7/).
