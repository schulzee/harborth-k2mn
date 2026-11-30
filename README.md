# The crossing number of K_{2,m,n}: Harborth's conjecture for a part of size two and asymptotic lower bounds for K_{n,n,n}

**In three sentences.** Take three groups of points with 2, `m` and `n` points, and join each two points from
different groups by a curve; this repository contains a proof that the curves must cross at least
`⌊(m+2)/2⌋·⌊(m+1)/2⌋·⌊(n+2)/2⌋·⌊(n+1)/2⌋ − m·n` times. A drawing with exactly this number of crossings was
given by Harborth in 1971, who conjectured that it is the best possible; so the conjecture is proved for
these graphs (one group of size two), and it stays open for three larger groups. The proof was found, written
and checked by AI systems only, and it uses a method that was published in preprints in the autumn of 2026.

> **Status of the part of size two.** The proof was found and written by AI agents (Claude, Anthropic). It was refereed by an AI agent
> of a different model family (GPT-6.2 Astra, OpenAI) and by a second, independent AI referee (Claude).
> **No human mathematician has checked it.** It depends on two statements of the unrefereed preprint
> arXiv:2611.21516 (Schaefer and Štefankovič, 16 November 2026); complete proofs of both statements are
> reproduced in the appendix of the paper. We found no earlier proof of the main theorem (search of
> 2026-11-30); we do not state novelty as a fact.

**Version 1.4 (30 November 2026).** The part of size two received three AI referee passes. Theorem A had one AI writer and one referee from another model family. It has no second independent rewrite or human review.

## The statements

Notation: `z(k) = ⌊k/2⌋·⌊(k−1)/2⌋` and `Z(M,N) = z(M)·z(N)`. `K_{l,m,n}` is the complete tripartite graph with
classes of `l`, `m`, `n` vertices. `cr` is the crossing number. `iocr` is the independent odd crossing number:
the smallest number of pairs of edges without a common end vertex that cross an odd number of times, over all
drawings (adjacent edges can cross, and two edges can cross many times). For every graph, `iocr ≤ cr`.

**Theorem 1.1.** For all `m, n ≥ 1`:

```
iocr(K_{1,m,n}) = cr(K_{1,m,n}) = Z(m+1, n+1) − ⌊m/2⌋·⌊n/2⌋ .
```

