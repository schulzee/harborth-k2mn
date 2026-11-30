# Status and open risks (version 1.4)

Date: 2026-11-30. This file lists what is established and what can still be wrong.

## Version 1.4 results and limits

- **PROVED with a finite computation.** For ordinary good drawings, Theorem 11.5 gives a uniform finite bound of the form `(c − O(1/n)) A` and a liminf of at least `c`. The pure constant is 1482136074654147829/1574640000000000000. The stronger 1508740535953007471/1574640000000000000 uses the ordinary lower bound for the three global cuts isomorphic to K_{n,2n}. There is no rooted or additional single-pair bipartite assumption.
- **Scope.** The error constant is large. Neither result supplies a useful small-order bound. Both constants are below one. The balanced conjecture remains open. The source of the remaining gap is unknown.
- **Finite evidence.** Exhaustive planarization excludes at least 41 six-vertex classes. The 642 retained classes may include other impossible rows. The independent join matched all 164,909 seven-vertex classes of the relaxation. Coverage follows from enumeration, not sampling. The exact row inequalities require neither numerical SDP optimality nor realizability of the optimizer's support.
- **Review.** A Gemini-based AI agent found the bounds. The seven-vertex results had review from **one AI referee family (GPT)**. A GPT-based referee independently verified the enumeration and certificates. A further referee pass from the same family replayed the release and tested explicit drawings. The six-vertex bounds had independent referees from the GPT and Claude families. No human reviewed the results. No formal proof assistant checked them.
- **Verification.** The referee independently reconstructed all lifted products and all seven-row metadata. For the other 27 blocks the referee independently reconstructed every coefficient on nine rows and replayed both audited product builders on every row. The exact verifier uses arbitrary-precision integers on all rows. The release replay regenerates both full tables from the text atlas. A separate dart-based search reproduced all 41 exclusions. Both searches accepted 83 distinct six-vertex controls from explicit drawings. Exact averages of both row inequalities passed on all seven-sets of a three-line drawing of $K_{6,6,6}$ and two random drawings of $K_{5,5,5}$ (one straight-edge and one curved-edge). The final release pass compared all 1,891 mathematics items between Markdown and LaTeX and inspected all 27 rendered pages. Files and commands are in [the reproduction guide](programs/flags7/README.md).

## Version 1.3 results and dependencies

