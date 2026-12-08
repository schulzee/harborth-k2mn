# Harborth's Conjecture for $K_{2,m,n}$ via Characteristic-$2$ Polynomial Isotropy

**Author:** Thomas Schulze  
**Release:** `v1.0.0` (`2026-12-08`) · **Short Paper (5 pp.):** [`paper/paper_k2mn.pdf`](paper/paper_k2mn.pdf) / [`paper/paper_k2mn.tex`](paper/paper_k2mn.tex)  
**Research Program Hub:** [`schulzee/harborth-research`](https://github.com/schulzee/harborth-research)

> **Important Epistemic & AI-Provenance Notice:**
> This short paper proves $\mathrm{iocr}(K_{2,m,n}) = \mathrm{cr}(K_{2,m,n}) = \overline{\mathrm{cr}}(K_{2,m,n}) = H(2,m,n)$ for all $m, n \ge 1$ **100% computer-free**, **conditional solely on Lemma 3.1, Corollary 3.1, and Theorem 3 of the unrefereed 2026 preprint of Schaefer & Štefankovič (`arXiv:2611.21516v1`)**. It requires zero unbalanced detector conjectures and zero external crossing-number tables.
> All proofs, text, and the optional finite-field corroboration script were produced and audited with substantial AI assistance (automated AI referee audit completed). **No human mathematician has yet refereed this paper.** Independent human verification is strongly encouraged.

---

## 1. Main Theorem

For $z(k) := \lfloor k/2 \rfloor \lfloor (k-1)/2 \rfloor$, $Z(a,b) := z(a)\,z(b)$, and Harborth's conjectured complete tripartite crossing number $H(l,m,n)$:

> **Theorem 1.1 (Conditional solely on Schaefer–Štefankovič 2026, Lemma 3.1, Corollary 3.1, and Theorem 3).**  
> For every pair of positive integers $m, n \ge 1$,
> $$\mathrm{iocr}(K_{2,m,n}) = \mathrm{cr}(K_{2,m,n}) = \overline{\mathrm{cr}}(K_{2,m,n}) = H(2,m,n) = z(m)z(n) + n\,z(m) + m\,z(n) = Z(m+2, n+2) - mn.$$

### Proof Architecture (Pages 2–4, Zero Computers)
1. **Single-Divisor Subspace $S(2,m,n)$:** Embed $E(K_{2,m,n})$ into the $(m+2) \times (n+2)$ grid $B^+ \times C^+$ minus the four phantom cells $A \times A$, and impose the single shared bidegree-$(1,1)$ slice divisor $D(u,v) := (u + t_{a_1})(v + t_{a_2})$ on both $y = s_{a_1}$ and $x = s_{a_2}$.
2. **Exact Dimension (Lemma 2.1):** Fiberwise interpolation gives $\dim S(2,m,n) = Z(m+2, n+2) - mn = H(2,m,n)$ identically across all $m, n \ge 1$ (including the four zero-dimensional corners $m, n \in \{1, 2\}$).
3. **Cycle Closure & Isotropy (Lemma 2.2):** Separate-variable Lagrange vanishing, characteristic-$2$ diagonal phantom cancellation, and off-diagonal / mixed-adjacent annihilation via $D(u,v)$ place $H_{P,P'}|_{E \times E} \in Z_1 \otimes Z_1$, yielding an $\Omega_D$-isotropic image in $\mathbb{K}^{T_D}$ via `[SS]` Lemma 3.1 and Corollary 3.1.
4. **Ordinary-Row Injectivity Descent (Lemma 2.3):** Testing ordinary rows $j \in B$ against the balanced tournament detector (`[SS]` Theorem 3 alone — zero special-row or unbalanced detectors!) produces $m > m - 1 = d_x + d_y$ roots of $P(x, u, x, v)$, forcing $(x + y)$ descent to contradiction.

### Literature & Scope Context
- **Prior unconditional classical subcases:** $K_{2,1,n}, K_{2,2,n}$ (Kleitman 1970 + Harborth 1971); $K_{2,3,n}$ (Asano 1986, *J. Graph Theory* **10**, 1–8); $K_{2,4,n}$ (Ho 2013, *Ars Combinatoria* **109**, 527–537); explicit six-term rectilinear upper bound $\overline{\mathrm{cr}}(K_{l,m,n}) \le H(l,m,n)$ (Gethner–Hogben–Lidický–Pfender–Ruiz–Young 2017, *J. Graph Theory* **84**, Thm. 1.1).
- **Contrast with zero-`[SS]` classical Zarankiewicz bridges:** Our companion release [`schulzee/harborth-k25n-k34n-k355`](https://github.com/schulzee/harborth-k25n-k34n-k355) proves all-$n$ classical $\mathrm{cr}(K_{2,5,n}) = H(2,5,n)$ using **zero `[SS]`** (conditional only on classical $\mathrm{cr}(K_{7,k}) \ge Z(7,k)$, and unconditional for $n \le 10$ via Woodall 1993).
- **Sharpness boundary at $l = 2$:** Starting at $l = 3$, the single-grid characteristic-$2$ polynomial space drops below $H(l,m,n)$ by $z(l)\lfloor mn/2 \rfloor + O(l^3(m+n) + l^4)$, making $l = 2$ the exact threshold where $z(l) = 0$ and the method is tight.

---

## 2. Repository Layout

- `paper/paper_k2mn.tex` & `paper/paper_k2mn.pdf` — Self-contained 5-page short paper (zero warnings).
- `verifiers/verify_k2mn_and_alleven_3axis.py` — **Optional** 3-second pure-Python stdlib sanity check (zero third-party packages, zero floats, zero `assert`, zero `/tmp` writes): verifies $\dim S(2,m,n) = H(2,m,n)$ for $1 \le m, n \le 60$ and constructs $S(2,m,n)$ over $\mathbb{F}_{2^{16}}$ on $21$ explicit optimal and suboptimal good straight-line drawings of $K_{2,1,3}, K_{2,2,3}, K_{2,3,3}, K_{2,3,4}, K_{2,4,4}, K_{2,4,5}, K_{2,5,5}$ (note: the proof of Theorem 1.1 itself is 100% computer-free).
- `SHA256SUMS` — Exact SHA-256 manifest covering all other release files.
- `LICENSE`, `CITATION.cff`, `.gitignore` — Separate code/manuscript licensing (MIT for code/scripts/metadata; CC BY 4.0 for `paper/`).

---

## 3. Integrity Check & Optional Sanity Check

```bash
# Verify file integrity
shasum -a 256 -c SHA256SUMS

# Optional ~3s pure-stdlib finite-field corroboration (Python 3.10+, zero dependencies)
python3 -B -O -W error verifiers/verify_k2mn_and_alleven_3axis.py
```

---

## 4. License & Citation

MIT License for code and metadata; CC BY 4.0 for `paper/` (see [`LICENSE`](LICENSE) and [`CITATION.cff`](CITATION.cff)).
