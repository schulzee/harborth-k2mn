# Harborth's Conjecture for $K_{2,m,n}$ via Characteristic-2 Polynomial Isotropy

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24972789.svg)](https://doi.org/10.5281/zenodo.24972789)

**Author:** Thomas Schulze · **Release:** `v1.1.0` (`2026-12-08`)  
[Read the Paper (PDF, 9 pp.)](paper/paper_k2mn.pdf) · [LaTeX Source](paper/paper_k2mn.tex) · [Research Program Hub](https://github.com/schulzee/harborth-research)

> [!NOTE]
> This short paper gives a self-contained, computer-free proof of Harborth's conjecture for $K_{2,m,n}$ conditional on Lemma 3.1, Corollary 3.1, and Theorem 3 of the unrefereed 2026 preprint of Schaefer and Štefankovič (`arXiv:2611.21516v1`).
> The manuscript and optional corroboration script were authored and audited with substantial AI assistance (automated AI referee audit completed; no human mathematician has yet refereed this paper).
> Independent human verification is warmly welcomed.

---

## 1. Main Result

Let $z(k) := \lfloor k/2 \rfloor \lfloor (k-1)/2 \rfloor$, $Z(a,b) := z(a)\,z(b)$, and let $H(l,m,n)$ denote Harborth's conjectured crossing number for complete tripartite graphs.

**Theorem 1.1** *(conditional on Schaefer and Štefankovič 2026, Lemma 3.1, Corollary 3.1, and Theorem 3).* For all integers $m, n \ge 1$,

$$\mathrm{iocr}(K_{2,m,n}) = \mathrm{cr}(K_{2,m,n}) = \overline{\mathrm{cr}}(K_{2,m,n}) = H(2,m,n) = z(m)z(n) + n\,z(m) + m\,z(n) = Z(m+2, n+2) - mn.$$

### Proof Architecture (Pages 2–7, Computer-Free)

1. **Single-Divisor Subspace $S(2,m,n)$:** Embed $E(K_{2,m,n})$ into the $M \times N$ grid $B^+ \times C^+$ ($M = m + 2$, $N = n + 2$) minus the $2 \times 2$ phantom corner $A \times A$, and impose the single shared bidegree $(1,1)$ slice divisor $\Delta(u,v) := (u + t_{a_1})(v + t_{a_2})$ on both $y = s_{a_1}$ and $x = s_{a_2}$.
2. **Exact Dimension (Lemma 2.1):** Fiberwise interpolation gives $\dim_{\mathbb{K}} S(2,m,n) = Z(m+2, n+2) - mn = H(2,m,n)$ identically across all $m, n \ge 1$ (including the four zero-dimensional corners $m, n \in \{1, 2\}$).
3. **Cycle Closure and Isotropy (Lemma 2.2):** Separate-variable Lagrange vanishing, characteristic 2 diagonal phantom cancellation, and off-diagonal / mixed-adjacent annihilation via $\Delta(u,v)$ place the cycle kernel $\Phi_{P,P'}|_{E \times E}$ in $\mathcal{Z}_1 \otimes_{\mathbb{K}} \mathcal{Z}_1$, yielding an isotropic image for $\Omega_D$ in $\mathbb{K}^{T_D}$ via `(F1)–(F3)`.
4. **Ordinary-Row Injectivity Descent (Lemma 2.3):** Testing each ordinary row $j \in B$ against the balanced tournament detector `(F4)` (`[SS26]`, Theorem 3 alone, with no special-row or unbalanced detectors) produces $m > m - 1 = d_x + d_y$ roots of $P(x, u, x, v)$, forcing minimal-degree $(x + y)$ division descent to contradiction.

### Literature and Scope Context

- **Prior unconditional classical subcases:** $K_{2,1,n}, K_{2,2,n}$ (Kleitman 1970 + Harborth 1971); $K_{2,3,n}$ (Asano 1986, *J. Graph Theory* **10**, 1–8); $K_{2,4,n}$ (Ho 2013, *Ars Combinatoria* **109**, 527–537); explicit six-term rectilinear upper bound $\overline{\mathrm{cr}}(K_{l,m,n}) \le H(l,m,n)$ (Gethner–Hogben–Lidický–Pfender–Ruiz–Young 2017, *J. Graph Theory* **84**, Thm. 1.1).
- **Contrast with classical Zarankiewicz reductions:** Our companion release [`schulzee/harborth-k25n-k34n-k355`](https://github.com/schulzee/harborth-k25n-k34n-k355) establishes classical $\mathrm{cr}(K_{2,5,n}) = H(2,5,n)$ for all $n \ge 1$ without invoking `[SS26]` (conditional only on classical $\mathrm{cr}(K_{7,k}) \ge Z(7,k)$).
- **Sharpness boundary at $l = 2$:** Starting at $l = 3$, the single-grid characteristic 2 polynomial subspace drops below $H(l,m,n)$ by $z(l)\lfloor mn/2 \rfloor + O(l^3(m+n) + l^4)$ (with $H(3,4,n) - \dim_{\mathbb{K}} S(3,4,n) = 3n - 2$ for even $n \ge 4$), making $l = 2$ the exact threshold where $z(l) = 0$ and the method is tight for all $m, n \ge 1$.

---

## 2. Repository Layout

- [`paper/paper_k2mn.pdf`](paper/paper_k2mn.pdf) & [`paper/paper_k2mn.tex`](paper/paper_k2mn.tex) — Self-contained 9-page paper (standard journal typography, TikZ grid figure, unified vanishing table, zero TeX warnings).
- [`verifiers/verify_k2mn_and_alleven_3axis.py`](verifiers/verify_k2mn_and_alleven_3axis.py) — Optional ~2-second pure-Python stdlib sanity check (no third-party packages, no floats, no `assert`, no `/tmp` writes): verifies $\dim_{\mathbb{K}} S(2,m,n) = H(2,m,n)$ for $1 \le m, n \le 60$ and constructs $S(2,m,n)$ over $\mathbb{F}_{2^{16}}$ on $21$ explicit optimal and suboptimal straight-line drawings across $K_{2,1,3}$ through $K_{2,5,5}$.
- `SHA256SUMS` — Exact SHA-256 manifest covering all other release files.
- [`LICENSE`](LICENSE), [`CITATION.cff`](CITATION.cff), `.gitignore` — Dual code/manuscript licensing (MIT for code, scripts, and metadata; CC BY 4.0 for `paper/`).

---

## 3. Integrity Check and Optional Sanity Check

```bash
# Verify file integrity
shasum -a 256 -c SHA256SUMS

# Optional ~2s pure-stdlib finite-field corroboration (Python 3.10+, zero dependencies)
python3 -B -O -W error verifiers/verify_k2mn_and_alleven_3axis.py
```

---

## 4. License and Citation

MIT License for code and metadata; CC BY 4.0 for `paper/` (see [`LICENSE`](LICENSE) and [`CITATION.cff`](CITATION.cff)).  
Zenodo DOI: [`10.5281/zenodo.24972789`](https://doi.org/10.5281/zenodo.24972789).