- **PROVED with a COMPUTED finite certificate.** Theorem 11.1 gives a liminf of at least 181897/200000 for the ordinary crossing ratio. It uses good-drawing simplification, the sphere pairing (Lemma 2.1, Appendix A.1), exhaustive six-vertex coverage and rational positive semidefinite matrices. It does not use Zarankiewicz. The stronger 37193/40000 uses the ordinary bipartite lower bound only for the three merged cuts. These constants are asymptotic, below one and unsuitable for small n. The balanced conjecture stays open.
- **COMPUTED.** A Gemini-based AI agent found the flag bounds. GPT and Claude referees independently enumerated all admissible labelled solutions and checked both rational certificates. The seven orbit counts total 683. The axioms are necessary and can admit unrealizable configurations. The computation gives no exact SDP optimum or theorem about the support of every optimum. The flag averaging uses a common reflection and colour permutation, all root injections and a uniform collision error. Finite disjoint products need not be positive semidefinite. We state liminf; the proof does not require a separate limit-existence argument.
- **CITED and search record.** Gethner et al., arXiv:1410.0720, state 0.666 for ordinary and 0.973 for rectilinear drawings for sufficiently large n. Their counting proof gives the asymptotic coefficient 2/3. Balogh et al., arXiv:2610.25204, give a flag-algebra bound of 0.96936 times Z plus a lower-order term for the bipartite family. We found no earlier bound above 2/3 for topological drawings of K_{n,n,n} (search of 30 November 2026). The referee searches included arXiv, GitHub and MathOverflow with “complete tripartite crossing”, “Harborth conjecture flag algebra” and “complete tripartite topological crossing number lower bound”. Unindexed work and restricted search access limit priority checks.
- **CONDITIONAL.** Theorem 11.3 uses Schaefer–Štefankovič, arXiv:2611.21516, Theorem 2 for independent odd crossings of K_{n,2n}, plus the COMPUTED input iocr(K_{3,3,3}) ≥ 15. Ordinary crossing bounds do not suffice. The boosted check assumes the deletion lower bound seven (Theorem 1.2, hence the pairing and balanced detector of that preprint) and independent-odd bipartite bounds six and one for K_{3,6} and K_{3,3}. A referee checked these small auxiliary bounds separately. The encoding uses independent-pair switch parity, a weight cap and vertex/class order symmetries. Two solvers share the same encoding. The GPT referee reproduced boosted UNSAT. The Claude referee's plain runs, including one with implied parity constraints, returned UNKNOWN within the time limits. The earlier symmetry-only UNSAT report remains distinct. No independently checked UNSAT trace accompanies these runs.
- **PROVED, with cited tools.** The Gemini-based agent found the unbalanced detector. It uses algebraically independent nodes in characteristic two, a binary tournament, Lagrange cancellation and the derivations of Appendix A.2 through index N−1. The theorem covers degree difference two, including the transposed box and field extensions. Larger imbalances remain open here. The deficit for a part of size four uses the grid, cycle identity, slice localization and rank argument from the proof of Theorem A for K_{3,m,n}, the Schaefer–Štefankovič pairing and balanced detector, and Theorem 12.1 for odd n. It adapts Theorem A's proof rather than substituting its numerical bound. Its range is m ≥ 1, n ≥ 5 and its transpose. The additive deficit is mn + O(m+n); the ratio tending to one already follows from the bipartite subgraph. Both referees checked the derivation. Only one independently tested the evaluation ranks for a part of size four. Finite-field checks alone cannot prove the detector for arbitrary N.
- **COMPUTED examples.** Exact rational segment intersections and deletion counts give the existence statements in Remark 11.4. A different 15-crossing drawing has optimal deletions. Parent optimality for K_{3,3,3} separately requires the ordinary lower bound 15 (the earlier cited ordinary base or the conditional odd lower bound). One referee did not locate the ordinary base in its own search. For K_{3,3,4} and K_{3,4,4} we claim only drawings attaining A. The referees differed about what older conditional reductions establish for the former. The original 2004 proof was not checked. Coordinates alone give no parent lower bound.
- **Scope.** We omit the five-vertex warm-up. One referee constructed a different exact five-vertex certificate; the other did not replay that case. We make no claim that four-coloured flags are necessary, that finite recursions settle their infinite closure, or that all optimal drawings have the same sub-drawings. No human reviewed the proofs, and there is no formalization.
- **Release replay.** The recorded version 1.3 runs cover the complete enumeration, both exact inequalities, exact coordinate witnesses and the boosted SAT instance (12,455 variables, 37,929 clauses). The Markdown/LaTeX comparison passed. All 24 rendered pages were visually inspected.

## Earlier results and review history