**Theorem 1.2 (Harborth's conjecture for K_{2,m,n}).** For all `m, n ≥ 1`:

```
iocr(K_{2,m,n}) = cr(K_{2,m,n}) = Z(m+2, n+2) − m·n .
```

**Theorem A (part of size three).** For `m,n ≥ 2`, let `H` be Harborth’s drawing bound and let `d(m,n) = ⌊mn/2⌋ + n − 2 + [n odd]⌈m/2⌉`. Then

```
H − min(d(m,n), d(n,m)) ≤ iocr(K_{3,m,n}) ≤ cr(K_{3,m,n}) ≤ H.
```

The gap is about `mn/2` as both parts grow. Section 8 gives the proof and the two-star decomposition. Section 10 lists the ordinary crossing numbers implied by older reductions.

**Balanced tripartite graphs (Section 11).** Theorem 11.5 strengthens the six-vertex bounds of Theorem 11.1. Every good drawing of `K_{n,n,n}` has at least `(c − O(1/n)) A(n,n,n)` crossings, and the liminf of the crossing ratio is at least `c`. Without a bipartite theorem, take `c = 1482136074654147829/1574640000000000000` (about 0.941254). With `cr(K_{n,2n}) ≥ Z(n,2n)` on the three global cuts, take `c = 1508740535953007471/1574640000000000000` (about 0.958150). The error constant is large. Gethner et al. state 0.666 for topological drawings and 0.973 for rectilinear drawings for sufficiently large n. We found no earlier bound above 2/3 for topological drawings of `K_{n,n,n}` (search of 30 November 2026). The balanced conjecture stays open. The independent-odd bound `(19/27) A − O(n³)` uses the independent-odd bipartite theorem and a finite SAT input.

**A part of size four (Section 12).** For `m ≥ 1, n ≥ 5` the independent odd crossing number is at least `H(4,m,n) − δ₄(m,n)`, with `δ₄ = mn + 2m + 4n − 10 + 2[m even][n even] − [m odd][n odd]`. The proof extends the local detector to boxes with degree difference two.

A Gemini-based AI agent found the flag bounds and the detector. GPT and Claude referees independently reproduced the six-vertex enumeration and exact certificates. One GPT-based referee independently verified the seven-vertex enumeration and bounds. The [release programs](programs/flags7/README.md) replay all 164,909 rows. No human reviewed the mathematics.

**Corollary 1.3.** For the graphs of Theorems 1.1 and 1.2 every crossing number variant between `iocr` and `cr` (odd, pair,
algebraic crossing number and their variants) has the same value.

**Corollary 1.4 (conditional).** If the three lower bounds of Yang, Lu, Chen and Yang (arXiv:2201.09465,
Theorems 1 to 3; an unrefereed preprint, not checked by us), Harborth's upper bound and Zarankiewicz's formula
`cr(K_{p,q}) = Z(p,q)` hold, then `cr(K_{1,1,m,n}) = Z(m+2,n+2) − m·n + ⌊m/2⌋·⌊n/2⌋` for all `m, n ≥ 1`.

The paper: [`paper/harborth_k2mn.pdf`](paper/harborth_k2mn.pdf) (27 pages),
[`paper/harborth_k2mn.md`](paper/harborth_k2mn.md) (reference text),
[`paper/harborth_k2mn.tex`](paper/harborth_k2mn.tex) (made from the reference text by a program).

## What is new and what is not

| Statement | Status |
|---|---|
| `cr(K_{2,m,n})` and `iocr(K_{2,m,n})` for all `m, n` (Theorem 1.2) | **We found no earlier proof** (search of 2026-11-30). Published before for the ordinary crossing number: `min(m,n) ≤ 4` (Ho 2008; Klešč–Schrötter 2011; Asano 1986; Ho 2013). The first value that we did not find in the literature is `cr(K_{2,5,5}) = 56`. |
| `iocr(K_{1,m,n})` (Theorem 1.1) | We found no earlier proof. |
| `cr(K_{1,m,n})` (Theorem 1.1) | **Not new.** It follows from Zarankiewicz's formula by the inequalities of Ho (2008) and Yang–Wang (2021). Zarankiewicz's formula is the result of the OpenAI preprint of 23 September 2026 and of arXiv:2611.21516, Theorem 2. Our proof is direct and does not use these results. |
| `cr(K_{1,1,m,n})` (Corollary 1.4) | Conditional. The reduction is that of arXiv:2201.09465; we supply the hypothesis on `K_{2,m,n}` and correct one intermediate value of that preprint (a factor of two, found by the first referee). The same value is stated by Shanthini and Babujee (2016) in a journal that the survey of Clancy, Haythorpe and Newcombe marks as not reliably refereed. |
| The method | **Not ours.** The polynomial method over a field of characteristic 2 is that of the OpenAI preprints on the Harary–Hill and Zarankiewicz conjectures, in the form of Schaefer and Štefankovič (arXiv:2611.21516), who ask in their list of open questions whether the approach can be adapted to Harborth's conjecture. New here: a labelling of the edges of `K_{l,m,n}` by the cells of an `(m+l) × (n+l)` grid, and a space of polynomials that vanish on prescribed planes, with exactly Harborth's number as its dimension for `l ≤ 2`. |
| `K_{3,m,n}` and larger | **Open in general.** Theorem A gives an additive bound. Vertex deletions give ordinary crossing numbers in [22,25] for (3,3,4) and [34,40] for (3,4,4). For `iocr(K_{3,3,3}) = 15`, the version 1.3 boosted reruns returned UNSAT at weight 14. The earlier plain reruns returned UNKNOWN. No independently checked UNSAT trace is available. |

We never say that Harborth's conjecture is solved without the qualifier "for `K_{2,m,n}`". The conjecture for
general complete multipartite graphs is open.

## Dependence on preprints of 2026

The proofs of Theorems 1.1 and 1.2 use two statements of M. Schaefer and D. Štefankovič, *Crossing numbers of
complete graphs: the independent odd crossing number*, arXiv:2611.21516v1 (16 November 2026, not refereed):

1. the intersection pairing of a drawing and its cycle identity (their Lemma 3.1 and Corollary 3.1; the idea
   goes back to Tutte 1970);
2. the "local detector" (their Theorem 3 and Corollary 4.1), a statement on the non-degeneracy of a bilinear
   form over `F_2(w_1,…,w_N)`.

Appendix A of the paper reproduces complete proofs of both, with attribution; both referees derived them
again. So the proof for a part of size two is self-contained except for the upper bound, which is a published theorem (Gethner,
Hogben, Lidický, Pfender, Ruiz, Young, J. Graph Theory 84 (2017); Harborth 1971). Theorems 1.1 and 1.2 do **not**
depend on the OpenAI preprints or on Zarankiewicz's conjecture. Corollary 1.4 does.

## Status and risks

See [`STATUS.md`](STATUS.md) for the verification table, the record of the novelty search and the list of
open risks. The main risks: no human review; a short history of the base method (ten weeks); novelty is
checked by search only; the authors of arXiv:2611.21516 or others can have the same result in preparation.

## How to check

**Read.** The core of the proof is Sections 3 to 6 of the paper (four pages): Lemma 3.2 (cycle identity),
Lemma 4.2 (dimension), Lemma 5.1 (injectivity), Lemma 6.1 and Proposition 6.2 (lower bound). Appendix A.2 (the
local detector, two pages) is the part with the least review.

**Run the six original checks.** Python 3.9 or later (tested with 3.12), no dependencies:

```
cd programs
python3 check_formulas.py        # arithmetic identities, Harborth's formula, the corollary     (< 1 s)
python3 check_upper_bound.py 12  # explicit drawings, exact crossing counts, m, n <= 12        (about 15 s)
python3 check_dimension.py       # Lemma 4.2                                                   (< 5 s)
python3 check_detector.py        # Lemma 2.2, all tournaments for N <= 5, samples to N = 10    (< 5 s)
python3 check_identities.py      # Lemmas 2.1, 3.2, 5.1, 6.1 on seven drawings of 25 graphs    (about 10 s)
python3 check_identities.py long # six larger graphs in addition, up to K_{2,6,6}, K_{2,5,7}   (about 2 min)
python3 explore_l3.py            # the dimension deficit for l = 3 (a computation, not a proof)
```

Recorded outputs are in [`programs/outputs/`](programs/outputs/); [`programs/README.md`](programs/README.md)
gives the separate dependencies and commands for the part-three checks. The original checks test examples. Section 11 uses the exhaustive enumeration and rational certificates in [programs/flags](programs/flags/), with [replay instructions](programs/README.md).

**Rebuild the paper.** `python3 tools/md2tex.py`, then `python3 tools/compare_md_tex.py` (compares the
mathematics and the words of the two files), then `cd paper && tectonic harborth_k2mn.tex`.

## Contents

| Path | Content |
|---|---|
| `paper/harborth_k2mn.md` | The paper (reference text; mathematics in TeX notation). |
| `paper/harborth_k2mn.tex`, `.pdf` | LaTeX version made by `tools/md2tex.py`, and its PDF (compiled with tectonic). |
| `programs/` | Original checks, part-three reproduction programs and recorded outputs. |
| `tools/` | The converter from Markdown to LaTeX and the comparison program. |
| `STATUS.md` | Verification table, novelty search, open risks. |
| `CITATION.cff` | Citation data. |

## How this work was produced

The original proof, text and programs were produced by AI agents (Claude, Anthropic) under the direction of
the owner of this repository (GitHub user `schulzee`), who selected the problem area and directed the work:
an agent that found and wrote the proof, two referee agents (one of them GPT-6.2 Astra, OpenAI), and an agent
that wrote the paper again from the sources, derived each formula again and prepared this repository. No
human checked the mathematics.

## Credit

* **M. Schaefer, D. Štefankovič**, arXiv:2611.21516: the two tools of the proof, the structure of the
  bipartite proof that Sections 5 and 6 follow, and the question that this work answers in part.
* **OpenAI**, *The crossing number of complete graphs* and *The crossing number of complete bipartite graphs*,
  preprints dated 23 September 2026 (repository `openai/math`): the origin of the polynomial method.
  **M. Balko**, arXiv:2610.34444, and **G. Salazar**, arXiv:2611.03515: expositions.
* **H. Harborth**, Math. Nachr. 48 (1971), 179–188: the drawings and the conjecture.
  **E. Gethner, L. Hogben, B. Lidický, F. Pfender, A. Ruiz, M. Young**, J. Graph Theory 84 (2017), 552–565:
  the straight-line form of the drawing and the formula `A(n_1,n_2,n_3)`.
* **K. Asano** (1986), **P. T. Ho** (2008, 2013), **Y. Huang, T. Zhao** (2008), **M. Klešč, Š. Schrötter**
  (2011): the cases with small parts. **P. T. Ho** (2008), **X. Yang, Y. Wang** (2021): `cr(K_{1,m,n})` from
  Zarankiewicz's conjecture. **X. Yang, N. Lu, X. Chen, Y. Yang**, arXiv:2201.09465: the reduction for
  `K_{1,1,m,n}`.
* **W. T. Tutte**, J. Combinatorial Theory 8 (1970), 45–53: crossing chains.

The full reference list is at the end of the paper.

## License

Programs (`programs/`, `tools/`): Apache-2.0, see [`LICENSE`](LICENSE). Text (the paper in `paper/`, this
README, `STATUS.md`): Creative Commons Attribution 4.0 International (CC BY 4.0), see
[`LICENSE-CC-BY-4.0.txt`](LICENSE-CC-BY-4.0.txt).
