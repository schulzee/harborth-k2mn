# Harborth's Conjecture for $K_{2,m,n}$ via Characteristic-2 Polynomial Isotropy

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24972788.svg)](https://doi.org/10.5281/zenodo.24972788)

**Author:** Thomas Schulze · **Release:** `v2.0.0` (`2026-12-08`)  
[Read the Paper (PDF, 15 pp.)](paper/paper_k2mn.pdf) · [LaTeX Source](paper/paper_k2mn.tex) · [Research Program Hub](https://github.com/schulzee/harborth-research)

> [!NOTE]
> **Version 2.0.0** gives a **self-contained lower-bound proof** (with zero unrefereed external dependencies and zero computer assistance, working over any finite field $\mathbb{F}_{2^k}$ with $2^k \ge \max(m+2, n+2)$) of the classical and rectilinear crossing-number theorem $\mathrm{cr}(K_{2,m,n}) = \overline{\mathrm{cr}}(K_{2,m,n}) = H(2,m,n)$ (Theorem 1.1(a)) and an **independent, self-contained classical re-derivation** of Zarankiewicz's conjecture $\mathrm{cr}(K_{m,n}) = Z(m,n)$ (Corollary 4.1; making no priority claim over OpenAI 2026 or Schaefer and Štefankovič `arXiv:2611.21516v1` §9), combined with the published straight-line upper bounds of Zarankiewicz, Harborth (1971), and Gethner et al. (2017), together with a self-contained combinatorial rectilinear bridge (Proposition 4.3).
> The stronger independent odd crossing equality $\mathrm{iocr}(K_{2,m,n}) = H(2,m,n)$ (Theorem 1.1(b)) remains explicitly conditional on Lemma 3.1, Corollary 3.1, and Theorem 3 of Schaefer and Štefankovič (`arXiv:2611.21516v1`), and the four-partite $K_{1,1,m,n}$ consequence (Corollary 4.2(b)) is explicitly conditional on the preprint of Yang, Lu, Chen, and Yang (`arXiv:2201.09465`).
> This manuscript and its optional corroboration scripts were authored and audited with substantial AI assistance (automated AI referee audit completed; no human mathematician has yet refereed this paper). Independent human verification is warmly welcomed.

> [!NOTE]
> **Subsequent Program Updates (2026-12-22):** The archived `v2.0.0` PDF, verifiers, and Zenodo record (`10.5281/zenodo.24980013`) remain unchanged. Since `v2.0.0`, computer-free, zero-Zarankiewicz `[2-ref]` follow-up manuscripts (independent automated AI referee audits, distinct from human peer review, which remains pending; good drawings only — ordinary $\mathrm{cr}$ and rectilinear $\overline{\mathrm{cr}}$, not $\mathrm{iocr}$), beginning with [`harborth-k3mn-k4mn`](https://github.com/schulzee/harborth-k3mn-k4mn) (`v1.0.2`), settle all $K_{3,m,n}$, $K_{4,m,n}$, $K_{5,m,n}$, $K_{6,m,n}$, $K_{7,m,n}$, $K_{8,8..10,n}$, $K_{9,9,2h+1}$, and all-size 1-page (convex) drawings without invoking Zarankiewicz's conjecture, moving the unique smallest open complete tripartite graph to **$K_{9,9,10}$** ($H = 3{,}136$). See the [Research Program Hub](https://github.com/schulzee/harborth-research).

---

## 1. Main Result

Let $z(k) := \lfloor k/2 \rfloor \lfloor (k-1)/2 \rfloor$, $Z(a,b) := z(a)\,z(b)$, and let $H(l,m,n)$ denote Harborth's six-term conjectured crossing number for complete tripartite graphs.

**Theorem 1.1.** *For all integers $m, n \ge 1$:*

- **(a) Classical and rectilinear equality (self-contained lower-bound proof in Sections 2–3, zero unrefereed dependencies; published straight-line upper bound):**

$$\mathrm{cr}(K_{2,m,n}) = \overline{\mathrm{cr}}(K_{2,m,n}) = H(2,m,n) = z(m)z(n) + n\,z(m) + m\,z(n) = Z(m+2, n+2) - mn.$$

- **(b) Independent odd crossing equality (conditional on Lemma 3.1, Corollary 3.1, and Theorem 3 of Schaefer and Štefankovič `arXiv:2611.21516v1`):**

$$\mathrm{iocr}(K_{2,m,n}) = \mathrm{cr}(K_{2,m,n}) = \overline{\mathrm{cr}}(K_{2,m,n}) = H(2,m,n).$$

### Methodological Attribution

The polynomial isotropy framework used here builds directly on the polynomial / Lagrange-weight method for complete and complete bipartite crossing numbers originated by **OpenAI (2026)**, and on the characteristic 2 edge-chain formulation, red–blue resolution pairing, and local-detector architecture developed by **Schaefer and Štefankovič (`arXiv:2611.21516v1`, November 2026)**, which in turn acknowledges the foundational edge-chain crossing theory of **Tutte (1970)**. For classical simple drawings, adjacent edges never cross, so the local tournaments are transitive and admit a self-contained elementary proof of Part (a); this logical self-containment does not diminish the methodological credit due to OpenAI (2026), Schaefer and Štefankovič (2026), and Tutte (1970).

### Proof Architecture (Pages 3–12, Computer-Free)

1. **Simple-Drawing Ribbon-Perturbation Pairing (Lemma 2.1):** An elementary Jordan-curve perturbation around each vertex of a simple drawing $D$ constructs $R_D : E \times E \to \mathbb{F}_2$ directly with transitive local tournaments $L_v(p, q) = \mathbf{1}[p \prec_v q]$ and cycle-tensor orthogonality $\sum_{e,f} \Psi(e,f) R_D(e,f) = 0$.
2. **Universal Transitive Local Detector (Theorem 2.2):** A short elementary cyclic-invariance and single-term-isolation induction proves non-degeneracy of $\mathcal{B}_{N, L_{\mathrm{trans}}}$ on $\mathcal{P}_{e_1, e_2}$ for all $N \ge 3$, all $e_1 + e_2 = N - 3$, **every** field $\mathbb{K}$, and **every** choice of distinct nodes (independently machine-checked in Lean 4.33.1 with zero `sorryAx` in [`schulzee/harborth-conjd`](https://github.com/schulzee/harborth-conjd)).
3. **Single-Divisor Subspace $S(2,m,n)$ (Lemma 3.1):** Embedding $E(K_{2,m,n})$ into the $(m+2) \times (n+2)$ grid minus the $2 \times 2$ phantom corner $A \times A$ and imposing the single shared bidegree $(1,1)$ divisor $\Delta(u,v) = (u + t_{a_1})(v + t_{a_2})$ yields $\dim_{\mathbb{K}} S(2,m,n) = Z(m+2, n+2) - mn = H(2,m,n)$ for all $m, n \ge 1$.
4. **Cycle Closure, Isotropy, and Ordinary-Row Descent (Lemmas 3.2–3.3):** Characteristic 2 diagonal phantom cancellation and annihilation via $\Delta(u,v)$ yield an isotropic image for $\Omega_D$ in $\mathbb{K}^{T_D}$, while testing each ordinary row $j \in B$ against Theorem 2.2 (resp. `[SS26]` Theorem 3 for Part (b)) drives minimal-degree $(x + y)$ division descent to contradiction.

### Immediate Consequences and Scope (Section 4)

- **Corollary 4.1 (Classical Zarankiewicz; independent self-contained re-derivation):** Setting $A = \emptyset$ in Sections 2–3 gives a self-contained classical lower-bound re-derivation of $\mathrm{cr}(K_{m,n}) = \overline{\mathrm{cr}}(K_{m,n}) = Z(m,n)$ (with the published Zarankiewicz straight-line upper bound) for all $m, n \ge 1$ over any finite field $\mathbb{F}_{2^k}$ with $2^k \ge \max(m, n)$. This makes **no priority claim** over OpenAI's (2026) bipartite proof or over Schaefer and Štefankovič (`arXiv:2611.21516v1`, §9), who already proved the stronger $\mathrm{iocr}(K_{m,n}) = Z(m,n)$ by the same two-node-family construction; our contribution here is avoiding any unrefereed general-tournament detector for classical simple drawings.
- **Corollary 4.2(a) (Complete tripartite $K_{1,m,n}$):** Combining Corollary 4.1 with Yang and Wang (2021, *Graphs Combin.* **37**, 1083–1088, completing Ho 2008) yields $\mathrm{cr}(K_{1,m,n}) = \overline{\mathrm{cr}}(K_{1,m,n}) = H(1,m,n)$ for all $m, n \ge 1$.
- **Corollary 4.2(b) (Complete four-partite $K_{1,1,m,n}$, conditional on preprint `arXiv:2201.09465`):** Assuming the three parity reductions of Yang, Lu, Chen, and Yang (2022, Cor. 3), combining Theorem 1.1(a), Corollary 4.1, and Corollary 4.2(a) yields $\mathrm{cr}(K_{1,1,m,n}) = \overline{\mathrm{cr}}(K_{1,1,m,n}) = H(1,1,m,n) = H(2,m,n) + \lfloor m/2 \rfloor \lfloor n/2 \rfloor$ for all $m, n \ge 1$.
- **Immediate conditional consequences of OpenAI's (unrefereed) Zarankiewicz claim:** Even independently of Corollary 4.1, assuming global Zarankiewicz $\mathrm{cr}(K_{m,n}) = Z(m,n)$ yields (i) $K_{1,m,n}$ for all $m,n$ (Ho 2008; Yang–Wang 2021); (ii) $K_{1,1,m,n}$ whenever at least one of $m,n$ is odd (Yang–Lu–Chen–Yang `arXiv:2201.09465` Cor. 3 combined with Theorem 1.1(a), plus even–even from Zarankiewicz alone); (iii) our all $n$ ($n \ge 1$, zero finite gap) $K_{2,5,n}$ and $K_{3,4,n}$ bridges in `harborth-k25n-k34n-k355` (making $K_{3,4,n}$ a second $l=3$ infinite family alongside unconditional $K_{3,3,n}$); and (iv) our $m=7$ tripartite / $m=8$ bipartite flag-algebra bound $\liminf \mathrm{cr}(K_{n,n,n})/H(n,n,n) > 0.9661213341$ (conditioned on $K_{n,2n}$ Zarankiewicz).
- **Proposition 4.3 (Short combinatorial rectilinear bridge):** Splitting $a_1, a_2$ along the line $\overline{a_1 a_2}$ in two opposite orientations gives a short elementary proof of $\overline{\mathrm{cr}}(K_{2,m,n}) \ge \mathrm{cr}(K_{m+2,n+2}) - mn$ (and the same bound for pseudolinear drawings via Levi's Enlargement Lemma) with no polynomials at all.
- **Remark 4.5 (Sharpness boundary at $l = 2$):** Starting at $l = 3$, the single-grid characteristic 2 construction drops below $H(l,m,n)$ by $z(l)\lfloor mn/2 \rfloor + O(l^3(m+n) + l^4)$, making $l = 2$ the exact tightness threshold.

---

## 2. Repository Layout

- [`paper/paper_k2mn.pdf`](paper/paper_k2mn.pdf) & [`paper/paper_k2mn.tex`](paper/paper_k2mn.tex) — Self-contained 16-page paper (standard journal typography, Table of Contents, notation table, TikZ grid figure, unified vanishing table, zero TeX warnings).
- [`verifiers/verify_k2mn_and_alleven_3axis.py`](verifiers/verify_k2mn_and_alleven_3axis.py) — Optional ~2-second pure-Python stdlib sanity check (zero third-party packages, zero floats, zero `assert`, zero `/tmp` writes): verifies $\dim_{\mathbb{K}} S(2,m,n) = H(2,m,n)$ for $1 \le m, n \le 60$ and constructs $S(2,m,n)$ over $\mathbb{F}_{2^{16}}$ on $21$ explicit optimal and suboptimal straight-line drawings across $K_{2,1,3}$ through $K_{2,5,5}$.
- [`verifiers/verify_selfcontained_v2.py`](verifiers/verify_selfcontained_v2.py) — Optional ~0.3-second pure-Python stdlib sanity check (zero third-party packages, zero floats, zero `/` divisions, zero `assert`, zero `/tmp` writes): corroborates Lemma 2.1 ($496$ cycle-basis pairs on $K_5, K_{3,3}, K_{2,3,3}$ in CW/CCW), Theorem 2.2 (all $42$ boxes $3 \le N \le 14$ over $\mathbb{F}_{2^{16}}$ and $\mathbb{F}_{10^9+7}$ plus Step 1–3 identities), Corollary 4.2(b) (all $900$ pairs $1 \le m, n \le 30$), and Proposition 4.3 ($120$ exact integer straight-line drawings across six $(m,n)$ families).
- `SHA256SUMS` — Exact SHA-256 manifest covering all other release files.
- [`LICENSE`](LICENSE), [`CITATION.cff`](CITATION.cff), `.gitignore` — Dual code/manuscript licensing (MIT for code, scripts, and metadata; CC BY 4.0 for `paper/`).

---

## 3. Integrity Check and Optional Sanity Checks

```bash
# Verify file integrity
shasum -a 256 -c SHA256SUMS

# Optional pure-stdlib finite-field & combinatorial corroboration (Python 3.10+, ~3s total)
python3 -B -O -W error verifiers/verify_k2mn_and_alleven_3axis.py
python3 -B -O -W error verifiers/verify_selfcontained_v2.py
```

---

## 4. License and Citation

MIT License for code and metadata; CC BY 4.0 for `paper/` (see [`LICENSE`](LICENSE) and [`CITATION.cff`](CITATION.cff)).  
Zenodo DOI: [`10.5281/zenodo.24972788`](https://doi.org/10.5281/zenodo.24972788).