| Question | Answer |
|---|---|
| What is claimed? | `iocr(K_{2,m,n}) = cr(K_{2,m,n}) = Z(m+2,n+2) − mn` for all `m, n ≥ 1` (Harborth's conjecture **for `K_{2,m,n}`**), and `iocr(K_{1,m,n}) = cr(K_{1,m,n}) = Z(m+1,n+1) − ⌊m/2⌋⌊n/2⌋`. Theorem A gives an additive lower bound for `K_{3,m,n}`. A conditional corollary for `K_{1,1,m,n}`. |
| What is not claimed? | Harborth's conjecture for `K_{3,m,n}` or for general complete multipartite graphs. Novelty as a fact. The value of `cr(K_{1,m,n})` as a new result. |
| Did a human mathematician check the proof? | **No.** |
| Who checked the part of size two? | Three AI referee passes: the first write-up by GPT-6.2 Astra (OpenAI, a different model family); an independent rewrite of the proof by a Claude agent that did not read the first report; the final text (commit `ecf2153`) by GPT-6.2 Astra, whose 18 text corrections are applied. The agent that wrote the paper derived each formula again. No human review. |
| Is the proof machine-checked? | No. There is no formalization. |
| Does the proof depend on unrefereed work? | Yes: on two statements of arXiv:2611.21516v1 (16 November 2026): Lemma 3.1 with Corollary 3.1 (pairing), and Theorem 3 with Corollary 4.1 (local detector). Proofs of both are reproduced in Appendix A of the paper. |
| Does it depend on the OpenAI preprints or on Zarankiewicz's conjecture? | Theorems 1.1 and 1.2: no. Corollary 1.4: yes. |
| Is the result known to be new? | No. Searches on 2026-11-30 found no earlier proof of Theorem 1.2 and of the `iocr` statement of Theorem 1.1. A search cannot exclude unpublished work. |
| Was anything published or was anybody contacted? | No. This repository was prepared locally. No expert was asked. |

Theorem A had one writer and one AI referee from another model family. The referee derived the proof again and checked the boundary cases, dimension and rank. No second independent rewrite or human review took place. The writer reported UNSAT on two encodings for (3,3,3); the referee and the version 1.2 reruns returned UNKNOWN. No UNSAT proof trace was checked. The ordinary crossing intervals in Section 8 use the published ordinary base case.

## Verification table

| Part | Checked by | Result |
|---|---|---|
| Sections 3 to 6 of the paper (model, cycle identity, dimension, injectivity, lower bound) | Referee 1 (GPT-6.2 Astra): derivation of each step again. Referee 2 (Claude): the proof written again from the idea, with own programs. The writer of the paper: each formula derived again before it was written. | Referee 1: "correct after minor repairs"; its estimate that the text proves Theorem 1.2: 98 % (a reading judgment). Referee 2: "no error and no mathematical gap"; its estimates: 98 % for the tripartite argument given the two imported statements, about 93 % for Theorem 1.2 (the limit is the local detector). |
| Lemma 2.1 (pairing; Appendix A.1) | Both referees derived the content again; referee 2 tested the cycle identity on more than 300 drawings with crossings of adjacent edges; `check_identities.py` tests it on 217 drawings. | No gap found. The content is classical (Tutte 1970). The appendix proof is a sketch at the level of general position (disks, corridors); it was written by the writer of the paper and the final AI referee checked this version at ecf2153. |
| Lemma 2.2 (local detector; Appendix A.2) | Referee 1 derived Sections 6 to 8 of arXiv:2611.21516 again and found the hypothesis "entries in `F_2`". Referee 2 read the proof once and tested all tournaments for `N ≤ 6` and samples to `N = 10`. The writer derived each step of Appendix A.2 again. `check_detector.py`: all tournaments for `N ≤ 5`, samples to `N = 10`. | No gap found. **This is the part with the least history**: the statement is two weeks old, and this proof uses the full even degree box. The final AI referee checked Appendix A.2 at ecf2153. |
| Lemma 4.2 (dimension) | Referee 1 (the count of the monomials; own program, `m, n ≤ 7`); referee 2 (another argument; own program); `check_dimension.py` (`m, n ≤ 30` exact; `m, n ≤ 7` by linear algebra). | Equal in all cases. |
| Lemma 7.1 (upper bound) | The published theorem of Gethner et al. (2017). Formula identities: by hand (both referees, the writer) and `check_formulas.py` (`m, n ≤ 60`). Explicit drawings with exact crossing counts: referee 2 (81 graphs), `check_upper_bound.py` (`l ≤ 2`, `m, n ≤ 12`: 288 drawings). | Equal in all cases. Harborth's paper of 1971 was not read. |
| Corollary 1.4 (`K_{1,1,m,n}`) | Referee 1 and the writer: the algebra from the three stated lower bounds of arXiv:2201.09465. `check_formulas.py`. | The algebra is correct with the corrected intermediate value. **The proofs of the three lower bounds in arXiv:2201.09465 were not checked by anybody here.** |
| Exact small values | Referee 2: explicit drawings and SAT lower bounds, or a zero-crossing drawing for planar cases. | All 25 entries match. See the table below. |
| Markdown, LaTeX and PDF | `tools/compare_md_tex.py` and visual inspection of all 19 rendered pages of version 1.2. | The mathematics and words agree. |
| Novelty | Searches by four AI agents on 2026-11-30 (see below). | No earlier proof found. |
| Human review | — | none |

## The points of the referees and what was done

**Referee 1 (GPT-6.2 Astra).**

1. *The detector needs a tournament with entries in the prime field.* Applied: the definition of a tournament
   in Section 2.3 and Lemma 2.2 state it; the proof of Lemma 5.1 says that the entries are values of `R_D`;
   Lemma A.6 marks the step that uses it; Remark A.7 and `check_detector.py` give the counterexample over a
   larger field. The drawing hypothesis "no edge passes through a vertex" is in Section 2.1.
2. *Section 5 of the first write-up: the evaluation map must be defined on the whole polynomial ring.* Applied
   in the proof of Proposition 6.2. The finite checks of the upper bound were replaced by the identities
   `z(k+1) = z(k) + ⌊k/2⌋`, `z(k+2) = z(k) + k` (Lemma 7.1).
3. *arXiv:2201.09465 has a factor of two in an intermediate line; cite all four authors; keep the corollary
   conditional.* Applied: Corollary 1.4 is conditional, Section 7.3 has the corrected computation and names
   the place.
4. *The ordinary crossing number of `K_{1,m,n}` follows from earlier theorems and Zarankiewicz; "known only
   for `m ≤ 4`" was too broad.* Applied: Sections 1.1, 1.3 and 7.4; README table.

**Referee 2 (Claude).** Verdict: no error. Its final report and solver records contain 17 tripartite values and eight bipartite controls. Presentation points, all applied: the model
is a labelling and no drawing is contracted (Section 3); the incidence lemma with proof (Lemma 3.1); cycles
over the larger field (Section 2.1); the case `d_y = 0` of the descent; "at most" in the theorem of Gethner et
al. and points with three edges (proof of Lemma 7.1); self-crossings (Section 2.1); the use of the detector
for even `N` (Section 1.4, Remark 8.3); the remark that `cr` needs transitive tournaments only (Remark 8.4).

**COMPUTED. Referee 2's exact independent odd crossing numbers.** Each row lists values in ascending order of the last part size. For positive values the referee combined a drawing at the stated value with UNSAT one below it. The larger annealing runs supply no exact lower bound.

| Parts | Last part sizes | Exact values |
|---|---|---|
| 1,2,n | 3–7 | 1, 2, 4, 6, 9 |
| 1,3,n | 3–6 | 3, 6, 10, 15 |
| 1,4,n | 4 | 12 |
| 2,2,n | 2–6 | 0, 2, 4, 8, 12 |
| 2,3,n | 3–4 | 7, 12 |
| 3,n (control) | 3–7 | 1, 2, 4, 6, 9 |
| 4,n (control) | 4–6 | 4, 8, 12 |

**Final referee (GPT-6.2 Astra, on the complete text at commit `ecf2153`).** Verdict: "publish after these
exact text changes"; no change alters a theorem or a value. All 18 text replacements are applied (10 in the
paper, 2 in the README, 6 in this file): the exact description of how arXiv:2611.21516 uses the detector; the
drawing convention and the repair of self-crossings; the deleted grid cells; the order in which mixed pairs
vanish; the upper bound as "at most"; the scope of the `l = 3` computation; the exception `m = n = 1`; the
description of the localization tests; the review status. The referee also ran the six programs and found
the outputs equal to the recorded files.

