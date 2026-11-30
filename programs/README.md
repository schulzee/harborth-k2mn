# Check programs

Pure Python (3.9 or later; the recorded outputs were made with Python 3.12.12). No dependencies: the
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
| `explore_l3.py` | Remarks 8.1 and 8.2: the dimensions of the analogous spaces for `l = 3`, and of the symmetric variant for `l = 2`. A computation, not a proof. | `outputs/explore_l3.txt` | 1 s |

How to read `outputs/check_identities.txt`: each line is one graph; the pairs are (number of pairs of
independent edges that cross an odd number of times in the drawing, rank of the evaluation of `S` on these
pairs). The first pair of each line belongs to the optimal drawing; there the two numbers are equal to the
value of the theorem, so the bound is attained. In the other drawings the rank stays equal to `dim S`.

The drawings with moves of edges over vertices are given by their crossing parities only (the matrix `R` of
Lemma 2.1). Such a move changes the parity of the crossings of the edge with every edge at the vertex; each
matrix that is obtained in this way is the matrix of a drawing.