## Novelty search

All searches were made with mathematical terms only.

**Final search: 2026-11-30, 03:30 to 03:50 UTC** (by the agent that prepared this repository).

| Source | Queries | Result |
|---|---|---|
| arXiv API (all fields, abstracts, titles; sorted by date) | Harborth + crossing; tripartite + "crossing number"; multipartite + "crossing number"; title "crossing number" (25 newest); abstracts with crossing and Zarankiewicz or Harary; "odd crossing number"; "crossing number" in math.CO (20 newest); "edge chain" + crossing; `K_{2,m,n}` | Newest relevant entries: arXiv:2611.21516 (16 Nov 2026), arXiv:2611.03515, arXiv:2610.34444, arXiv:2610.25204. No paper on `K_{2,m,n}`, on tripartite crossing numbers or on Harborth's crossing number conjecture after arXiv:2201.09465 (2022). (arXiv:2607.02535 is about another conjecture of Harborth, on drawings with integer edge lengths.) |
| GitHub repository search (unauthenticated API) | "Harborth conjecture"; "Harborth crossing number"; "tripartite crossing number"; "complete tripartite crossing"; "K_{2,m,n} crossing number"; "Harborth conjecture tripartite" | "Harborth conjecture": 4 repositories (a student project, two automated single-problem repositories, one on Erdős problem 1084). The README files of the first three do not contain the word "crossing"; one of them is named after the Wikipedia article "Harborth's conjecture", which is another conjecture (drawings of planar graphs with integer edge lengths). They were not examined further. All other queries: 0. GitHub code search was not used (it needs an account). |
| `openai/math`, file `CONTENTS.md` (378 result families; last commit 2026-11-25) | Harborth; tripartite; multipartite; crossing | No entry for Harborth, tripartite or multipartite. The only crossing number family is 165 (Harary–Hill and Zarankiewicz). |
| MathOverflow (Stack Exchange API) | "Harborth conjecture crossing"; "tripartite crossing number"; "crossing number K_{2,m,n}" | Two old questions (2013, 2021), not on this result. |
| Web search (two standard queries, one extended query) | Harborth conjecture, complete tripartite graph, `K_{2,m,n}`, 2026 | The known literature only: arXiv:2201.09465, arXiv:1310.4381 (Ho), the survey arXiv:1901.05155, arXiv:1410.0720. No claim for general `K_{2,m,n}`. |

Earlier searches of the same day: by the proof agent (arXiv, `openai/math`, GitHub, web; at the start and at
the end of its session) and by referee 1 (arXiv API for September to November 2026, indexed web search,
MathOverflow, hexagonmath.org, GitHub, `openai/math`, an index of AI results). Both found no competing result.

**Limits of the part-two search.** Google Scholar, MathSciNet and zbMATH were not available for that search. arXiv full text cannot be searched.
hexagonmath.org was searched by referee 1 only. Conference talks, Zulip and private communication cannot be
searched. Harborth's paper and the papers of Ho, Huang–Zhao, Klešč–Schrötter, Yang–Wang and Shanthini–Babujee
were not read; their statements are taken from arXiv:2201.09465, arXiv:1410.0720 and the survey
arXiv:1901.05155. The question is stated as open in arXiv:2611.21516 two weeks ago, in an active area (four
papers in ten weeks). **A parallel proof by other people is possible.**

**Part of size three.** On 2026-11-30 the referee searched indexed arXiv for “crossing number K3,m,n independent odd tripartite” and indexed GitHub and MathOverflow for “Harborth tripartite crossing number K3mn”. The referee found no matching all-parameter additive bound. This search does not establish priority.

## Open risks

1. **No human review.** All authors and referees are AI systems. In an earlier project of the same owner, AI
   referees of one model family did not report formulas that were false as written; a referee of another
   family and a formalization found them. Here one referee is of another family, and there is no
   formalization.
2. **The local detector (Lemma 2.2).** A new statement of a preprint of 16 November 2026, with a proof by
   derivations in characteristic 2. The whole lower bound stands on it. It is used for both parities of `N`;
   the bipartite argument of its source uses odd node counts, and its complete-graph argument uses even node counts with smaller degrees for the detected polynomial. Appendix A.2 reproduces the proof; numerical tests cover all
   tournaments for `N ≤ 6` (referee 2) and samples to `N = 10`.
3. **The base method is ten weeks old.** The proofs of the Harary–Hill and Zarankiewicz conjectures are
   preprints (23 September 2026) with three expositions by experts, none refereed. We found no error report.
   Our theorems use only the two statements named above, but an error in the common ideas would be an error
   here.
4. **Appendix A received a final AI referee pass at ecf2153.** The pairing uses general position for finitely many piecewise linear arcs. Human review remains open.
5. **Novelty is checked by search only** (limits above). An earlier project of the same owner was a
   rediscovery that a first search did not find.
6. **The upper bound is cited.** Lemma 7.1 uses the published theorem of Gethner et al. (the arXiv version was
   read). Our programs verify the drawing for `m, n ≤ 12` only. Harborth's original paper was not read; that
   his bound for three classes is the function `A` is taken from the survey arXiv:1901.05155 and from
   arXiv:2201.09465, and `check_formulas.py` confirms it for the formula as printed in the survey.
7. **Corollary 1.4 is conditional** on an unrefereed preprint of 2022 whose drawing arguments nobody here
   checked, on Harborth's upper bound for four classes, and on Zarankiewicz's formula.
8. **The final AI referee reviewed the complete text at ecf2153.** The report requests text corrections and records byte-for-byte agreement for all six programs at the documented settings.
9. **The earlier slice-orientation experiments are computations** with random field values. They report dimensions for the tested graphs and field specializations. They do not show that the method cannot be adapted.

## What could not be verified

* The proofs of Theorems 1 to 3 of arXiv:2201.09465, used for the four-partite formula in Corollary 1.4 and Section 10.
* The original text of Ho (2004). Section 10 states the finite tripartite hypotheses as reported in Zbl 1060.05026.
* Harborth's paper (1971) and the other papers that the reference list marks "not read".
* The OpenAI preprints and their Lean files (not used in the proofs of Theorems 1.1 and 1.2).
* Whether the transitive case of the detector, with the degree bounds for even `N`, is in the earlier
  expositions (Remark 8.4).
* Any exact value of `iocr` or `cr` with `m, n ≥ 5` by an independent method.

## What would reduce the risks

* A human expert reads Sections 3 to 6 (four pages) and Appendix A.2 (two pages).
* A formalization of Lemma 2.2 and of Sections 3 to 6. The Lean development of the bipartite case in
  `openai/math` (family 165) could be a base; this was not examined.
* A check of arXiv:2201.09465 before Corollary 1.4 is used.
* A question to the authors of arXiv:2611.21516 about parallel work, before any publication.
