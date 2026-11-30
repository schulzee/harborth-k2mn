# The crossing number of $K_{2,m,n}$: Harborth's conjecture for a part of size two and asymptotic lower bounds for $K_{n,n,n}$

AI-generated; not checked by a human mathematician; version 1.4; see Section 1.4. 2026-11-30.

## Abstract

Let $z(k)=\lfloor k/2\rfloor\lfloor (k-1)/2\rfloor$ and $Z(M,N)=z(M)z(N)$. We prove that the crossing number of the complete tripartite graph $K_{2,m,n}$ is $Z(m+2,n+2)-mn$ for all $m,n\ge 1$. This is the value that Harborth conjectured in 1971. The same value holds for the independent odd crossing number, and thus for all crossing number variants between the two. We also prove that the independent odd crossing number of $K_{1,m,n}$ is $Z(m+1,n+1)-\lfloor m/2\rfloor\lfloor n/2\rfloor$. The proof adapts the polynomial method of the 2026 proofs of the Harary–Hill and Zarankiewicz conjectures, in the form given by Schaefer and Štefankovič (arXiv:2611.21516). We use a labelling of the edges of $K_{l,m,n}$ by the cells of an $(m+l)\times(n+l)$ grid, together with a space of polynomials that vanish on prescribed planes. For $K_{3,m,n}$ we obtain a lower bound within an additive error asymptotic to $mn/2$ of Harborth's bound as both outer parts grow. For balanced tripartite graphs seven-vertex certificates give $\liminf_{n\to\infty}\operatorname{cr}(K_{n,n,n})/A(n,n,n)\ge c_0$, or $\ge c_1$ with the global bipartite lower bound for $K_{n,2n}$, where $c_0\approx0.941254$ and $c_1\approx0.958150$ (Theorem 11.5). For a part of size four we bound the additive deficit by $mn+O(m+n)$. **Status.** The proof was found and written by AI agents and checked by AI referees only. It depends on two statements of the unrefereed preprint arXiv:2611.21516; complete proofs of both statements are reproduced in the appendix. We found no earlier proof of the main theorem (search of 2026-11-30).

## 1. Introduction

### 1.1 The problem

Take three groups of points in the plane, with $l$, $m$ and $n$ points. Join each two points from different groups by a curve. Points of the same group are not joined. What is the smallest possible number of crossings of the curves? This number is the *crossing number* $\operatorname{cr}(K_{l,m,n})$ of the complete tripartite graph $K_{l,m,n}$.

For two groups this is Turán's brick factory problem. Zarankiewicz [Zar] gave a drawing of $K_{m,n}$ with $Z(m,n)$ crossings and a proof of optimality that has a gap (see [Guy]). For the complete graph $K_n$ the corresponding conjecture is due to Harary and Hill [HH]. Harborth [Har] gave drawings of all complete multipartite graphs and conjectured that they are optimal. For three groups his number is

```math
A(n_1,n_2,n_3)=\sum_{i=1}^{3}\Bigl(z(n_j)z(n_k)+z(n_i)\Bigl\lfloor\frac{n_jn_k}{2}\Bigr\rfloor\Bigr),\qquad \lbrace j,k\rbrace=\lbrace 1,2,3\rbrace\setminus\lbrace i\rbrace .
```

This form of the bound, with a straight-line drawing with at most that many crossings, is in the paper of Gethner, Hogben, Lidický, Pfender, Ruiz and Young [GHLPRY]. For $l=1$ and $l=2$ it reads $A(1,m,n)=Z(m+1,n+1)-\lfloor m/2\rfloor\lfloor n/2\rfloor$ and $A(2,m,n)=Z(m+2,n+2)-mn$ (Lemma 7.1).

*Exact values before 2026.* Proofs for infinite families were known only when two parts are small: $K_{1,2,n}$ and conditional results for $K_{1,m,n}$ (Ho [Ho08]), $K_{2,2,n}$ (Klešč and Schrötter [KS]), $K_{1,3,n}$ and $K_{2,3,n}$ (Asano [Asa]), $K_{1,4,n}$ (Huang and Zhao [HZ]), $K_{2,4,n}$ (Ho [Ho13]); see the survey [CHN, Section 2.1]. Ho [Ho08] and Yang and Wang [YW] proved that Zarankiewicz's conjecture implies Harborth's value for $\operatorname{cr}(K_{1,m,n})$. Gethner et al. [GHLPRY] proved $\operatorname{cr}(K_{n,n,n})\ge 0.666\thinspace A(n,n,n)$ for large $n$.

*The year 2026.* Two preprints of OpenAI, dated 23 September 2026, give proofs of the Harary–Hill conjecture [OAIa] and of Zarankiewicz's conjecture [OAIb] by a new polynomial method over a field of characteristic 2. Balko [Bal] and Salazar [Sal] wrote expositions of the proof for complete graphs. Schaefer and Štefankovič [SS] gave self-contained proofs of both results in a stronger form, for the independent odd crossing number. In their list of open questions they write: “Can the edge chain approach be adapted to prove Harborth's conjecture? The case $k=3$ would be a good starting point.” This paper answers the question for complete tripartite graphs with a part of size $1$ or $2$.

### 1.2 Results

A *drawing* and the crossing numbers $\operatorname{cr}$ and $\operatorname{iocr}$ are defined in Section 2. We have $\operatorname{iocr}(G)\le\operatorname{cr}(G)$ for every graph $G$.

**Theorem 1.1 (a part of size one).**
For all $m,n\ge 1$,

```math
\operatorname{iocr}(K_{1,m,n})=\operatorname{cr}(K_{1,m,n})=Z(m+1,n+1)-\Bigl\lfloor\frac m2\Bigr\rfloor\Bigl\lfloor\frac n2\Bigr\rfloor .
```

**Theorem 1.2 (a part of size two; Harborth's conjecture for $K_{2,m,n}$).**
For all $m,n\ge 1$,

```math
\operatorname{iocr}(K_{2,m,n})=\operatorname{cr}(K_{2,m,n})=Z(m+2,n+2)-mn .
```

<!-- end -->

Both theorems are proved modulo the two statements of [SS] that are named in Section 1.4; their proofs are in Appendix A. The proofs do not use Zarankiewicz's conjecture.

**Corollary 1.3 (other crossing numbers).**
Let $G$ be $K_{1,m,n}$ or $K_{2,m,n}$. Every graph parameter $\varphi$ with $\operatorname{iocr}(G)\le\varphi(G)\le\operatorname{cr}(G)$ has the value of Theorem 1.1 or 1.2 on $G$. This applies to the odd crossing number, the pair crossing number, the algebraic crossing number, and to their variants in which crossings of adjacent edges are forbidden or not counted (see [PT], [Sch], [SS, Section 2]).

**Corollary 1.4 (the 4-partite graphs $K_{1,1,m,n}$; conditional).**
Assume the three lower bounds of Yang, Lu, Chen and Yang [YLCY, Theorems 1, 2 and 3], Harborth's upper bound [Har] for $K_{1,1,m,n}$, and $\operatorname{cr}(K_{p,q})=Z(p,q)$ for all $p,q$ ([OAIb]; [SS, Theorem 2]). Then, for all $m,n\ge 1$,

```math
\operatorname{cr}(K_{1,1,m,n})=Z(m+2,n+2)-mn+\Bigl\lfloor\frac m2\Bigr\rfloor\Bigl\lfloor\frac n2\Bigr\rfloor .
```

<!-- end -->

The proof of Corollary 1.4 is in Section 7.3. It uses Theorems 1.1 and 1.2 for the ordinary crossing number.

### 1.3 What is new and what is not

- *Not new:* the ordinary crossing number in Theorem 1.1. Given Zarankiewicz's formula, it follows from the inequalities of Ho [Ho08] and of Yang and Wang [YW]; Section 7.4 has the computation. Zarankiewicz's formula is the result of [OAIb] and of [SS, Theorem 2]. Our proof of Theorem 1.1 is direct and does not use these results.
- *We found no earlier proof* (search of 2026-11-30, see the file `STATUS.md` of the repository) of Theorem 1.2, for $\operatorname{cr}$ and for $\operatorname{iocr}$, and of the statement on $\operatorname{iocr}$ in Theorem 1.1. For $\min(m,n)\le 4$ the value of $\operatorname{cr}(K_{2,m,n})$ is in the literature that Section 1.1 names. The first case that we did not find there is $K_{2,5,5}$, with the value $56$. We know no derivation of Theorem 1.2 from Zarankiewicz's formula.
- *Not new as a value:* Corollary 1.4. The formula is Harborth's conjecture for $K_{1,1,m,n}$. The reduction is that of [YLCY]; we prove their hypothesis on $K_{2,m,n}$ (Theorem 1.2) and correct one intermediate value. Shanthini and Babujee [SB] state $\operatorname{cr}(K_{1,1,m,n})=\operatorname{cr}(K_{m+2,n+2})+\lfloor m/2\rfloor\lfloor n/2\rfloor-mn$, which gives the same value; the survey [CHN, Section 1.1 and Theorem 2.9] marks that result as one from a journal without reliable peer review. We did not read [SB].
- *The method is not ours.* The pairing, the cycle identity, the localization at a vertex, the descent and the dimension argument are those of [OAIa], [OAIb] and [SS]. Sections 5 and 6 follow the proof of [SS, Theorem 2] step by step. New are the labelling of Section 3 and the spaces of Section 4.

A search cannot exclude unpublished or unindexed work. We make no claim of priority.

### 1.4 Origin and status of this text

**This paper is AI-generated.** The proof for a part of size two was found and written by AI agents (Claude, Anthropic). It was refereed by an AI agent of a different model family (GPT-6.2 Astra, OpenAI), which derived the argument again and reported three repairs. The repairs are applied in this text (the exact hypothesis of Lemma 2.2; the domain of the evaluation map in Section 6; the computation in Section 7.3). A second AI referee (Claude), which did not read the first report, wrote the proof again and found no error; its points on the presentation are applied (Lemma 3.1, the remark after the table in Section 3, Remarks 8.3 and 8.4). **No human mathematician has checked the proof.**

The part of size two received three AI referee passes, including a final check of the revised text. Section 8 (Theorem A) had one AI writer and one AI referee from another model family. It has no second independent rewrite or human review.

**Dependence on unrefereed work of 2026.** The proofs of Theorems 1.1 and 1.2 use two statements of the preprint [SS] (arXiv:2611.21516, version 1 of 16 November 2026), which is not refereed:

- (a) the intersection pairing and its cycle identity, [SS, Lemma 3.1 and Corollary 3.1]; here Lemma 2.1;
- (b) the local detector, [SS, Theorem 3 and Corollary 4.1]; here Lemma 2.2.

Complete proofs of both statements are reproduced in Appendix A, with attribution. We use the full degree box of [SS, Theorem 3] for both parities of the node count $N$. The bipartite proof in [SS, Section 9] uses odd $N$. The complete-graph proof in [SS, Section 5] uses $N=2s$ at a vertex of $K_{2s+1}$, with degree at most $s-2$ in both variables of the polynomial to be detected. With Appendix A the proofs of Theorems 1.1 and 1.2 are self-contained, except for the upper bound, which is the published theorem [GHLPRY, Theorem 1.1] (and [Har]). The theorems do not depend on [OAIa], [OAIb], [Bal] or [Sal]. Corollary 1.4 has more hypotheses: an unrefereed preprint of 2022 and Zarankiewicz's formula.

Programs that test each step on explicit drawings are in the directory `programs/` of the repository (Section 9). These example tests are separate from the exhaustive computations in Section 11.

### 1.5 The method in brief

A drawing $D$ of a graph defines a bilinear form $R_D$ over $\mathbb F_2$ on edge chains. It records the parity of the crossings of independent edges, and it vanishes on pairs of cycles (Lemma 2.1). For $K_{M,N}$ the edges are the cells of an $M\times N$ grid. A polynomial $H(x,u,y,v)$ of small degree, evaluated at pairs of cells and multiplied by Lagrange weights, gives a tensor of cycles; so the sum of its values over all pairs of edges, weighted by $R_D$, is zero. If the polynomial is chosen so that it vanishes at all pairs of adjacent edges, the sum runs over the pairs of independent edges that cross an odd number of times. This gives an isotropic space of functions on these pairs, and the dimension of the space bounds their number from below.

For $K_{l,m,n}$ we use the grid with $m+l$ rows and $n+l$ columns: each vertex of the small class $A$ is a row and a column. The $l^2$ cells in the corner $A\times A$ are not edges. In the boundary computation the diagonal cells of the corner appear twice and cancel in characteristic 2. The other cells of the corner, and the pairs of edges that are adjacent through a vertex of $A$, must be killed by vanishing conditions on the polynomials. For $l\le 2$ these conditions cost exactly the difference between $Z(m+l,n+l)$ and Harborth's number.

## 2. Drawings, crossing numbers and three tools

### 2.1 Definitions

All graphs are finite and simple. A *drawing* $D$ of a graph $G$ in the plane represents the vertices by distinct points and each edge by a simple piecewise linear arc between its end vertices, such that: the interior of each edge avoids every vertex; two edges have finitely many common points; each common point of two edges that is not a common end vertex is a crossing (the edges cross transversally there); no three edges cross in one point. Adjacent edges can cross, and two edges can cross several times. This is the class of drawings of [SS, Section 2], with simple piecewise linear arcs. For finite drawings in general position, one can smooth each transverse self-crossing in a disk disjoint from the other edges. Of the two smoothings, choose the one that keeps a single arc between the original endpoints. This preserves every crossing with another edge. The finite plane graph obtained by subdividing at crossings admits a piecewise linear realization with the same rotations.

Let $\operatorname{cr}_D(e,f)$ be the number of crossings of the edges $e\ne f$. Then $\operatorname{cr}(D)=\sum_{\lbrace e,f\rbrace}\operatorname{cr}_D(e,f)$ and $\operatorname{cr}(G)=\min_D\operatorname{cr}(D)$. Two edges are *independent* if they have no common end vertex. The number $\operatorname{iocr}(D)$ is the number of unordered pairs $\lbrace e,f\rbrace$ of independent edges with $\operatorname{cr}_D(e,f)$ odd, and $\operatorname{iocr}(G)=\min_D\operatorname{iocr}(D)$ is the *independent odd crossing number*. Since $\operatorname{iocr}(D)\le\operatorname{cr}(D)$ for every drawing, $\operatorname{iocr}(G)\le\operatorname{cr}(G)$.

For a field $K$ of characteristic 2 let $C_1(G;K)$ be the vector space with the edges of $G$ as a basis, and let $\partial(vw)=v+w$. The kernel $Z_1(G;K)$ of $\partial$ is the *cycle space*. The matrix of $\partial$ has entries in $\mathbb F_2$, so $Z_1(G;K)$ is spanned by $Z_1(G;\mathbb F_2)$.

The *rotation* at a vertex $v$ of a drawing is the counter-clockwise cyclic order of the edges at $v$. A *cut* of the rotation is a linear order $\prec_v$ of the edges at $v$ that is obtained from the rotation by the choice of a first edge.

### 2.2 The pairing

The first tool is a bilinear form that a drawing defines on the edge chains.

**Lemma 2.1 (pairing; [SS, Lemma 3.1 and Corollary 3.1]).**
Let $D$ be a drawing of a graph $G$, and let a cut $\prec_v$ be chosen at each vertex $v$. Let $R=R_D$ be the bilinear form on $C_1(G;\mathbb F_2)$ with

- (a) $R(e,f)=\operatorname{cr}_D(e,f) \bmod 2$ if $e,f$ are independent;
- (b) $R(e,f)=\operatorname{cr}_D(e,f)+[e\prec_v f] \bmod 2$ if $e\ne f$ have the common end vertex $v$;
- (c) $R(e,e)=1$.

Then $R(z,z')=0$ for all cycles $z,z'\in Z_1(G;\mathbb F_2)$.

<!-- end -->

Here $[e\prec_v f]$ is $1$ if $e\prec_v f$ and $0$ if not. The proof is in Appendix A.1. We use these consequences. By (a), $R(e,f)=R(f,e)$ for independent edges. By (b), $R(e,f)+R(f,e)=1$ for adjacent edges $e\ne f$. We extend $R$ bilinearly to $C_1(G;K)$ for a field $K\supseteq\mathbb F_2$; then $R(z,z')=0$ for all $z,z'\in Z_1(G;K)$. Let

```math
T_D=\lbrace (e,f): e,f \text{ independent edges},\ R_D(e,f)=1\rbrace .
```

The set $T_D$ of ordered pairs is symmetric, and $\lvert T_D\rvert=2\operatorname{iocr}(D)$.

### 2.3 The local detector

A *tournament* on a finite set $I$ is a matrix $L=(L_{pq})_{p,q\in I}$ **with entries in $\mathbb F_2$** such that $L_{pq}+L_{qp}=1$ for all $p\ne q$. There is no condition on the diagonal.

**Lemma 2.2 (local detector; [SS, Theorem 3 and Corollary 4.1]).**
Let $N\ge 3$, let $w_1,\dots,w_N$ be algebraically independent over $\mathbb F_2$, and let $K$ be a field that contains $\mathbb F_2(w_1,\dots,w_N)$. Put $\lambda_p=\prod_{q\ne p}(w_p+w_q)^{-1}$, $d_1=\lceil (N-3)/2\rceil$ and $d_2=\lfloor (N-3)/2\rfloor$. Let $L$ be a tournament on $\lbrace 1,\dots,N\rbrace$, and let $(e_1,e_2)$ be $(d_1,d_2)$ or $(d_2,d_1)$. Let $F\in K[u,v]$ have degree at most $e_1$ in $u$ and at most $e_2$ in $v$. If

```math
\sum_{p\ne q}L_{pq}\lambda_p\lambda_q(w_p+w_q)F(w_p,w_q)Q(w_p,w_q)=0
```

for all $Q\in K[u,v]$ of degree at most $e_2$ in $u$ and at most $e_1$ in $v$, then $F=0$.

<!-- end -->

The proof is in Appendix A.2. The hypothesis that the entries of $L$ are in $\mathbb F_2$ is necessary: the statement is false for some matrices with $L_{pq}+L_{qp}=1$ and entries in a larger field (Remark A.7). In this paper $L$ is always a matrix of values of the form $R_D$ on edges, so its entries are in $\mathbb F_2$.

### 2.4 Lagrange weights

The third tool is elementary.

**Lemma 2.3 (Lagrange).**
Let $x_1,\dots,x_k$ be distinct elements of a field of characteristic 2 and $\omega_i=\prod_{h\ne i}(x_i+x_h)^{-1}$. Then $\sum_i\omega_ig(x_i)=0$ for every polynomial $g$ of degree at most $k-2$ with coefficients in that field, and $\sum_i\omega_ix_i^{k-1}=1$.

*Proof.* For a polynomial $g$ of degree at most $k-1$, Lagrange interpolation gives $g(x)=\sum_i\omega_ig(x_i)\prod_{h\ne i}(x+x_h)$. Compare the coefficients of $x^{k-1}$. ∎

## 3. The grid model of $K_{l,m,n}$

Let $l\in\lbrace 1,2\rbrace$ and $G=K_{l,m,n}$ with the classes $A$, $B$, $C$ of sizes $l$, $m$, $n$. Put $M=m+l$ and $N=n+l$. For $l=1$ we write $A=\lbrace a\rbrace$. For $l=2$ we write $A=\lbrace a,a'\rbrace$; the order of the two vertices is fixed.

**Rows, columns, cells.** Let $B^+=B\sqcup A$ be the set of *rows* and $C^+=C\sqcup A$ the set of *columns*; two disjoint copies of $A$ are used. Let $K$ be the field of rational functions over $\mathbb F_2$ in $M+N$ independent variables $U_i$ ($i\in B^+$) and $W_j$ ($j\in C^+$). We write $s_a=U_a$ and $t_a=W_a$ for $a\in A$, and for $l=2$ also $s=s_a$, $s'=s_{a'}$, $t=t_a$, $t'=t_{a'}$. Each edge $e$ of $G$ gets a row $\rho(e)$ and a column $\kappa(e)$:

<!-- tex-cols: |l|l|l|l| -->
| edge $e$ | row $\rho(e)$ | column $\kappa(e)$ | point $(U_e,W_e)$ |
|---|---|---|---|
| $pc$ with $p\in B$, $c\in C$ | $p$ | $c$ | $(U_p,W_c)$ |
| $ac$ with $a\in A$, $c\in C$ | $a$ | $c$ | $(s_a,W_c)$ |
| $pa$ with $p\in B$, $a\in A$ | $p$ | $a$ | $(U_p,t_a)$ |

We put $U_e=U_{\rho(e)}$ and $W_e=W_{\kappa(e)}$. The map $e\mapsto(\rho(e),\kappa(e))$ is a bijection from $E(G)$ to the set of cells $B^+\times C^+$ without the corner $A\times A$. The cells $(a,a)$ of the corner are the *loop cells*. For $l=2$ the cells $(a,a')$ and $(a',a)$ are the *phantom cells*; their points are $(s,t')$ and $(s',t)$.

The model has this origin: $K_{l,m,n}$ is obtained from $K_{M,N}$ if, for each $a\in A$, the row vertex $a$ and the column vertex $a$ are identified, and all edges from a row copy of $A$ to a column copy of $A$ are deleted. This is a motivation only. No drawing is contracted, and no drawing of $K_{M,N}$ is used. All statements below are about $G$ and one drawing of $G$.

**Weights.** Let $\beta_i=\prod_{h\in B^+,h\ne i}(U_i+U_h)^{-1}$ for $i\in B^+$ and $\gamma_j=\prod_{h\in C^+,h\ne j}(W_j+W_h)^{-1}$ for $j\in C^+$. The weight of an edge is $\operatorname{wt}(e)=\beta_{\rho(e)}\gamma_{\kappa(e)}\ne 0$. For a polynomial $H\in K[x,u,y,v]$ and edges $e,f$ we write $H(e,f)=H(U_e,W_e,U_f,W_f)$.

**Lemma 3.1 (incidence).**
(1) The edges at $p\in B$ are the edges with row $p$; their columns are the elements of $C^+$, each once. The edges at $c\in C$ are the edges with column $c$; their rows are the elements of $B^+$, each once. The edges at $a\in A$ are the edges with row $a$ (their columns are the elements of $C$, each once) and the edges with column $a$ (their rows are the elements of $B$, each once).
(2) Two distinct edges $e,f$ are adjacent if and only if they have the same row, or the same column, or, for some $a\in A$, one of them has the row $a$ and the other has the column $a$.
(3) If $e,f$ are independent, then $U_e\ne U_f$ and $W_e\ne W_f$.

*Proof.* (1) is read from the table. (2) A common end vertex in $B$ is a common row, and a common end vertex in $C$ is a common column. Two distinct edges at $a\in A$ are $ac,ac'$ (same row), or $pa,qa$ (same column), or $ac,qa$ (the third case). The converse follows from (1). (3) follows from (2). ∎

We call a pair of edges $\lbrace ac,qa\rbrace$ with $a\in A$, $c\in C$, $q\in B$ a *mixed pair at $a$*. A mixed pair is a pair of adjacent edges with different rows and different columns. For such a pair the values $R(e,f)$ and $R(f,e)$ are two bits with the sum $1$, and nothing more is known. For each mixed pair, the conditions of Section 4 force vanishing in one specified order of its two edges.

**Lemma 3.2 (cycle identity).**
Let $H\in K[x,u,y,v]$ have degree at most $M-2$ in $x$ and in $y$, and at most $N-2$ in $u$ and in $v$. If $l=2$, assume the four identities

```math
H(s,t',y,v)=0,\qquad H(s',t,y,v)=0,\qquad H(x,u,s,t')=0,\qquad H(x,u,s',t)=0 .
```

Then for every drawing $D$ of $G$ and every choice of the cuts,

```math
\sum_{e,f\in E(G)}\operatorname{wt}(e)\operatorname{wt}(f)H(e,f)R_D(e,f)=0 ,
```

where the sum is over all ordered pairs of edges, the pairs with $e=f$ included.

*Proof.* Let $\tau_{ef}=\operatorname{wt}(e)\operatorname{wt}(f)H(e,f)$. We show first that for each edge $f$ the chain $z_f=\sum_e\tau_{ef}\thinspace e$ is a cycle. Fix $f$ and put $h(x,u)=H(x,u,U_f,W_f)$. The polynomial $h$ has degree at most $M-2$ in $x$ and at most $N-2$ in $u$, and for $l=2$ it vanishes at the two phantom points. Up to the factor $\operatorname{wt}(f)$, the coefficient of $\partial z_f$ at a vertex is as follows, by Lemma 3.1 (1).

At $p\in B$: $\beta_p\sum_{j\in C^+}\gamma_jh(U_p,W_j)$. This is $0$ by Lemma 2.3 for the $N$ elements $W_j$.

At $c\in C$: $\gamma_c\sum_{i\in B^+}\beta_ih(U_i,W_c)$. This is $0$ by Lemma 2.3 for the $M$ elements $U_i$.

At $a\in A$: $\beta_a\sum_{c\in C}\gamma_ch(s_a,W_c)+\gamma_a\sum_{p\in B}\beta_ph(U_p,t_a)$. By Lemma 2.3 for all of $C^+$ and for all of $B^+$, and since the characteristic is 2,

```math
\sum_{c\in C}\gamma_ch(s_a,W_c)=\sum_{b\in A}\gamma_bh(s_a,t_b),\qquad \sum_{p\in B}\beta_ph(U_p,t_a)=\sum_{b\in A}\beta_bh(s_b,t_a).
```

So the coefficient at $a$ is

```math
\beta_a\gamma_ah(s_a,t_a)+\gamma_a\beta_ah(s_a,t_a)+\sum_{b\in A,\ b\ne a}\bigl(\beta_a\gamma_bh(s_a,t_b)+\gamma_a\beta_bh(s_b,t_a)\bigr).
```

The first two terms belong to the loop cell $(a,a)$; they are equal and cancel. For $l=1$ there are no other terms. For $l=2$ the other terms are values of $h$ at the phantom points, and they are $0$. So $z_f$ is a cycle. In the same way, with the hypotheses on the last two variables, $\sum_f\tau_{ef}\thinspace f$ is a cycle for each edge $e$.

Now let $z_1,\dots,z_r$ be a basis of the space spanned by the chains $z_f$ (the column space of the matrix $\tau$). It consists of cycles. There are unique chains $y_1,\dots,y_r$ with $\tau_{ef}=\sum_k(z_k)_e(y_k)_f$ for all $e,f$. Each $y_k$ is a linear combination of rows of $\tau$, because the $z_k$ are linearly independent; so each $y_k$ is a cycle. Hence $\sum_{e,f}\tau_{ef}R(e,f)=\sum_kR(z_k,y_k)=0$ by Lemma 2.1. ∎

## 4. The polynomial spaces

**Degrees.** Let

```math
d_x=\Bigl\lceil\frac{M-3}{2}\Bigr\rceil,\qquad d_y=\Bigl\lfloor\frac{M-3}{2}\Bigr\rfloor,\qquad d_u=\Bigl\lfloor\frac{N-3}{2}\Bigr\rfloor,\qquad d_v=\Bigl\lceil\frac{N-3}{2}\Bigr\rceil .
```

So $d_x+d_y=M-3$ and $d_u+d_v=N-3$. Let $\mathcal P$ be the space of all $P\in K[x,u,y,v]$ of degree at most $d_x,d_u,d_y,d_v$ in $x,u,y,v$; $\mathcal P=0$ if a bound is negative. For odd $M=2k+1$ we have $d_x=d_y=k-1$, and for even $M=2k$ we have $d_x=k-1$, $d_y=k-2$. In both cases $(d_x+1)(d_y+1)=z(M)$. The same holds for $N$ with $d_v,d_u$. Hence

```math
\dim\mathcal P=(d_x+1)(d_y+1)(d_u+1)(d_v+1)=Z(M,N).
```

A bound is negative only if $M=2$ or $N=2$, and then $Z(M,N)=0$. Let $(\sigma P)(x,u,y,v)=P(y,v,x,u)$.

**Definition 4.1 (the space $S$).** For $l=1$,

```math
S=\lbrace P\in\mathcal P:\ P(s_a,u,y,t_a)=0\rbrace .
```

For $l=2$, $S$ is the space of all $P\in\mathcal P$ with

```math
\text{(i)}\ P(s',t,y,v)=0,\qquad \text{(ii)}\ P(x,u,s,t')=0,\qquad \text{(iii)}\ P(x,t,s,v)=0,\qquad \text{(iv)}\ P(s',u,y,t')=0 .
```

Each condition is an identity of polynomials in the two free variables.

The meaning of the conditions for $l=2$: by (i), $P$ vanishes if the first edge is replaced by the phantom cell $(a',a)$; by (ii), $P$ vanishes if the second edge is replaced by the phantom cell $(a,a')$; by (iii), $P(e,f)=0$ if $e$ has the column $a$ and $f$ has the row $a$; by (iv), $P(e,f)=0$ if $e$ has the row $a'$ and $f$ has the column $a'$. The two vertices of $A$ are treated in opposite ways. This asymmetry is necessary for the count of the next lemma (Remark 8.2).

**Lemma 4.2 (dimension).**
For $l=1$, $\dim S=Z(m+1,n+1)-\lfloor m/2\rfloor\lfloor n/2\rfloor$. For $l=2$, $\dim S=Z(m+2,n+2)-mn$.

*Proof.* If $\mathcal P=0$, then $l=1$ and $m=1$ or $n=1$, and both sides are $0$. Let all four bounds be non-negative. A translation of the variables, $P(x,u,y,v)\mapsto P(x+\xi,u+\eta,y+\zeta,v+\theta)$ with $\xi,\eta,\zeta,\theta\in K$, is a linear automorphism of $\mathcal P$.

Let $l=1$ and $\tilde P(x,u,y,v)=P(x+s_a,u,y,v+t_a)$. The condition on $P$ is $\tilde P(0,u,y,0)=0$. It says that the coefficient of $x^\alpha u^\beta y^\gamma v^\delta$ in $\tilde P$ is $0$ whenever $\alpha=0$ and $\delta=0$. These are $(d_u+1)(d_y+1)$ coefficients. Now $d_u+1=\lfloor (N-1)/2\rfloor=\lfloor n/2\rfloor$ and $d_y+1=\lfloor (M-1)/2\rfloor=\lfloor m/2\rfloor$. So exactly $\lfloor m/2\rfloor\lfloor n/2\rfloor$ coefficients are $0$, the others are free, and $\dim S=Z(M,N)-\lfloor m/2\rfloor\lfloor n/2\rfloor$.

Let $l=2$ and $\tilde P(x,u,y,v)=P(x+s',u+t,y+s,v+t')$. Each variable has one prescribed value in the conditions (i) to (iv): $x=s'$, $u=t$, $y=s$, $v=t'$. So the conditions are $\tilde P(0,0,y,v)=0$, $\tilde P(x,u,0,0)=0$, $\tilde P(x,0,0,v)=0$, $\tilde P(0,u,y,0)=0$. They say that the coefficient of $x^\alpha u^\beta y^\gamma v^\delta$ in $\tilde P$ is $0$ in the cases $\alpha=\beta=0$; $\gamma=\delta=0$; $\beta=\gamma=0$; $\alpha=\delta=0$. The union of the four cases is: ($\alpha=0$ or $\gamma=0$) and ($\beta=0$ or $\delta=0$). The number of pairs $(\alpha,\gamma)$ with $\alpha=0$ or $\gamma=0$ is $(d_y+1)+(d_x+1)-1=M-2=m$. The number of pairs $(\beta,\delta)$ with $\beta=0$ or $\delta=0$ is $d_u+d_v+1=N-2=n$. So exactly $mn$ coefficients are $0$, the others are free, and $\dim S=Z(M,N)-mn$. ∎

For the lower bounds the inequality $\dim S\ge\dots$ is sufficient. Written out for $m=2\mu+\epsilon$ and $n=2\nu+\delta$ with $\epsilon,\delta\in\lbrace 0,1\rbrace$, the dimensions are:

<!-- tex-cols: |c|l|l| -->
| $(\epsilon,\delta)$ | $\dim S$ for $l=1$ | $\dim S$ for $l=2$ |
|---|---|---|
| $(0,0)$ | $\mu^2\nu^2-\mu\nu$ | $\mu(\mu+1)\nu(\nu+1)-4\mu\nu$ |
| $(0,1)$ | $\mu^2\nu(\nu+1)-\mu\nu$ | $\mu(\mu+1)(\nu+1)^2-2\mu(2\nu+1)$ |
| $(1,0)$ | $\mu(\mu+1)\nu^2-\mu\nu$ | $(\mu+1)^2\nu(\nu+1)-2\nu(2\mu+1)$ |
| $(1,1)$ | $\mu(\mu+1)\nu(\nu+1)-\mu\nu$ | $(\mu+1)^2(\nu+1)^2-(2\mu+1)(2\nu+1)$ |

## 5. Injectivity

**Lemma 5.1 (injectivity).**
Let $D$ be a drawing of $G=K_{l,m,n}$, $l\in\lbrace 1,2\rbrace$, and let $P\in S$. If $P(e,f)=0$ for all $(e,f)\in T_D$, then $P=0$.

*Proof.* If $\mathcal P=0$ there is nothing to prove. So let $M\ge 3$ and $N\ge 3$. Assume that the lemma is false, and let $P\ne 0$ be a counterexample with the smallest degree in $x$.

*Step 1: localization at a vertex $j\in B$.* The set $B^+\setminus\lbrace j\rbrace$ has $M-1$ elements. Put $k_1=M-2-d_x=\lfloor (M-1)/2\rfloor\ge 1$ and $k_2=M-2-d_y=\lceil (M-1)/2\rceil\ge 1$; then $k_1+k_2=M-1$. Choose a partition $B^+\setminus\lbrace j\rbrace=J_1\sqcup J_2$ with $\lvert J_1\rvert=k_1$, $\lvert J_2\rvert=k_2$ and

- $a\in J_2$ if $l=1$;
- $a\in J_1$ and $a'\in J_2$ if $l=2$.

Let

```math
\mathcal U(x)=\prod_{h\in J_1}\frac{x+U_h}{U_j+U_h},\qquad \mathcal V(y)=\prod_{h\in J_2}\frac{y+U_h}{U_j+U_h}.
```

Then $\mathcal U(U_i)\mathcal V(U_i)=0$ for $i\in B^+$, $i\ne j$, and $\mathcal U(U_j)\mathcal V(U_j)=1$. Let $Q\in K[u,v]$ be an arbitrary polynomial of degree at most $d_v$ in $u$ and at most $d_u$ in $v$, and let

```math
H(x,u,y,v)=P(x,u,y,v)\thinspace(u+v)\thinspace\mathcal U(x)\thinspace\mathcal V(y)\thinspace Q(u,v).
```

The degree of $H$ is at most $d_x+k_1=M-2$ in $x$, at most $d_y+k_2=M-2$ in $y$, and at most $d_u+1+d_v=N-2$ in $u$ and in $v$. For $l=2$ the four identities of Lemma 3.2 hold: $H(s,t',y,v)=0$ because $\mathcal U(s)=0$; $H(s',t,y,v)=0$ by (i); $H(x,u,s,t')=0$ by (ii); $H(x,u,s',t)=0$ because $\mathcal V(s')=0$. So Lemma 3.2 gives $\sum_{e,f}\operatorname{wt}(e)\operatorname{wt}(f)H(e,f)R(e,f)=0$. We go through the ordered pairs $(e,f)$ with Lemma 3.1 (2).

- $e=f$, or $e\ne f$ with the same column: $H(e,f)=0$ by the factor $u+v$.
- $e\ne f$ with the same row $i$: $H(e,f)$ has the factor $\mathcal U(U_i)\mathcal V(U_i)$. It is $0$ unless $i=j$.
- Mixed pairs at $a$, $l=1$. The pair $(ac,qa)$ is the point $(s_a,W_c,U_q,t_a)$, where $P=0$ by the definition of $S$. The pair $(qa,ac)$ is the point $(U_q,t_a,s_a,W_c)$, where $\mathcal V(s_a)=0$.
- Mixed pairs at $a$, $l=2$. The pair $(ac,qa)$ is the point $(s,W_c,U_q,t)$, where $\mathcal U(s)=0$. The pair $(qa,ac)$ is the point $(U_q,t,s,W_c)$, where $P=0$ by (iii).
- Mixed pairs at $a'$, $l=2$. The pair $(a'c,qa')$ is the point $(s',W_c,U_q,t')$, where $P=0$ by (iv). The pair $(qa',a'c)$ is the point $(U_q,t',s',W_c)$, where $\mathcal V(s')=0$.
- Independent pairs: $R(e,f)=0$, or $(e,f)\in T_D$ and $P(e,f)=0$.

What remains are the pairs of distinct edges with row $j$. By Lemma 3.1 (1) these are the $N$ edges at the vertex $j$, one for each column $c\in C^+$; we call them $jc$. Put $L_{cd}=R(jc,jd)$ for $c\ne d$ in $C^+$. This is a tournament on $C^+$ with entries in $\mathbb F_2$, by Lemma 2.1 (b). We get

```math
\beta_j^2\sum_{c\ne d\in C^+}L_{cd}\gamma_c\gamma_d(W_c+W_d)F(W_c,W_d)Q(W_c,W_d)=0,\qquad F(u,v)=P(U_j,u,U_j,v).
```

The polynomial $F$ has degree at most $d_u=\lfloor (N-3)/2\rfloor$ in $u$ and at most $d_v=\lceil (N-3)/2\rceil$ in $v$, and $Q$ is arbitrary of degree at most $d_v$ in $u$ and $d_u$ in $v$. The $N$ elements $W_c$, $c\in C^+$, are algebraically independent over $\mathbb F_2$, and the $\gamma_c$ are their weights. Lemma 2.2 with $(e_1,e_2)=(d_2,d_1)$ gives $F=0$.

*Step 2: descent.* The polynomial $P(x,u,x,v)$ has degree at most $d_x+d_y=M-3=m+l-3\le m-1$ in $x$. Here $l\le 2$ is used. By Step 1 it has the $m$ distinct roots $U_j$, $j\in B$. So $P(x,u,x,v)=0$, and $P=(x+y)P_1$ for a polynomial $P_1\ne 0$. (If $d_y=0$, then $P$ does not contain $y$, and $P(x,u,x,v)=0$ says $P=0$ at once.) The degrees of $P_1$ in $x$ and in $y$ are smaller by one than those of $P$, and the degrees in $u$ and $v$ are the same; so $P_1\in\mathcal P$. Each condition of Definition 4.1 gives a value to at most one of the variables $x,y$. After the substitution the factor $x+y$ is one of $s_a+y$, $s'+y$, $x+s$, which is not $0$. So $P_1$ satisfies the same condition, and $P_1\in S$. For $(e,f)\in T_D$ we have $U_e\ne U_f$ by Lemma 3.1 (3), so $P_1(e,f)=P(e,f)/(U_e+U_f)=0$. Thus $P_1$ is a counterexample of smaller degree in $x$. This is a contradiction. ∎

## 6. Orthogonality and the lower bound

**Lemma 6.1 (orthogonality).**
Let $D$ be a drawing of $G$ and $P,P'\in S$. Then

```math
\sum_{(e,f)\in T_D}g(e,f)P(e,f)P'(f,e)=0,\qquad g(e,f)=\operatorname{wt}(e)\operatorname{wt}(f)(U_e+U_f)(W_e+W_f).
```

*Proof.* Let $Q=\sigma P'$, so $Q(x,u,y,v)=P'(y,v,x,u)$; its degree is at most $d_y,d_v,d_x,d_u$ in $x,u,y,v$. Let $H=P\thinspace Q\thinspace(x+y)(u+v)$. Its degree is at most $d_x+d_y+1=M-2$ in $x$ and in $y$, and at most $d_u+d_v+1=N-2$ in $u$ and in $v$. For $l=2$ the identities of Lemma 3.2 hold: $H(s,t',y,v)=0$ because $Q(s,t',y,v)=P'(y,v,s,t')=0$ by (ii); $H(s',t,y,v)=0$ by (i) for $P$; $H(x,u,s,t')=0$ by (ii) for $P$; $H(x,u,s',t)=0$ because $Q(x,u,s',t)=P'(s',t,x,u)=0$ by (i). So $\sum_{e,f}\operatorname{wt}(e)\operatorname{wt}(f)H(e,f)R(e,f)=0$. The pairs:

- $e=f$, the same row, or the same column: $H(e,f)=0$ by the factors $x+y$ and $u+v$.
- Mixed pairs at $a$, $l=1$. At $(ac,qa)$, the point $(s_a,W_c,U_q,t_a)$: $P=0$. At $(qa,ac)$, the point $(U_q,t_a,s_a,W_c)$: $Q=P'(s_a,W_c,U_q,t_a)=0$.
- Mixed pairs at $a$, $l=2$. At $(ac,qa)$, the point $(s,W_c,U_q,t)$: $Q=P'(U_q,t,s,W_c)=0$ by (iii). At $(qa,ac)$, the point $(U_q,t,s,W_c)$: $P=0$ by (iii).
- Mixed pairs at $a'$, $l=2$. At $(a'c,qa')$, the point $(s',W_c,U_q,t')$: $P=0$ by (iv). At $(qa',a'c)$, the point $(U_q,t',s',W_c)$: $Q=P'(s',W_c,U_q,t')=0$ by (iv).
- Independent pairs: $R(e,f)=1$ exactly on $T_D$, and there the term is $g(e,f)P(e,f)P'(f,e)$.

So the sum over $T_D$ is $0$. ∎

**Proposition 6.2 (lower bound).**
For every drawing $D$ of $K_{l,m,n}$ with $l\in\lbrace 1,2\rbrace$, $\operatorname{iocr}(D)\ge\dim S$.

*Proof.* Let $T=T_D$. Let $\operatorname{ev}$ be the evaluation map from the whole polynomial ring $K[x,u,y,v]$ to $K^T$, $\operatorname{ev}(P)=(P(e,f))_{(e,f)\in T}$. (The space $\sigma S$ is in general not a subspace of $\mathcal P$, because the degree bounds of $x$ and $y$ can differ.) Let $X_1=\operatorname{ev}(S)$ and $X_2=\operatorname{ev}(\sigma S)$. By Lemma 5.1, $\dim X_1=\dim S$. The set $T$ is symmetric, and $\operatorname{ev}(\sigma P')(e,f)=P'(f,e)$. So $X_2$ is the image of $X_1$ under the permutation of the coordinates $(e,f)\mapsto(f,e)$, and $\dim X_2=\dim S$. The bilinear form $\langle\phi,\psi\rangle=\sum_{(e,f)\in T}g(e,f)\phi(e,f)\psi(e,f)$ on $K^T$ is non-degenerate, because $g(e,f)\ne 0$ for independent edges (Lemma 3.1 (3)). By Lemma 6.1, $X_2$ is contained in the orthogonal space of $X_1$, which has the dimension $\lvert T\rvert-\dim X_1$. Hence $2\dim S\le\lvert T\rvert=2\operatorname{iocr}(D)$. ∎

## 7. The upper bound and the proofs of the theorems

### 7.1 The upper bound

The upper bound comes from the known drawings.

**Lemma 7.1 (upper bound).**
For all $m,n\ge 1$, $\operatorname{cr}(K_{1,m,n})\le Z(m+1,n+1)-\lfloor m/2\rfloor\lfloor n/2\rfloor$ and $\operatorname{cr}(K_{2,m,n})\le Z(m+2,n+2)-mn$.

*Proof.* By [GHLPRY, Theorem 1.1], $\operatorname{cr}(K_{n_1,n_2,n_3})\le A(n_1,n_2,n_3)$ for all $n_1,n_2,n_3\ge 1$, with the function $A$ of Section 1.1. Their drawing is rectilinear: the class $i$ is on a line $\ell_i$ through a centre, with $\lceil n_i/2\rceil$ points close to the centre on one side and $\lfloor n_i/2\rfloor$ points far from the centre on the other side; the three rays with the close points have angles of $120$ degrees. (Their theorem says that the drawing has at most $A$ crossings. If three edges of the drawing pass through one point, a small perturbation removes this without a change of the number of crossing pairs.) The upper bound is also the theorem of Harborth [Har]. We have $z(1)=z(2)=0$, $\lfloor 1\cdot k/2\rfloor=\lfloor k/2\rfloor$ and $\lfloor 2k/2\rfloor=k$. So

```math
A(1,m,n)=z(m)z(n)+z(m)\Bigl\lfloor\frac n2\Bigr\rfloor+z(n)\Bigl\lfloor\frac m2\Bigr\rfloor,\qquad A(2,m,n)=z(m)z(n)+n\thinspace z(m)+m\thinspace z(n).
```

From the definition of $z$ we get $z(k+1)=z(k)+\lfloor k/2\rfloor$, because $\lfloor (k+1)/2\rfloor-\lfloor (k-1)/2\rfloor=1$; and then $z(k+2)=z(k)+\lfloor k/2\rfloor+\lfloor (k+1)/2\rfloor=z(k)+k$. Hence

```math
Z(m+1,n+1)=\Bigl(z(m)+\Bigl\lfloor\frac m2\Bigr\rfloor\Bigr)\Bigl(z(n)+\Bigl\lfloor\frac n2\Bigr\rfloor\Bigr)=A(1,m,n)+\Bigl\lfloor\frac m2\Bigr\rfloor\Bigl\lfloor\frac n2\Bigr\rfloor
```

and $Z(m+2,n+2)=(z(m)+m)(z(n)+n)=A(2,m,n)+mn$. ∎

The program `check_upper_bound.py` makes the drawing with exact rational coordinates and counts the crossings; for $l\in\lbrace 1,2\rbrace$ and all $m,n\le 12$ the count is the value of the lemma.

### 7.2 Proofs of Theorems 1.1 and 1.2 and of Corollary 1.3

*Proof of Theorems 1.1 and 1.2.* Let $l\in\lbrace 1,2\rbrace$. For every drawing $D$ of $K_{l,m,n}$, Proposition 6.2 and Lemma 4.2 give $\operatorname{iocr}(D)\ge\dim S$, and $\dim S$ is the value in the theorem. So $\operatorname{cr}(K_{l,m,n})\ge\operatorname{iocr}(K_{l,m,n})\ge\dim S$. Lemma 7.1 gives $\operatorname{cr}(K_{l,m,n})\le\dim S$. ∎

*Proof of Corollary 1.3.* The value of $\varphi$ is between two equal numbers. The inequalities $\operatorname{iocr}\le\varphi\le\operatorname{cr}$ for the parameters that are named in the corollary are in [SS, Section 2]. ∎

*Small cases.* The formulas agree with the known values: $K_{1,1,n}$ is planar, and $Z(2,n+1)=0$. For $K_{1,2,n}$ both theorems apply, and $Z(3,n+1)-\lfloor n/2\rfloor=Z(3,n+2)-n=z(n)$, the value of [Ho08]. The values for $K_{2,2,n}$, $K_{1,3,n}$, $K_{2,3,n}$, $K_{1,4,n}$ and $K_{2,4,n}$ are $2z(n)$, $2z(n)+\lfloor n/2\rfloor$, $4z(n)+n$, $n(n-1)$ and $6z(n)+2n$, as in [KS], [Asa], [HZ] and [Ho13]. The octahedron $K_{2,2,2}$ has the value $0$.

### 7.3 Proof of Corollary 1.4

*Proof of Corollary 1.4.* The upper bound is a hypothesis of the corollary. (The program `check_upper_bound.py` verifies it for $m,n\le 12$: the edge $aa'$ is added to the drawing of $K_{2,m,n}$ of Section 7.1 with $\lfloor m/2\rfloor\lfloor n/2\rfloor$ new crossings.) For the lower bound let $h(m,n)=Z(m+2,n+2)-mn+\lfloor m/2\rfloor\lfloor n/2\rfloor$. The three hypotheses from [YLCY] are, with $\operatorname{cr}(K_{p,q})=Z(p,q)$ substituted:

- (E) for $m,n$ even: $\operatorname{cr}(K_{1,1,m,n})\ge\tfrac12\bigl(Z(m+1,n+3)+Z(m+3,n+1)-mn-\tfrac14(m^2+n^2)\bigr)$;
- (O) for $m,n$ odd: $\operatorname{cr}(K_{1,1,m,n})\ge\tfrac12\bigl(\operatorname{cr}(K_{1,m+1,n+1})+\operatorname{cr}(K_{2,m,n})-\tfrac14(m+1)(n+1)+1\bigr)$;
- (X) for $m$ even and $n$ odd: $\operatorname{cr}(K_{1,1,m,n})\ge\tfrac14\bigl(Z(m+1,n+2)+Z(m+3,n+2)+2\operatorname{cr}(K_{2,m,n})-m(n+1)-\tfrac14(n+1)^2\bigr)$.

*Case (E), $m=2r$, $n=2s$.* The right side is $\tfrac12\bigl(r^2(s+1)^2+(r+1)^2s^2-4rs-r^2-s^2\bigr)=r^2s^2+r^2s+rs^2-2rs$. And $h(2r,2s)=r(r+1)s(s+1)-3rs$ is the same number.

*Case (O), $m=2r+1$, $n=2s+1$.* Let $Z_0=Z(2r+3,2s+3)$. By Theorem 1.1, $\operatorname{cr}(K_{1,2r+2,2s+2})=Z_0-(r+1)(s+1)$. By Theorem 1.2, $\operatorname{cr}(K_{2,2r+1,2s+1})=Z_0-(2r+1)(2s+1)$. The right side of (O) is $Z_0-\tfrac12\bigl(2(r+1)(s+1)+(2r+1)(2s+1)-1\bigr)=Z_0-(3rs+2r+2s+1)$. And $h(2r+1,2s+1)=Z_0-(2r+1)(2s+1)+rs$ is the same number.

*Case (X), $m=2r$, $n=2s+1$.* By Theorem 1.2,

```math
\operatorname{cr}(K_{2,2r,2s+1})=Z(2r+2,2s+3)-2r(2s+1)=r(r+1)(s+1)^2-2r(2s+1).
```

(The proof of Corollary 3 in [YLCY] prints $-4r(2s+1)$ in this place. This is a factor of two too much in an intermediate line; the bound (X) contains $2\operatorname{cr}(K_{2,m,n})$, and the final value there is correct.) The right side of (X) is

```math
\tfrac14\bigl(r^2(s+1)^2+(r+1)^2(s+1)^2+2r(r+1)(s+1)^2-4r(2s+1)-4r(s+1)-(s+1)^2\bigr),
```

and this is $r(r+1)(s+1)^2-r(3s+2)$.

And $h(2r,2s+1)=r(r+1)(s+1)^2-2r(2s+1)+rs$ is the same number. The case $m$ odd, $n$ even follows by the symmetry of $m$ and $n$. ∎

We checked the algebra above, and not the proofs of the three bounds in [YLCY]; those proofs modify good drawings and concern the ordinary crossing number only.

### 7.4 The earlier route to $\operatorname{cr}(K_{1,m,n})$

For the record we write the computation that Section 1.3 refers to. Ho [Ho08] proved $\operatorname{cr}(K_{1,m,n})\ge\operatorname{cr}(K_{m+1,n+1})-\lfloor\tfrac nm\lfloor\tfrac m2\rfloor\lfloor\tfrac{m+1}2\rfloor\rfloor$ for all $m,n$, and $\operatorname{cr}(K_{1,m,n})\ge\tfrac12\bigl(\operatorname{cr}(K_{m+1,n+2})+\operatorname{cr}(K_{m+1,n})-\tfrac m2(\tfrac m2+n-1)\bigr)$ for even $m$. Yang and Wang [YW] proved $\operatorname{cr}(K_{1,m,n})\ge\tfrac12\bigl(\operatorname{cr}(K_{m+2,n})+\operatorname{cr}(K_{m,n+2})-\lfloor\tfrac m2\rfloor^2-\lfloor\tfrac n2\rfloor^2\bigr)$ for odd $m,n$. (We quote the three inequalities from [YLCY, Section 1].) With $\operatorname{cr}(K_{p,q})=Z(p,q)$, the first inequality gives $r^2s^2-rs$ for $m=2r$, $n=2s$; the second gives $r^2s(s+1)-rs$ for $m=2r$, $n=2s+1$; the third gives $rs(rs+r+s)$ for $m=2r+1$, $n=2s+1$. These are the values of Theorem 1.1.

## 8. A lower bound for $K_{3,m,n}$

Write $H(l,m,n)=A(l,m,n)$ for the tripartite drawing bound of Section 1.1.

**Theorem A (PROVED).** For $m,n\ge2$ put $d(m,n)=\lfloor mn/2\rfloor+n-2+[n\text{ odd}]\lceil m/2\rceil$ and $\delta(m,n)=\min\{d(m,n),d(n,m)\}$. Then
```math
H(3,m,n)-\delta(m,n)\le\operatorname{iocr}(K_{3,m,n})
\le\operatorname{cr}(K_{3,m,n})\le H(3,m,n).
```
The additive gap between these bounds is asymptotic to $mn/2$ as $\min(m,n)\to\infty$. Harborth's conjecture for $K_{3,m,n}$ remains open.

*Proof.* Use the grid of Section 3 with $A=\{1,2,3\}$, $M=m+3$ rows and $N=n+3$ columns. All labels are algebraically independent over $\mathbb F_2$. Write $s_a,t_a$ for the row and column labels of $a\in A$. Every cell outside $A\times A$ represents one edge. Give it the product of its full row and column Lagrange weights, $\mathrm{wt}(e)=\beta_{\rho(e)}\gamma_{\kappa(e)}$. The six off-diagonal cells of the deleted corner are the phantoms.

*Cycle identity.* Let $h(x,u,y,v)$ have separate row degrees at most $M-2$ and column degrees at most $N-2$. Suppose it vanishes identically with either slot at any phantom. Then
```math
\sum_{e,f}\mathrm{wt}(e)\mathrm{wt}(f)h(e,f)R_D(e,f)=0.
```
Indeed, fix one slot. At a vertex of $B$ or $C$ the weighted sum over the incident edges vanishes by Lemma 2.3 on the opposite set of nodes. At $a\in A$ complete its row and column separately to full sums. The added phantom terms vanish, and the two loop-cell terms have the same weight and cancel in characteristic two. Thus the tensor is a cycle in each slot. In an edge-chain basis extending a cycle basis its only nonzero block is the cycle-by-cycle block; Lemma 2.1 kills this block.

*Space and dimension.* Use the box of separate degree bounds $(X,U,Y,V)$ in $(x,u,y,v)$, where $X=\lceil m/2\rceil$, $Y=\lfloor m/2\rfloor$, $U=\lceil n/2\rceil$, $V=\lfloor n/2\rfloor$. Its dimension is $(X+1)(Y+1)(U+1)(V+1)=Z(M,N)$. Define $S$ by the following slice divisors:
```math
\begin{aligned}
D_1&=(u+t_1)(v+t_2)(v+t_3) &&\text{at }y=s_1,\\
D_a&=(v+t_a)\prod_{b\in A,\ b\ne a}(u+t_b) &&\text{at }x=s_a,\quad a=2,3.
\end{aligned}
```
Let $I_a$ be the multiples of $D_a$ in the column box $W$ of bidegree $(U,V)$. Removing the factors gives dimensions $U(V-1)$ and $(U-1)V$ for $I_1$ and $I_a$ ($a=2,3$), respectively. These counts include $U=1$ or $V=1$. The codimensions are $c_1=2U+V+1$ and $c_2=c_3=U+2V+1$. Interpolate in $x$ at $X+1$ nodes including $s_2,s_3$, and in $y$ at $Y+1$ nodes including $s_1$. Before imposing the divisors the array entries are independent elements of $W$. One line takes values in $I_1$ and two perpendicular lines in $I_2,I_3$. At either intersection the least common multiple of the divisors has bidegree $(2,2)$, so $\dim(I_1\cap I_a)=(U-1)(V-1)$. Hence $\dim(I_1+I_a)=UV-1$. Counting both line constraints separately overcounts their codimension there by $\operatorname{codim}(I_1+I_a)=n+2$. The two intersections are distinct. Thus
```math
\dim S=Z(M,N)-(X+1)c_1-2(Y+1)c_2+2(n+2).
```

*Isotropy.* Let $T_D$ contain both orders of each independent pair that crosses oddly. Apply the cycle identity to $h=P(e,f)P'(f,e)(x+y)(u+v)$ for $P,P'\in S$, where each edge denotes its two variables. The row degree is at most $X+Y+1=M-2$, the column degree at most $U+V+1=N-2$. At a first-slot phantom the forward polynomial vanishes on rows 2 and 3, the reversed polynomial on row 1; interchanging them handles the second slot. Equal rows and equal columns disappear by the last two factors. The remaining adjacent pairs are mixed at a doubled vertex $a$. With its row first and column second, $x=s_a,v=t_a$ kills the forward factor for $a=2,3$ and the reversed factor for $a=1$. Exchanging slots gives the other order. We obtain
```math
\sum_{(e,f)\in T_D}g(e,f)P(e,f)P'(f,e)=0,\qquad
g(e,f)=\mathrm{wt}(e)\mathrm{wt}(f)(U_e+U_f)(W_e+W_f).
```
All these weights are nonzero since independent edges have different rows and columns.

*Localization at an ordinary row.* Suppose $P\in S$ vanishes on $T_D$. Fix $j\in B$. Partition the other rows into sets of sizes $Y+1,X+1$ with row 1 in the first set and rows 2 and 3 in the second. Their sizes sum to $M-1$ and $X+1\ge2$. Take the products $L(x),L'(y)$ of the corresponding linear root factors, each normalized to one at $U_j$. Use
```math
h=P(x,u,y,v)L(x)L'(y)(u+v)Q(u,v)
```
for arbitrary $Q$ in the transposed box $(V,U)$. The degrees meet the cycle bounds. At row 1 the first root product kills first-slot phantoms and row-first mixed pairs; $D_1$ kills second-slot phantoms and column-first mixed pairs. At rows 2 and 3 the first-slot and row-first terms vanish by $D_a$, the others by $L'$. Equal columns vanish by $u+v$. On equal rows other than $j$ one root product vanishes. On independent pairs either $R_D$ or $P$ vanishes. The remaining sum, divided by $\beta_j^2$, is
```math
\sum_{c\ne d}R_D(jc,jd)\gamma_c\gamma_d(W_c+W_d)
 F(W_c,W_d)Q(W_c,W_d)=0,\quad F(u,v)=P(U_j,u,U_j,v).
```
Here $c,d$ range over all $N$ columns. The entries on distinct edges at $j$ form a binary tournament by Lemma 2.1. The degrees $(U,V)$ are the balanced box for $N$ nodes. Lemma 2.2 gives $F=0$.

*Localization at a doubled row.* Fix $a=2$ or $3$. At $n=2$ the divisor $D_a$ has $u$-degree two while $U=1$, so the entire $x=s_a$ slice is zero. Otherwise make the same partition off the target row $a$, with row 1 in the first set and the other of rows 2 and 3 in the second. Normalize at $s_a$ and use
```math
Q=(u+t_a)\prod_{b\in A,\ b\ne a}(v+t_b)\,Q_0,\qquad
\deg_{u,v} Q_0\le(V-1,U-2).
```
The eliminations off the target row are unchanged. At the target, $D_a$ kills first-slot phantoms and row-first mixed pairs. The $v$ factors of $Q$ kill second-slot phantoms; its $u$ factor kills column-first mixed pairs. Only pairs of edges from $a$ to $C$ remain. On this diagonal slice $F=P(s_a,u,s_a,v)=D_aF_0$ with bidegree of $F_0$ at most $(U-2,V-1)$. Now $FQ=F_0Q_0\prod_{b\in A}(u+t_b)(v+t_b)$. At each ordinary column $c$ the three factors cancel exactly the three extra denominators in $\gamma_c$, giving the Lagrange weight on $C$ alone. Thus the remaining sum is the detector on the $n$ nodes in $C$ for $F_0$ against every $Q_0$ of transposed bidegree. Its tournament is $R_D(ac,ad)$. For $n=2q\ge4$ the box is $(q-2,q-1)$; for $n=2q+1\ge3$ it is $(q-1,q-1)$. Lemma 2.2 applies also to the constant box at $n=3$. Hence $F_0=0$.

*Injectivity and rank.* The polynomial $P(x,u,x,v)$ has degree at most $m$ in $x$ and vanishes at the $m$ ordinary rows and at $s_2,s_3$. It is identically zero, so $x+y$ divides $P$. Its quotient stays in the box and retains each required divisor: on the three slices the specialized factor is $x+s_1$ or $s_a+y$, coprime to the column divisor. The quotient still vanishes on $T_D$, since its two row labels differ there. A nonzero kernel element of least $x$-degree would therefore give one of smaller degree. Evaluation is injective. Reversing ordered pairs permutes $T_D$, so the reversed image also has dimension $\dim S$. The isotropy identity makes these two images orthogonal for an invertible diagonal form. Hence $2\dim S\le |T_D|=2\operatorname{iocr}(D)$.

*Parity arithmetic.* Put $m=2p+e$, $n=2q+f$ for bits $e,f$. Substitute $X=p+e$, $Y=p$, $U=q+f$, $V=q$ in the dimension formula. In $H$, use $z(m)=p(p-1+e)$, $z(m+3)=(p+1)(p+1+e)$ and their column counterparts, with $\lfloor mn/2\rfloor=2pq+pf+qe$, $\lfloor3m/2\rfloor=3p+e$, $\lfloor3n/2\rfloor=3q+f$. Subtraction gives

| $e$ | $f$ | $H(3,m,n)-\dim S$ |
|---|---|---|
| 0 | 0 | $2pq+2q-2$ |
| 1 | 0 | $2pq+3q-2$ |
| 0 | 1 | $2pq+2p+2q-1$ |
| 1 | 1 | $2pq+2p+3q$ |

These are the four values of $d(m,n)$. Interchanging $B,C$ gives the bound with $d(n,m)$. Minimize over drawings and use $\operatorname{iocr}\le\operatorname{cr}$ and [GHLPRY, Theorem 1.1] for the upper bound. ∎

**Remark 8.1 (the three stars; PROVED).** The star of a part consists of all edges from it to its complement. Substitution of $a=2p+e,b=2q+f$ into $z$ gives $z(a+b)-z(a)-z(b)=\lfloor ab/2\rfloor$. Expand each star by this identity: every pair product occurs twice and each mixed floor term once. Hence
```math
H(l,m,n)=Z(l,m+n)+Z(m,l+n)+Z(n,l+m)-Z(l,m)-Z(l,n)-Z(m,n).
```
For $l=2$, in the translated coordinates of Lemma 4.2 each surviving monomial contains both row variables or both column variables. Write $r=(x+s')(y+s)$ and $c=(u+t)(v+t')$ before translation. Within the original box the space is the sum of the multiples of $r$ and the multiples of $c$, with intersection the multiples of $rc$. Dividing by $r$ lowers both row bounds by one, giving the box for $(m,n+2)$; dividing by $c$ gives the box for $(m+2,n)$, and dividing by $rc$ gives that for $(m,n)$. Negative bounds mean the zero space. Multiplication back gives explicit polynomial copies of the two star spaces and their common box. Their dimensions combine to $Z(m,n+2)+Z(n,m+2)-Z(m,n)=H(2,m,n)$. For $l=3$ the corresponding two outer star numbers less their overlap fall short of $H$ by $z(m+n)-z(m)-z(n)=\lfloor mn/2\rfloor$. This is the contribution missing from the middle star; the identity gives a dimension target only.

**Small cases (COMPUTED and CITED).** The writer found $\operatorname{iocr}(K_{3,3,3})=15$ by SAT. Relative to one drawing, each parity vector belongs to the affine space generated by edge-vertex switches: during a generic deformation tangencies change a count by two, and a passage through a nonincident vertex adds one switch. The encoding bounds the weight of the 216 independent-pair coordinates by 14, uses a basis of 134 switch columns, and admits a lexicographic minimum under relabelling. CaDiCaL reported UNSAT with symmetry alone. Kissat reported UNSAT with the additional lower bound seven on each vertex deletion (Theorem 1.2). A drawing with 15 crossings supplies the other inequality. The referee checked the encoding but its reruns returned UNKNOWN; the computation has no independently checked UNSAT trace.

For ordinary crossings the published value $\operatorname{cr}(K_{3,3,3})=15$ [Base] is sufficient. In a good optimal drawing each crossing survives exactly $v-4$ of the $v$ vertex deletions, since it uses four distinct vertices. By Theorem 1.2 the values for $K_{2,3,4}$ and $K_{2,4,4}$ are 12 and 20. The exact deletion certificates are
```math
\begin{aligned}
\operatorname{cr}(K_{3,3,4})&\ge\lceil(6\cdot12+4\cdot15)/6\rceil=22,\\
\operatorname{cr}(K_{3,4,4})&\ge\lceil(3\cdot20+8\cdot22)/7\rceil=34.
\end{aligned}
```
Thus the certified intervals are $[22,25]$ and $[34,40]$, using $H$ for the upper ends. For $(m,n)=(3,4),(3,5),(4,4),(4,5),(5,5)$ the writer's 200 annealing restarts per graph reached minimum weights $25,39,40,62,92$, respectively. These are search results only. The SAT attempt at weight 24 for $K_{3,3,4}$ returned UNKNOWN.

**Parity of the total (PROVED).** Switch an edge past a nonincident vertex in $B$. For an $AB$ edge this toggles $l+n-1$ independent pairs; for an $AC$ edge it toggles $l+n-2$, since both endpoints have incident edges at that vertex. When all part sizes are at least two, either switch is available and one count is odd. Thus the total number of odd independent pairs has no invariant parity. Subgraph restrictions still apply: in a fixed $K_{3,3}$ an internal switch toggles two coordinates, an external switch none. In the convex drawing with the classes grouped, nine pairs cross, so the parity on that subgraph is always odd.


**Remark 8.2 (the asymmetry for $l=2$).** If both vertices of $A$ are treated in the same way (both use the same slice orientation), the space is smaller: the program finds the dimension $4$ for $K_{2,3,3}$ and $51$ for $K_{2,5,5}$, where the values of Theorem 1.2 are $7$ and $56$.

**Remark 8.3 (the case $l=0$).** For $l=0$ there are no conditions, $S=\mathcal P$, and Sections 3 to 6 are the proof of $\operatorname{iocr}(K_{M,N})\ge Z(M,N)$ of [SS, Section 9]. There the proof is written for odd $M,N$, and the other cases are reduced to it by a counting argument. With the unequal degree bounds of Section 4, and with Lemma 2.2 for both parities of $N$, no reduction is necessary.

**Remark 8.4 (what the statement on $\operatorname{cr}$ needs).** For the ordinary crossing number it is sufficient to consider drawings in which adjacent edges do not cross. In such a drawing $R(e,f)=[e\prec_v f]$ for adjacent edges, so the tournament $L$ in the proof of Lemma 5.1 is transitive. Thus the statement on $\operatorname{cr}$ in Theorem 1.2 uses Lemma 2.2 for transitive tournaments only; the statements on $\operatorname{iocr}$ use it for all tournaments. The second referee made this remark. We did not examine whether the transitive case, with the degree bounds that are necessary for even $N$, is contained in the earlier texts [OAIb], [Bal], [Sal].

## 9. Computer checks

The directory `programs/` of the repository contains six original checks in Python without dependencies. Their recorded outputs are in `programs/outputs/`. They test the statements on examples; they are not a part of the proof.

<!-- tex-cols: |l|p{0.68\textwidth}| -->
| Program | What it checks |
|---|---|
| `check_formulas.py` | $A(l,m,n)$, the closed forms and the table of Section 4 are equal for $l\le 2$ and $m,n\le 60$; the published formulas for small parts; the computations of Sections 7.3 and 7.4; Harborth's bound in the form printed in [CHN] is $A$ for three classes. |
| `check_upper_bound.py` | The straight-line drawing of Section 7.1 has exactly the number of crossings of Lemma 7.1, for $l\le 2$ and $m,n\le 12$ (exact rational arithmetic); the drawing of $K_{1,1,m,n}$ of Section 7.3. |
| `check_dimension.py` | Lemma 4.2: by the count of the monomials for $m,n\le 30$, and by linear algebra over $\mathbb F_{2^{16}}$ with the conditions as stated, for $m,n\le 7$. |
| `check_identities.py` | For 27 graphs up to $K_{2,6,6}$ and $K_{2,5,7}$, each with seven drawings (the optimal one, two random straight-line drawings, four with random moves of edges over vertices, so that adjacent edges cross): the cycle identity of Lemma 2.1; injectivity (Lemma 5.1): the rank of the evaluation of $S$ on $T_D$ is $\dim S$; orthogonality (Lemma 6.1); for the first two drawings of each graph with nonzero $S$, the localization identity and the vanishing terms tested by the program. |
| `check_detector.py` | Lemma 2.2: the matrix of Theorem A.1 is nonsingular for all tournaments with $N\le 5$ and for samples with $N\le 10$; the example of Remark A.7. |
| `explore_l3.py` | Sample dimensions for different slice orientations, including Remark 8.2. |

The program `check_identities.py` also runs the case $l=0$ of Remark 8.3 for four complete bipartite graphs.

For Theorem A the writer tested 80 drawings over a field of order $2^{16}$; the referee tested 32 over a field of order 256. Both checked the evaluation rank and the full orthogonality matrix. Scripts, dependencies and recorded results accompany the paper.

## 10. Consequences of the 2026 theorems via older conditional results

**CITED.** Each row concerns the ordinary crossing number and follows from cited results; the cited proofs were not checked by us. Use the 2026 Zarankiewicz formula in the first two rows and the Harary–Hill formula at $2k-1$ in the last two. The reduction in the second row is an unrefereed preprint.

<!-- tex-cols: |p{0.20\textwidth}|p{0.30\textwidth}|p{0.39\textwidth}| -->
| Family | Ordinary crossing number | Reduction and hypotheses |
|---|---|---|
| $K_{1,m,n}$, $m,n\ge1$ | $Z(m+1,n+1)-\lfloor m/2\rfloor\lfloor n/2\rfloor$ | [Ho08] for an even part; [YW, Corollary 2] completes the odd/odd case. Section 7.4 gives the substitutions. |
| $K_{1,1,m,n}$, $m,n\ge1$ | $Z(m+2,n+2)-mn+\lfloor m/2\rfloor\lfloor n/2\rfloor$ | [YLCY, Corollary 1] if both are even. For at least one odd part, [YLCY, Corollary 3] also needs Theorem 1.2 here. See Section 7.3 for the corrected substitution. |
| $k$ parts of size two, $k\ge2$ | $6\binom{k}{4}$ | [Fel, Theorem 9], applied to a complete graph with a perfect matching removed; also [Bal, Corollary 7]. |
| One part of size two, $2k-2$ singleton parts, $k\ge2$ | $(k^2-1)(k-2)^2/4$ | [OWH, Theorem 3.2 and Lemma 2.3] for $K_{2k}-e$; also [Bal, Corollary 8]. |

In the last row the cited lower bound multiplies the Hill value $(k-1)^2(k-2)^2/4$ at $2k-1$ by $(2k+2)/(2k-2)$, giving the stated upper bound.

**Ho's reduction for $K_{3,3,n}$ (CITED).** According to the contemporary review of [Ho04] (Zbl 1060.05026), the reduction assumes both the bipartite formula for $K_{7,k}$ and the tripartite formula for $K_{3,3,k}$ for every $1\le k\le20$. It then gives $\operatorname{cr}(K_{3,3,n})=6z(n)+2n+2\lfloor n/2\rfloor+1=H(3,3,n)$ for all $n$. We did not read the original paper. The 2026 bipartite theorem supplies only the first hypothesis; it does not settle this family through that reduction.


## 11. Balanced tripartite graphs

**Theorem 11.1 (ordinary crossings; computer-assisted).**
For every good drawing $D$ of $K_{n,n,n}$,
$\operatorname{cr}(D)\ge(c-O(1/n))A(n,n,n)$ with $c=181897/200000=0.909485$.
With $\operatorname{cr}(K_{n,2n})\ge Z(n,2n)$ one may take $c=37193/40000=0.929825$.
In each case $\liminf_{n\to\infty}\operatorname{cr}(K_{n,n,n})/A(n,n,n)\ge c$.

<!-- end -->

The constants are below one. These are asymptotic bounds, with no useful estimate here for small $n$. Gethner et al. [GHLPRY, Theorems 1.2 and 1.3] state $0.666A$ for topological drawings and $0.973A$ for rectilinear drawings for sufficiently large $n$. Their counting argument gives the asymptotic coefficient $2/3$. We found no earlier bound above $2/3$ for topological drawings of $K_{n,n,n}$ (search of 30 November 2026). For the different family $K_{n,n}$, Balogh et al. use flag algebras to obtain $0.96936 Z(n,n)+o(n^4)$ [BLLPS].

A Gemini-based AI agent found the flag bounds and the unbalanced detector of Section 12. Two AI referees (GPT and Claude) independently reproduced the six-vertex enumeration and the rational certificates. One GPT-based referee independently verified the seven-vertex bounds. There has been no human review.

### 11.1 Reduced configurations and three necessary conditions

Work on the oriented sphere. A good drawing has simple edges, transverse crossings of two edge interiors, no crossings of adjacent edges and at most one crossing per independent pair. An ordinary minimum admits such a drawing: remove loops, exchange initial arcs at an adjacent crossing, or exchange arcs between two crossings of the same pair. Smoothing at the exchange points removes crossings without increasing the total elsewhere. Use general position throughout. Restrictions of good drawings stay good.

Keep the colour of each vertex, the counterclockwise cyclic list of all its neighbours, and one bit per four-set of colour multiplicities $(2,2,0)$ indicating a crossing. Restriction deletes omitted vertices from lists and discards bits outside the subset. Identify configurations under vertex and colour permutations and simultaneous reversal of all lists. Neither crossing order along edges nor the identity of the crossing matching on a marked set is retained. Write $r_v(i,j,k)=+1$ if $i,j,k$ occur in that counterclockwise order at $v$, and $-1$ otherwise.

**Axiom 1 (four-cycle).** At most one independent pair in a four-cycle crosses. Indeed, label the cycle $abcd$ and suppose $ab$ meets $cd$ at $p$. The arcs $ap,pd,da$ form a Jordan curve. The unused rays toward $b,c$ leave $p$ on the same side and cannot meet the curve again. Thus $bc$ has endpoints on the same side. Its only possible intersection with the curve is a single crossing of $da$, contrary to even intersection parity.

**Axiom 2 (mixed four-set).** Let $i,j$ have one colour and $b,c$ have the other two. The total on the two independent pairs is $[r_b(i,j,c)=r_c(i,j,b)]$. Orient the triangle $bci$ with one complementary disk on its left. The ray $bj$ enters that disk when $r_b(i,j,c)$ is negative, and $cj$ enters it when $r_c(i,j,b)$ is positive, by the cyclic orders at the two corners. Both arcs end at $j$. Their total number of crossings with the triangle is odd exactly when the rays start on opposite sides. They can meet only the opposite sides $ci$ and $ib$. The four-cycle on the edges from $i,j$ to $b,c$ gives the upper bound one by Axiom 1.

**Axiom 3 (cycle pairing).** There must exist crossing bits on the independent pairs with the integer totals just specified. Put those bits in both orders of the independent entries of $R$, set its diagonal to one, and at a common vertex put $R(e,f)=[e\prec_v f]$ for the linear cut of the cyclic order starting at the least neighbour (use the empty list at an isolated vertex). For all binary cycles $z,z'$, $R(z,z')=0$. Indeed, take the drawing's actual crossing bits. Adjacent edges in a good drawing do not cross, so these entries are exactly those of Lemma 2.1. The lemma permits any cut at each vertex. Its proof in Appendix A.1 evaluates two perturbed closed walks by their intersection parity on the sphere. Bilinearity gives the assertion for the whole cycle space. This identity uses no bipartite crossing-number bound.

**Lemma 11.2 (complete list; COMPUTED).**
There are 683 equivalence classes satisfying these three conditions on six vertices. Their counts in the order $600,510,420,411,330,321,222$ of sorted colour sizes are $1,1,13,13,18,311,326$. Every six-vertex restriction of a good drawing occurs in the list.

*Proof.* Fix the sorted colour sizes and put like colours consecutively. At each vertex list all permutations of its neighbours up to cyclic shift, using the smallest neighbour first. Take their Cartesian product and all assignments of bits on two-colour four-sets. Axiom 2 fixes the other totals. To decide the existential condition, form a spanning forest and the fundamental cycle for every nonforest edge; these cycles form a basis by elimination of nonforest coordinates. Use a binary vector with one coordinate for every ordered pair of basis cycles. Start with the syndrome from the diagonal and adjacent entries. A zero total forces both independent entries to zero. For each total one add the syndrome of the first matching and admit as a generator the difference between the two matching syndromes. These choices are independent before the cycle equations, since each independent pair has exactly one endpoint set. Gaussian elimination tests whether the resulting vector belongs to the span of the generators. This tests exactly Axiom 3.

The program first enumerates the labelled solutions. For every stored representative it forms the orbit under permutations preserving the same-colour relation and simultaneous reversal. These exhaust the allowed equivalences for a fixed partition. It checks that the entire orbit belongs to the remaining labelled solution set, subtracts it, and checks that the final remainder is empty. This checks disjointness and coverage. The recorded counts above are the output of this finite computation. Necessity of the axioms proves coverage of drawings. Extra, unrealizable configurations are harmless for the lower bound. ∎

### 11.2 Rooted products and the two rational inequalities

For each class $F$ let $x_F,y_F$ count the crossing four-sets of the two-colour and mixed types. Write $X,Y$ for the corresponding counts in the full drawing. Each crossing has four endpoints, so $\operatorname{cr}(D)=X+Y$. Let $p=X/\binom{3n}{4}$ and $q=Y/\binom{3n}{4}$. For a uniform six-set, $\mathbb E(x_F,y_F)/15=(p,q)$ by sampling a four-subset. Since $\binom{3n}{4}=(27/8)n^4+O(n^3)$ and Section 1.1 gives $A=(9/16)n^4+O(n^3)$, the crossing ratio is $6(p+q)+O(1/n)$ uniformly.

Use ordered roots of size $s=0,2,4$. A type specifies their colours, oriented rotations and marked four-sets. Use the canonical root representatives from the enumeration of rotations and bits on the root alone: sort colour multiplicities decreasingly, then take the least rotations up to relabelling preserving parts as a partition and simultaneous reversal. Once chosen, fix these labels, orientation and colour names. A rooted flag extends this type by $d=(6-s)/2$ vertices and identifies only permutations of the added vertices. Encode a flag by the lexicographically smallest triple of colour tuple, rotations (least cyclic shifts) and sorted marked four-sets over these permutations.

For each type $t$ define the matrix $M_t(F)$ as follows. Choose a permutation of the three colours and a global mirror bit uniformly. Choose an ordered injection of the root and a uniform $d$-subset of the remaining labels, with its complement second. If the induced ordered root fails to match $t$, contribute zero. Otherwise contribute one to the entry indexed by the first and second flags. Average over all choices. The denominator is $12(6)_s\binom{6-s}{d}$, where $(6)_s=6!/(6-s)!$. In particular it includes the injections that fail to match.

For any fixed positive semidefinite matrix $Q_t$, the expected contraction $\mathbb E\langle Q_t,M_t(F)\rangle$ is at least $-O(1/n)$, with $\langle Q,M\rangle=\sum_{ij}Q_{ij}M_{ij}$. Choose the symmetry once for the entire drawing and condition on it and the ordered root. Let $v$ be the probability vector for one uniform extension outside the root, or zero for a mismatch. Two independently sampled extensions have product expectation $vv^T$, whose contraction is $v^TQ_tv\ge0$. They overlap with probability at most $d^2/(3n-s)$. Conditioning on disjointness changes their bounded contraction by $O(1/n)$. Their union with the root is then a uniform six-set with exactly the ordered sampling rule above. Averaging removes the conditioning on the root and symmetry. The estimate is uniform in the drawing.

**Certificate evaluation (COMPUTED).** The files in the flags directory give two lists of nine Gram blocks. Each block contains an integer matrix $U$, a nonnegative integer vector $h$ and a positive integer $D$, representing $Q=U\operatorname{diag}(h)U^T/D$. The block dimensions are $10,13,14,13,29,64,64,57,57$. For each sorted partition $\lambda$ compute the exact minimum over its stored rows
```math
m_\lambda=\min_{F\text{ of shape }\lambda}
\left\{\frac{6(x_F+y_F)-b(2x_F+y_F)}{15}
-\sum_t\langle Q_t,M_t(F)\rangle\right\}.
```

Let $k_\lambda$ be the number of distinct orders of the three parts. A uniform six-set has shape $\lambda$ with probability $k_\lambda\prod_i\binom n{\lambda_i}/\binom{3n}6=P_\lambda+O(1/n)$, where $P_\lambda=k_\lambda6!/(3^6\prod_i\lambda_i!)$. Averaging the row inequalities and using positivity gives
```math
6(p+q)\ge b(2p+q)+\sum_\lambda P_\lambda m_\lambda-O(1/n).
```

For the first certificate $b=0$. For the second $b=127429777/100000000$. Here and only here for Theorem 11.1, apply $\operatorname{cr}(K_{n,2n})\ge Z(n,2n)$ to each cut of one colour against the other two. Summing counts a two-colour crossing twice and a mixed crossing once, so $2X+Y\ge3Z(n,2n)$ and $2p+q\ge2/9-O(1/n)$. The verifier gives the following exact values of $\sum_\lambda P_\lambda m_\lambda+2b/9$, respectively:
```math
\frac{5967137247914586031579927267}{6561000000000000000000000000},
\qquad
\frac{21182579413422556877428921}{22781250000000000000000000}.
```

Rounding down proves Theorem 11.1. For independent replay run the enumeration and then the certificate checker as specified in the programs README. The checker reconstructs every rooted product from the representatives, assigns each flag its index on first occurrence in the fixed file and loop order, and computes the partition minima and checks the recorded totals in exact rational arithmetic. No SDP solver is needed.

### 11.3 Independent odd pairs and vertex deletions

**Theorem 11.3 (conditional on a finite computation).**
Given the COMPUTED input $\operatorname{iocr}(K_{3,3,3})\ge15$ and [SS, Theorem 2], $\operatorname{iocr}(K_{n,n,n})\ge(19/27)A(n,n,n)-O(n^3)$.

*Proof.* In an arbitrary drawing now count independent edge pairs that cross oddly, of the two types $X,Y$. Restriction preserves the parity of each surviving pair. The three cuts and the independent-odd bipartite theorem of Schaefer and Štefankovič give $2X+Y\ge3Z(n,2n)=3n^4/4-O(n^3)$. In a uniform sample of three vertices per part, the two survival probabilities are $36/(n^2(n-1)^2)$ and $54/(n^3(n-1))$: a prescribed pair from a part survives with probability $6/(n(n-1))$, a singleton with probability $3/n$. The expected number is at least 15. As $X,Y=O(n^4)$ this yields $36X+54Y\ge15n^4-O(n^3)$. Multiply the two inequalities by $1/4$ and $1/72$ and add. The left side is $X+Y$ and the leading term is $19n^4/48=(19/27)A+O(n^3)$. ∎

The boosted SAT check at weight 14 uses the switch space described in Section 8. Deletion bounds of seven use Theorem 1.2; cut and two-part bounds of six and one use the independent-odd Zarankiewicz formula on $K_{3,6}$ and $K_{3,3}$. A total cap gives a cap on the weight outside each lower-bounded subgraph. It is legitimate to sort the incident odd-pair weights within each colour and then sort the three minima by permuting colours. Two solver engines returned UNSAT on the boosted encoding. A referee's plain runs returned UNKNOWN within their time limits. There is no independently checked UNSAT proof trace.

**Remark 11.4 (COMPUTED).** Exact segment tests in the drawings program give a $15$-crossing drawing of $K_{3,3,3}$ with deletion counts $(8,9,8)$ in each part. Every copy of $K_{2,3,3}$ is a vertex deletion: each of the three guest parts must occupy a distinct host part since different guest parts are completely joined. None has the optimum seven. Another $15$-crossing drawing has counts $(7,7,11)$ in each part. The optimality of these parent drawings uses $\operatorname{cr}(K_{3,3,3})\ge15$ (Section 8), separately from the coordinate checks. For $K_{3,3,4}$ and $K_{3,4,4}$ there are drawings attaining $A=25,40$, respectively. Deleting from a part of size three gives at least $13,23$ crossings respectively, above $12,20$. This gives existence at the construction value.

### 11.4 Seven-vertex strengthening

**Theorem 11.5 (ordinary crossings; PROVED with a finite computation).**
For every good drawing $D$ of $K_{n,n,n}$ we have $\operatorname{cr}(D)\ge(c-O(1/n))A(n,n,n)$. Without a bipartite crossing theorem, take $c=c_0$. With $\operatorname{cr}(K_{n,2n})\ge Z(n,2n)$, take $c=c_1$, where
```math
c_0=\frac{1482136074654147829}{1574640000000000000},\qquad
c_1=\frac{1508740535953007471}{1574640000000000000}.
```
In each case $\liminf_{n\to\infty}\operatorname{cr}(K_{n,n,n})/A(n,n,n)\ge c$. The constants round to $0.941254$ and $0.958150$, respectively.

<!-- end -->

**Lemma 11.6 (sphere exclusion; PROVED with a finite computation).**
At least 41 of the 683 classes of Lemma 11.2 cannot occur as induced restrictions of a good drawing on the sphere.

*Proof.* Here is the criterion for a connected class with an edge. For every four-set whose total is one, choose one of its two independent edge pairs. For each original edge, directed from its smaller label, permute all its chosen crossings. Subdivide the edges in these orders, identifying the two subdivision points for each chosen pair. Keep each original rotation. At each crossing with opposite arms $a,b$ and $u,v$, try both cyclic orders $(a,u,b,v)$ and $(a,v,b,u)$. In the resulting graph let $f$ count the cycles of the dart permutation that reverses a dart and takes the successor at its head. Accept if and only if some choice has $V-E+f=2$.

A realization supplies exactly such data: Axioms 1 and 2 give the totals, transverse crossings give alternating arms, and reflection realizes either common orientation. The connected planarization of a sphere drawing has disk faces, so Euler’s formula gives acceptance. No two segments have the same endpoints: two distinct original edges meet at most once, including a shared endpoint. Thus a dart is determined by its ordered endpoints. Conversely, replace vertices by oriented disks and edges by untwisted bands in the prescribed rotations. The boundary components are the dart cycles. Capping each with a disk gives a closed connected orientable surface with Euler characteristic $V-E+f$. It is a sphere precisely at two. Smooth each crossing vertex along opposite arms in its own disk. Every chosen pair crosses once, every other pair is disjoint in its interior, and each edge is simple. This realizes the specified rotations and marks. The only disconnected complete tripartite graphs in the atlas are edgeless and are realizable.

**Finite calculation.** Number the fixed six-vertex atlas from zero in the partition and representative order of Lemma 11.2. The rejected rows used here are
```math
\begin{gathered}
4,55,60,148,150,160,162,169,181,190,192,193,219,224,225,\\
252,282,331,339,347,386,418,431,433,440,444,458,477,482,\\
493,495,501,508,554,575,577,614,657,659,676,680 .
\end{gathered}
```
Each has connected underlying graph. Exhausting the two choices on every positive four-set, the product of edge permutations and all crossing rotations gives no acceptance on any listed row. No time or genus cutoff enters a rejection. Keep all 642 other rows, including those of unknown realizability. ∎

**Lemma 11.7 (seven-vertex universe; PROVED with a finite computation).**
Use the reduced data and equivalence of Section 11.1 on seven vertices. Require each of the seven deletions to belong to the retained six-vertex list. Require one simultaneous choice of crossing pairs to satisfy Axioms 1 through 3 on all seven vertices. There are exactly 164,909 such classes. Every seven-vertex restriction of a good drawing belongs to this universe.

*Proof.* Necessity follows by restriction and the sphere pairing. To enumerate the relaxation, label each sorted partition consecutively. Encode the cyclic order at a vertex by the orientation of each increasing neighbour triple. These signs determine the order: cut at its least neighbour and compare each other pair by its triple with that neighbour. Append the two-colour marks. Each bit has four-vertex support. For each deleted vertex, expand the retained six-vertex representatives to these coordinates by every bijection preserving the same-colour relation and both orientations. Join the seven lists by equality on every shared bit. For the first deletion one may keep one labelling per representative and assignment of parent colours to surviving colours: permutations within the parts and a simultaneous reflection extend over the omitted vertex. Include all assignments even when parent sizes tie. Every compatible word defines cyclic orders, since the vertex, its least neighbour and any three other neighbours occur together in a deletion. That deletion guarantees transitivity of their cut comparisons and agreement with their recorded triple sign. Its restrictions determine all its bits.

Test the full cycle equations by the fundamental-cycle syndrome and span test of Lemma 11.2. It suffices to use the upper triangle of basis pairs: $R+R^T$ in characteristic two counts ordered distinct adjacent pairs. On two cycles this is the sum of products of their degrees at each vertex, less two contributions for each shared edge, hence zero. For each passing word keep the least image under permutations preserving the colour partition and simultaneous reflection. Remove the canonical image of each submitted row from this set, requiring every removal to succeed and the final set to be empty.

| Shape | Joined words before the cycle and orbit tests | Distinct classes |
|---|---:|---:|
| 700 | 1 | 1 |
| 610 | 5 | 1 |
| 520 | 369 | 40 |
| 511 | 625 | 45 |
| 430 | 5433 | 846 |
| 421 | 39992 | 9426 |
| 331 | 176763 | 27481 |
| 322 | 982657 | 127069 |

The table records this exhaustive join. The original enumeration instead extended six-vertex parents by insertion in every cyclic gap, all rotations at the added vertex and all additional marks, then tested deletions, cycle equations and orbits. The GPT-based referee independently implemented the join and matched every orbit of that enumeration. Completeness concerns the stated relaxation; the list can include unrealizable classes. ∎

*Proof of Theorem 11.5.* Let $F$ be a uniform seven-set, $t$ its sorted shape, and $x,y$ its two crossing counts. Section 11.2 gives $\mathbb E(x,y)=35(p,q)$ and $\operatorname{cr}(D)/A=\mathbb E o(F)+O(1/n)$, where $o(F)=6(x+y)/35$.

Use three groups of flag matrices. First average the six root-size-four products of Section 11.2 over the seven deletions; their integer counts before lifting have denominator 8640. Next use root sizes $1,3,3,3$ with ordered colour strings $0,000,001,012$, respectively. Finally use every canonical five-vertex root type that occurs (23 types). For a five-root sort colour sizes, put equal colours consecutively and minimize the labelled rotation-and-mark encoding over the remaining labellings and common reversal. For each root use all ordered embeddings, colour permutations and common mirrors that give its fixed labelled type. With $s$ roots, split the other $7-s$ vertices into two unordered complementary sets of size $d=(7-s)/2$. Extend the ordered root on each side, identifying only permutations of its free labels. Add one to the unordered pair of resulting coordinates. For symmetric contraction count an off-diagonal pair once with its total multiplicity. Divide the counts in the four blocks by $280,2520,420,1260$, respectively, and in each five-root block by $30240=12(7)_5$.

These divisors are fixed across all rows. Each matrix is a positive fixed multiple of the unconditional random-injection matrix: the unspecialized divisor is $12(7)_s\binom{7-s}{d}/2$ for unordered splits. Mismatched roots contribute zero. Fixing the symmetry and the ordered root in the full drawing, two independent extensions give $vv^T$ as in Section 11.2. Their collision probability is at most $d^2/(3n-s)$. Conditional on disjointness one obtains exactly the complementary split on the uniform restriction. Thus the expected contraction against each fixed positive semidefinite matrix is at least $-O(1/n)$, also for the lifted matrices since a uniform deletion is a uniform six-set.

Write $S=10^{12}$, $B=60480S$. For each certificate the six lifted and four additional blocks have weights $R^TR/S$ for integer factors $R$. The first certificate uses no five-root terms. The second uses 370 terms in 20 of the 23 types, each of the form $wvv^T/S$ with a positive integer $w$ and integer column $v$. The quadratic forms are nonnegative sums of squares. Let $h(F)$ be the sum of all these contractions. Let
```math
L(t)=\sum_i\binom{t_i}{2}\binom{7-t_i}{2},\qquad
g(F)=6\{4(2x+y)-L(t)\}.
```
The multiplier of $g$ is $b=0$ for the first certificate and $b=1588902923/S$ for the second. All other external multipliers are zero.

**Exact row calculation (COMPUTED).** For each shape and certificate, use its integer partition coefficient $Y_t$ and compute
```math
m_t=\min_{F\text{ of shape }t}
       \{B[o(F)-h(F)-b g(F)]+60480Y_t\}.
```
For each pair of flag indices form the integer dot product of the corresponding factor columns (weighted for the five-root terms). For a seven-row product of denominator $a$, multiply each count by $60480/a$ and the dot product. For a lifted block sum the integer products from all seven deletions directly, since $7\cdot8640=60480$. Their total is $Bh(F)$. Subtract it and $Bbg(F)$ from $6B(x+y)/35$, add $60480Y_t$ and take the minimum over every row, including those outside the numerical optimization. The columns below give all the partition corrections. The computation uses integers throughout.

| Shape | $Y_t$ (first) | $m_t$ (first) | $Y_t$ (second) | $m_t$ (second) |
|---|---:|---:|---:|---:|
| 700 | 75850463 | 83668495680 | 50902621 | 33452435520 |
| 610 | 1041451609623 | 12545729712 | 1019922282886 | 80297048520 |
| 520 | -180515716980 | -35263706160 | 103228495864 | -1312992282488 |
| 511 | 112285201243 | -18013102184 | -12707277243 | -1183391438568 |
| 430 | -578896492034 | -12628212060 | -269239904609 | -1178191375816 |
| 421 | -913505835335 | -12112469444562 | -983610018090 | -60582695255896 |
| 331 | -1031034611116 | -15168248488 | -1050616554298 | -34622606524668 |
| 322 | -1529653103049 | -2242892732 | -1641361255023 | -89751345220070 |

Write $P_t=|\operatorname{Orb}(t)|7!/(3^7\prod_i t_i!)$, where the orbit consists of distinct orders of the three part sizes. The finite shape probability differs from $P_t$ by $O(1/n)$ by the hypergeometric formula. Each row satisfies
```math
o(F)\ge h(F)+bg(F)+\frac{\min(0,m_t)-60480Y_t}{B}.
```
For the second certificate only, apply the assumed bipartite lower bound to each global cut of one colour against the other two. As in Section 11.2, $2X+Y\ge3Z(n,2n)$ gives $2p+q\ge2/9-O(1/n)$. Each four-set contributes to $L$ once for each cut in which it splits two against two. In the independent equal-colour limit this gives $\mathbb E L=35\cdot3\binom42(1/3)^2(2/3)^2+O(1/n)=35\cdot8/9+O(1/n)$. Hence $\mathbb E g\ge-O(1/n)$. This expectation is the sole use of the bipartite theorem.

Take expectations and use the collision bound. The resulting constant $\sum_t P_t[\min(0,m_t)-60480Y_t]/B$ is exactly $c_0$ or $c_1$ above. All coefficients are fixed, so the error is uniform in the drawing. Apply the finite inequality to minimizing good drawings and take the liminf. The error constant is large; the argument supplies no useful small-order estimate. Both constants are below one. The balanced case of Harborth's conjecture remains open, and the source of the remaining gap is unknown. ∎

## 12. An unbalanced detector and a part of size four

**Theorem 12.1 (unbalanced local detector; PROVED).**
Under the node, field and binary tournament hypotheses of Lemma 2.2, the same detector conclusion holds for $N=2k+3$, $k\ge1$, with $(e_1,e_2)=(k+1,k-1)$ or its transpose. Equivalently the form $\mathcal B$ of Appendix A.2 is nondegenerate on each of these boxes.

*Proof.* Work first over $\mathbb F=\mathbb F_2(w_1,\ldots,w_N)$ on $V=\mathcal P_{k+1,k-1}$. Use the forms $\mathcal B,\mathcal A$ and the Lagrange identities (M1),(M2) of Appendix A.2. Write $f^T(X,Y)=f(Y,X)$. For $f,g\in V$ each degree of $fg^T$ is at most $2k=N-3$. Thus exchanging $p,q$ in the sum for $\mathcal B(g,f)$ gives symmetry by (M1) for $(X+Y)fg^T$. The diagonal identity of Lemma A.2 also holds: group $p,q$ and $q,p$ for the symmetric product $ff^T$, then apply (M1) to $Xff^T$. This gives
```math
\mathcal B(f,f)=\sum_p w_p\bigl(\lambda_p f(w_p,w_p)\bigr)^2 .
```
If zero, differentiate in $w_j$: derivatives of all squares vanish, even when coefficients depend on the nodes. Thus $f(w_j,w_j)=0$ for every $j$. The degree of $f(X,X)$ is at most $2k<N$, so $X+Y$ divides $f$.

Set $U$ equal to the symmetric subspace of $\mathcal P_{k-1,k-1}$. Both $U$ and $XU$ lie in $V$. The form $\mathcal A(f,g)=\mathcal B((X+Y)f,g)$ is symmetric on $V$: in $(X^2+Y^2)fg^T$ each summand has one degree at most $2k$, so (M1) applies to both. For two elements of $U$ their product $h$ is symmetric of degree at most $2k-2$ in each variable. As in Lemma A.3, grouping opposite orders and applying (M1) to $X^2h$ reduces their pairing under $\mathcal A$ to $\sum_p\lambda_p^2 w_p^2 h(w_p,w_p)$. This is zero by (M2) for $XYh$.

For $g\in U$ let $\Phi(g)=\mathcal A(g,Xg)$ and $G_{pq}=(w_p+w_q)g(w_p,w_q)$. Suppose some nonzero $g$ has $\Phi(g)=0$, and choose one of minimum $X$-degree. Then
```math
0=\sum_{p\ne q} L_{pq}\lambda_p\lambda_q w_q G_{pq}^2 .
```
Apply the derivation $\mathcal D_{2i}$ of Lemma A.5 for $0\le i\le k+1$. The maximal index $2k+2=N-1$ is allowed: the corresponding Lagrange moment is the constant one. Only $w_q$ differentiates, giving $\sum_p\lambda_p(\sum_{q\ne p}L_{pq}\lambda_q w_q^i G_{pq})^2=0$, since $L_{pq}^2=L_{pq}$. Next apply $\mathcal D_{2j+1}$ for $0\le j\le k-1$; its index is at most $N-4$. Only the outside weight differentiates, giving $\mathcal B(g,X^iY^j)^2=0$. Thus $g$ annihilates $V$, in particular itself. Divide by $X+Y$ to get $g=(X+Y)u$ with $u\in U$ nonzero of smaller degree. Testing against $Xu$ gives $\Phi(u)=0$, a contradiction.

Finally a kernel element $f$ is $(X+Y)h$ with $h\in\mathcal P_{k,k-2}$; for $k=1$ this box is zero. Otherwise put $h_1=(h+h^T)/(X+Y)$ and $h_0=h+Xh_1$. The first is symmetric with degrees at most $k-1$. The second is symmetric by substitution and its $Y$-degree is at most $k-1$. Thus both belong to $U$. Since $\mathcal A(h,V)=0$, testing against $h_1$ gives $\Phi(h_1)=0$ by symmetry and vanishing on $U\times U$. Then $h_1=0$; testing against $Xh_0$ gives $\Phi(h_0)=0$, so $f=0$. Transpose variables and tournament to obtain the reverse box. The determinant remains nonzero under field extension, and the unswapped test polynomial in Lemma 2.2 ranges over the transposed box. ∎

**Theorem 12.2 (additive deficit; PROVED).**
For $m\ge1,n\ge5$,
```math
\begin{aligned}
\operatorname{iocr}(K_{4,m,n})&\ge H(4,m,n)-\delta_4(m,n),\\
\delta_4(m,n)&=mn+2m+4n-10+2[m\text{ even}][n\text{ even}]
-[m\text{ odd}][n\text{ odd}].
\end{aligned}
```
The transposed estimate applies whenever $n\ge1,m\ge5$.

*Proof.* Use the grid and cycle identity from the proof of Theorem A (Section 8). Take $A=\{1,2,3,4\}$, $I=\{1,2\}$, $J=\{3,4\}$, $M=m+4$, $N=n+4$. Write $X,Y$ for the ceiling and floor of $(m+1)/2$, and $U,V$ for those of $(n+1)/2$. Use the box of separate degrees $(X,U,Y,V)$ in $(x,u,y,v)$. For $i\in I$ require the slice at $y=s_i$ to be divisible by $D_i=(u+t_i)\prod_{b\ne i}(v+t_b)$; for $j\in J$ require the slice at $x=s_j$ to be divisible by $D_j=(v+t_j)\prod_{b\ne j}(u+t_b)$. Products here run over $A$. Call this space $S$.

The cycle identity applies to any polynomial of row degrees at most $M-2$ and column degrees at most $N-2$ vanishing at the twelve off-diagonal phantom cells in either slot. Indeed full row and column sums vanish by interpolation, and at a doubled vertex its two added loop terms cancel. The remaining tensor lies in the cycle space in both slots, so Lemma 2.1 kills it. Apply this to $P(e,f)P'(f,e)(x+y)(u+v)$ for $P,P'\in S$. Degree bounds follow from $X+Y=M-3$, $U+V=N-3$. At a first-slot phantom the forward polynomial vanishes on $J$, the reversed one on $I$; reverse slots for a second-slot phantom. Equal rows and columns vanish. At a mixed adjacent pair with row $a$ first and column $a$ second, $x=s_a,v=t_a$ kills the forward factor on $J$ and the reversed factor on $I$. Reversal handles the opposite order. This gives exactly the isotropy identity of Section 8 on $T_D$ with nonzero diagonal weights $g(e,f)$.

For the dimension interpolate the row variables at $X+1,Y+1$ nodes including $s_3,s_4$ in the first and $s_1,s_2$ in the second; $X,Y\ge1$ even for $m=1$. Each grid entry is an independent copy of the column box $W$ of degrees $(U,V)$. In it, the multiples $W_a$ of $D_a$ have dimensions $U(V-2)$ on $I$ and $(U-2)V$ on $J$, as $U,V\ge3$. The codimensions are $c_1=3U+V+1$ and $c_2=U+3V+1$. At each of the four intersections $(j,i)$, counting both line constraints separately overcounts by $\operatorname{codim}(W_i+W_j)$. Factor $(u+t_i)(v+t_j)$ from this sum. The residual polynomials vanish at the four points with both coordinates drawn from the two remaining column nodes: one summand contains both residual $u$ factors and the other both $v$ factors. These evaluations are independent on the box $(U-1,V-1)$ by bilinear interpolation. Hence $\dim(W_i+W_j)\le UV-4$ and the overcount is at least $U+V+5=n+6$. The intersections are distinct entries. Therefore
```math
\begin{aligned}
\operatorname{codim}S&\le2(X+1)c_1+2(Y+1)c_2-4(n+6)\\
&=4mn+6m+8n-6+2[m\text{ even}][n\text{ even}].
\end{aligned}
```
The full dimension is $Z(M,N)$. Substituting $z(m+4)=z(m)+2m+2$ and its column counterpart in Section 1.1 gives $Z(M,N)-H(4,m,n)=3mn+4m+4n+4+[m\text{ odd}][n\text{ odd}]$. Subtraction yields $\dim S\ge H-\delta_4$.

For injectivity suppose $P\in S$ vanishes on $T_D$. For a target ordinary row $r$, split the other rows into sets of sizes $Y+1,X+1$ containing $I,J$ respectively. Let $L(x),L'(y)$ be their root products normalized to one at $r$. Apply the cycle identity to $PLL'(u+v)Q(u,v)$ for arbitrary $Q$ in the transposed box $(V,U)$. Degrees satisfy the bounds. At $I$ the first root product and the slice divisor kill first- and second-slot phantoms respectively; at $J$ the divisor and second root product do so. At $I$ they also kill row-first and column-first mixed adjacent pairs respectively, and at $J$ the same is true in exchanged roles. Equal columns vanish. Independent pairs have $P=0$ or $R_D=0$. All other equal rows vanish by the root products. What remains, after division by the squared row weight, is the detector of Lemma 2.2 on all $N$ columns for $F=P(r,u,r,v)$ with tournament $R_D(rc,rd)$ on distinct column indices. Hence $F=0$.

For a target $a\in J$ instead, put $I$ in the first set and $J\setminus\{a\}$ in the second. The eliminations off the target are unchanged. Use
```math
Q=(u+t_a)\prod_{b\ne a}(v+t_b)Q_0,\qquad
\deg_{u,v}Q_0\le(V-1,U-3).
```
At the target $D_a$ kills first-slot phantoms and row-first mixed pairs, and $Q$ kills second-slot phantoms and column-first mixed pairs. The sum now runs only over the $n$ ordinary columns. Write $F=P(s_a,u,s_a,v)=D_aF_0$. The product $FQ$ contains $\prod_{b\in A}(u+t_b)(v+t_b)$, cancelling the extra four denominators in each full column weight. Thus the remaining sum tests $F_0$ of bidegree $(U-3,V-1)$ against all $Q_0$ in its transpose with the ordinary-column Lagrange weights. For even $n=2q$ the box is $(q-2,q-1)$ and Lemma 2.2 applies. For odd $n=2k+3$ it is $(k-1,k+1)$ and Theorem 12.1 applies. Hence both target slices vanish.

Now $P(x,u,x,v)$ has degree at most $m+1$ in $x$ and $m+2$ distinct roots. Division by $x+y$ preserves all four slice divisors by coprimality and preserves vanishing on $T_D$ because independent pairs have different rows. A nonzero kernel element of least $x$-degree is impossible. Reversal permutes $T_D$, so the two evaluation images have dimension $\dim S$ each. Isotropy for the invertible diagonal form gives $2\dim S\le |T_D|=2\operatorname{iocr}(D)$. This proves the bound. ∎

The content is the deficit $mn+O(m+n)$. The contained $K_{m,n}$ and the independent-odd bipartite formula already give a ratio tending to one when both large parts grow, with an error of order $mn(m+n)$.

## Appendix A. The two imported statements, with proofs

The statements and the proofs of this appendix are from Schaefer and Štefankovič [SS]. We reproduce them so that the paper is self-contained. The pairing follows [SS, Section 3], reduced modulo 2; the idea of such a pairing goes back to Tutte [Tut]. The local detector follows [SS, Sections 4 and 6 to 8]. We added details on the degrees and on the hypothesis on $L$. Any error in this appendix is ours.

### A.1 The pairing

*Proof of Lemma 2.1.* *The red and blue curves.* Around each vertex $v$ take a small closed disk $\Delta_v$. The disks are disjoint, they contain no crossing, and $\Delta_v$ meets only the edges at $v$, each in one straight segment from $v$ to the circle $\partial\Delta_v$ (a *spoke*). Let $e_1\prec_v e_2\prec_v\dots\prec_v e_d$ be the edges at $v$. On $\partial\Delta_v$ choose $2d+2$ points in this counter-clockwise order:

```math
r_v,\ b_v,\ r_{v,e_1},\ b_{v,e_1},\ r_{v,e_2},\ b_{v,e_2},\ \dots,\ r_{v,e_d},\ b_{v,e_d},
```

such that the end of the spoke of $e_i$ is between $r_{v,e_i}$ and $b_{v,e_i}$, and close to both. The points $r_v,b_v$ are in the gap between the spokes of $e_d$ and $e_1$. The *red chord* of $e_i$ at $v$ is the segment from $r_v$ to $r_{v,e_i}$, and the *blue chord* is the segment from $b_v$ to $b_{v,e_i}$.

For an edge $e=vw$ let $e^\circ$ be the part of $e$ outside the open disks. Take a thin strip around $e^\circ$ (a *corridor*). The corridors of two edges meet only in small quadrilaterals around the crossings of the two edges. In the corridor of $e$ draw a *red track* from $r_{v,e}$ to $r_{w,e}$ and a *blue track* from $b_{v,e}$ to $b_{w,e}$, both piecewise linear and close to $e^\circ$, such that: at each crossing of $e$ with another edge $f$, each of the two tracks of $e$ crosses each of the two tracks of $f$ exactly once, and the four crossing points are distinct; the tracks of different edges have no other common points. Seen from $v$ along the spoke, the red point $r_{v,e}$ is on the right side of the edge and the blue point on the left side, because the order on the circle is counter-clockwise. The same holds at $w$, seen from $w$. So with respect to a fixed direction of $e$, the red track starts on one side of $e$ and ends on the other side, and the blue track does the opposite. Hence the red and the blue track of $e$ cross an odd number of times. We draw them so that they cross exactly once, at a point that is on no other track.

For an edge $e=vw$ let $e^{\mathrm r}$ be the path that consists of the red chord of $e$ at $v$, the red track of $e$, and the red chord of $e$ at $w$; it joins $r_v$ and $r_w$. Define $e^{\mathrm b}$ in the same way with blue. A red path and a blue path have finitely many common points, and each is a crossing. Define $R'(e,f)$ as the number of common points of $e^{\mathrm r}$ and $f^{\mathrm b}$ modulo 2, and extend $R'$ bilinearly.

*$R'$ satisfies (a), (b), (c).* (a) Let $e,f$ be independent. Their chords are in different disks. So the common points of $e^{\mathrm r}$ and $f^{\mathrm b}$ are the crossings of the red track of $e$ with the blue track of $f$, one for each crossing of $e$ and $f$. (b) Let $e\ne f$ have the common end vertex $v$; the other end vertices are different, because the graph is simple. Outside $\Delta_v$ the paths $e^{\mathrm r}$ and $f^{\mathrm b}$ have $\operatorname{cr}_D(e,f)$ common points. In $\Delta_v$ the red chord from $r_v$ to $r_{v,e}$ and the blue chord from $b_v$ to $b_{v,f}$ cross if and only if their end points alternate on the circle. In the counter-clockwise order that starts at $r_v$, the point $b_v$ is the next point. So the end points alternate if and only if $b_{v,f}$ comes after $r_{v,e}$, that is if and only if $e\prec_v f$. (c) For $f=e=vw$ the red and the blue chord of $e$ cross once in $\Delta_v$, because $b_{v,e}$ is the point after $r_{v,e}$; they cross once in $\Delta_w$; and the tracks cross once. The sum is $3$. So $R'=R$.

*Cycles.* Let $z$ be the edge set of a cycle of the graph $G$. The union of the paths $e^{\mathrm r}$, $e\in z$, is a closed piecewise linear curve $z^{\mathrm r}$: at each vertex $v$ of the cycle the two red chords meet in $r_v$. In the same way a cycle $z'$ gives a closed curve $z'^{\mathrm b}$. The two closed curves have finitely many common points, each of them a crossing, and $R(z,z')$ is their number modulo 2. Two closed curves in the plane with this property cross an even number of times. (Colour each point outside $z^{\mathrm r}$ by the parity of the number of its intersections with a general ray from the point; the colour changes exactly when one crosses $z^{\mathrm r}$ at a point that is not a self-crossing of $z^{\mathrm r}$, and a closed curve returns to its first colour. The crossings of $z'^{\mathrm b}$ with $z^{\mathrm r}$ are not at self-crossings of $z^{\mathrm r}$, because the crossing points of the tracks are distinct.) So $R(z,z')=0$. Every element of $Z_1(G;\mathbb F_2)$ is a sum of edge sets of cycles of $G$, and $R$ is bilinear. ∎

### A.2 The local detector

In this section $N\ge 3$, $\mathbb F=\mathbb F_2(w_1,\dots,w_N)$ with independent variables $w_p$, $\lambda_p=\prod_{q\ne p}(w_p+w_q)^{-1}$, $d_1=\lceil (N-3)/2\rceil$, $d_2=\lfloor (N-3)/2\rfloor$, and $L$ is a tournament on $\lbrace 1,\dots,N\rbrace$ with entries in $\mathbb F_2$. For $i,k\ge -1$ let $\mathcal P_{i,k}$ be the space of polynomials in $\mathbb F[X,Y]$ of degree at most $i$ in $X$ and at most $k$ in $Y$ ($\mathcal P_{i,k}=0$ if $i<0$ or $k<0$). Let $\mathcal V=\mathcal P_{d_1,d_2}$. Note that $d_1+d_2=N-3$, $2d_1\le N-2$ and $d_1-1\le d_2$. For polynomials $f,g\in\mathbb F[X,Y]$ define

```math
\mathcal B(f,g)=\sum_{p\ne q}L_{pq}\lambda_p\lambda_q(w_p+w_q)f(w_p,w_q)g(w_q,w_p)
```

and

```math
\mathcal A(f,g)=\sum_{p\ne q}L_{pq}\lambda_p\lambda_q(w_p+w_q)^2f(w_p,w_q)g(w_q,w_p).
```

So $\mathcal A(f,g)=\mathcal B((X+Y)f,g)$.

**Theorem A.1 (Schaefer and Štefankovič [SS, Theorem 3]).**
The bilinear form $\mathcal B$ is non-degenerate on $\mathcal V$: if $f\in\mathcal V$ and $\mathcal B(f,g)=0$ for all $g\in\mathcal V$, then $f=0$.

<!-- end -->

*Proof of Lemma 2.2 from Theorem A.1.* Let first $(e_1,e_2)=(d_1,d_2)$. The matrix $\bigl(\mathcal B(X^iY^k,X^{i'}Y^{k'})\bigr)$, with $0\le i,i'\le d_1$ and $0\le k,k'\le d_2$, has entries in $\mathbb F$ and is nonsingular by Theorem A.1. So it is nonsingular over $K$. Write $F=\sum\phi_{ik}u^iv^k$ with $\phi_{ik}\in K$. The hypothesis for $Q=u^{k'}v^{i'}$ says $\sum_{i,k}\phi_{ik}\mathcal B(X^iY^k,X^{i'}Y^{k'})=0$. So all $\phi_{ik}$ are $0$. Let now $(e_1,e_2)=(d_2,d_1)$. Put $\tilde F(u,v)=F(v,u)$, $\tilde Q(u,v)=Q(v,u)$ and $\tilde L_{pq}=L_{qp}$. Then $\tilde L$ is a tournament, and the exchange of the names $p,q$ in the sum turns the hypothesis for $F,Q,L$ into the hypothesis of the first case for $\tilde F,\tilde Q,\tilde L$. So $\tilde F=0$. ∎

We use these facts on the weights. By Lemma 2.3,

```math
\sum_p\lambda_pw_p^i=0\quad(0\le i\le N-2),\qquad \sum_p\lambda_pw_p^{N-1}=1 .
```

- (M1) If $f\in\mathbb F[X,Y]$ has degree at most $N-2$ in $X$, or degree at most $N-2$ in $Y$, then $\sum_{p,q}\lambda_p\lambda_qf(w_p,w_q)=0$, where the sum is over all pairs, the pairs $p=q$ included.
- (M2) If in addition $f$ is symmetric, then $\sum_p\lambda_p^2f(w_p,w_p)=0$. In the sum of (M1) the terms of $(p,q)$ and $(q,p)$ are equal for $p\ne q$ and cancel.

**Lemma A.2.**
The form $\mathcal B$ is symmetric on $\mathcal V$. For $f\in\mathcal V$, $\mathcal B(f,f)=\sum_pw_p\bigl(\lambda_pf(w_p,w_p)\bigr)^2$. If $f\in\mathcal V$ and $\mathcal B(f,f)=0$, then $X+Y$ divides $f$.

*Proof.* Let $f,g\in\mathcal V$. Exchange the names $p,q$ in $\mathcal B(g,f)$ and use $L_{pq}+L_{qp}=1$:

```math
\mathcal B(f,g)+\mathcal B(g,f)=\sum_{p\ne q}\lambda_p\lambda_q(w_p+w_q)f(w_p,w_q)g(w_q,w_p).
```

The terms with $p=q$ would be $0$, so this is the sum of (M1) for $(X+Y)f(X,Y)g(Y,X)$, which has degree at most $d_1+d_2+1=N-2$ in $X$. It is $0$. For $g=f$ the product $f(w_p,w_q)f(w_q,w_p)$ is symmetric in $p,q$. The terms of $(p,q)$ and $(q,p)$ in $\mathcal B(f,f)$ have the coefficients $L_{pq}$ and $L_{qp}$, with the sum $1$. So

```math
\mathcal B(f,f)=\sum_{p<q}\lambda_p\lambda_q(w_p+w_q)f(w_p,w_q)f(w_q,w_p)=\sum_{p\ne q}\lambda_p\lambda_qw_pf(w_p,w_q)f(w_q,w_p).
```

By (M1) for $Xf(X,Y)f(Y,X)$, of degree at most $N-3$ in $Y$, the sum over all pairs $(p,q)$ is $0$. So the sum over $p\ne q$ is equal to the sum over $p=q$, which is $\sum_pw_p\lambda_p^2f(w_p,w_p)^2$.

Let $\mathcal B(f,f)=0$. Put $c_p=\lambda_pf(w_p,w_p)\in\mathbb F$. In characteristic 2 the partial derivatives of a square are $0$. So $0=\partial(\sum_pw_pc_p^2)/\partial w_j=c_j^2$ for each $j$. Hence $f(w_j,w_j)=0$ for $j=1,\dots,N$. The polynomial $f(X,X)\in\mathbb F[X]$ has degree at most $N-3$ and $N$ distinct roots, so $f(X,X)=0$, and $X+Y$ divides $f$. ∎

Let $\mathcal U$ be the space of the symmetric polynomials in $\mathcal P_{d_1-1,d_1-1}$. It is contained in $\mathcal V$. If $g\in\mathcal U$, then $Xg\in\mathcal V$.

**Lemma A.3.**
The form $\mathcal A$ is symmetric on $\mathcal V$, and $\mathcal A(g_0,g_1)=0$ for all $g_0,g_1\in\mathcal U$.

*Proof.* Let $f,g\in\mathcal V$. As before, $\mathcal A(f,g)+\mathcal A(g,f)$ is the sum of (M1) for $(X^2+Y^2)f(X,Y)g(Y,X)$. The part with $X^2$ has degree at most $N-3$ in $Y$, and the part with $Y^2$ has degree at most $N-3$ in $X$. So the sum is $0$. Let $g_0,g_1\in\mathcal U$ and $g=g_0g_1$. It is symmetric, of degree at most $2d_1-2\le N-4$ in each variable. As in the proof of Lemma A.2,

```math
\mathcal A(g_0,g_1)=\sum_{p<q}\lambda_p\lambda_q(w_p^2+w_q^2)g(w_p,w_q)=\sum_{p\ne q}\lambda_p\lambda_qw_p^2g(w_p,w_q)=\sum_p\lambda_p^2w_p^2g(w_p,w_p).
```

The last step is (M1) for $X^2g(X,Y)$. The last sum is $0$ by (M2) for the symmetric polynomial $XYg(X,Y)$, of degree at most $N-3$ in each variable. ∎

**Lemma A.4.**
Every $h\in\mathcal P_{d_1-1,d_2-1}$ is of the form $h=h_0+Xh_1$ with $h_0,h_1\in\mathcal U$.

*Proof.* Let $h_1=(h(X,Y)+h(Y,X))/(X+Y)$. The numerator is symmetric, it is in $\mathcal P_{d_1-1,d_1-1}$, and it vanishes for $X=Y$. So $h_1$ is a symmetric polynomial of degree at most $d_1-2$ in each variable. Let $h_0=h+Xh_1$. Then $h_0(X,Y)+h_0(Y,X)=h(X,Y)+h(Y,X)+(X+Y)h_1=0$, so $h_0$ is symmetric. Its degree in $Y$ is at most $\max(d_2-1,d_1-2)\le d_1-1$, and by symmetry the same holds for $X$. ∎

For $g\in\mathcal U$ let $\Phi(g)=\mathcal A(g,Xg)$. Let $\mathcal D_i=\sum_r\lambda_rw_r^i\thinspace\partial/\partial w_r$ for $0\le i\le N-1$; it is a derivation of the field $\mathbb F$.

**Lemma A.5.**
For $0\le i\le N-1$: $\mathcal D_iw_p=\lambda_pw_p^i$; $\mathcal D_i\lambda_p=0$ if $i$ is even; $\mathcal D_i\lambda_p=\lambda_p^2w_p^{i-1}$ if $i$ is odd.

*Proof.* The first formula is the definition. For $r\ne p$ we have $\partial\lambda_p/\partial w_r=\lambda_p/(w_p+w_r)$, so $\lambda_r\thinspace\partial\lambda_p/\partial w_r=\lambda_p\thinspace\partial\lambda_r/\partial w_p$. Hence

```math
\mathcal D_i\lambda_p=\sum_r\lambda_rw_r^i\frac{\partial\lambda_p}{\partial w_r}=\lambda_p\sum_rw_r^i\frac{\partial\lambda_r}{\partial w_p}=\lambda_p\frac{\partial}{\partial w_p}\Bigl(\sum_r\lambda_rw_r^i\Bigr)+i\lambda_p^2w_p^{i-1}.
```

The sum in the bracket is the constant $0$ or $1$ for $0\le i\le N-1$. ∎

**Lemma A.6.**
If $g\in\mathcal U$ and $g\ne 0$, then $\Phi(g)\ne 0$.

*Proof.* Assume that there is a $g\ne 0$ in $\mathcal U$ with $\Phi(g)=0$, and take one of the smallest degree in $X$. Let $G_{pq}=(w_p+w_q)g(w_p,w_q)\in\mathbb F$. Since $g$ is symmetric,

```math
\Phi(g)=\sum_{p\ne q}L_{pq}\lambda_p\lambda_qw_qG_{pq}^2 .
```

Let $0\le i\le d_1$ and apply $\mathcal D_{2i}$; note $2i\le N-2$. A derivation kills squares in characteristic 2, and $\mathcal D_{2i}$ kills $\lambda_p$ and $\lambda_q$ (Lemma A.5). So only the factor $w_q$ is differentiated:

```math
\mathcal D_{2i}\Phi(g)=\sum_{p\ne q}L_{pq}\lambda_p\lambda_q^2w_q^{2i}G_{pq}^2=\sum_p\lambda_p\Bigl(\sum_{q\ne p}L_{pq}\lambda_qw_q^iG_{pq}\Bigr)^2 .
```

Here $L_{pq}^2=L_{pq}$ is used: **the entries of $L$ are in $\mathbb F_2$.** Let $0\le k\le d_2$ and apply $\mathcal D_{2k+1}$; note $2k+1\le N-2$. Now only the factor $\lambda_p$ is differentiated:

```math
\mathcal D_{2k+1}\mathcal D_{2i}\Phi(g)=\sum_p\lambda_p^2w_p^{2k}\Bigl(\sum_{q\ne p}L_{pq}\lambda_qw_q^iG_{pq}\Bigr)^2=\Bigl(\sum_{p\ne q}L_{pq}\lambda_p\lambda_qw_p^kw_q^iG_{pq}\Bigr)^2=\mathcal B(g,X^iY^k)^2 .
```

Since $\Phi(g)=0$, we get $\mathcal B(g,X^iY^k)=0$ for all $0\le i\le d_1$, $0\le k\le d_2$, so $\mathcal B(g,f)=0$ for all $f\in\mathcal V$. In particular $\mathcal B(g,g)=0$, and by Lemma A.2, $g=(X+Y)h$. The polynomial $h$ is symmetric, $h\ne 0$, $h\in\mathcal U$, and its degree in $X$ is smaller than that of $g$. For all $f\in\mathcal V$, $\mathcal A(h,f)=\mathcal B(g,f)=0$. With $f=Xh\in\mathcal V$ this is $\Phi(h)=0$. This contradicts the choice of $g$. ∎

*Proof of Theorem A.1.* Let $f\in\mathcal V$ with $\mathcal B(f,g)=0$ for all $g\in\mathcal V$. Then $\mathcal B(f,f)=0$, and by Lemma A.2, $f=(X+Y)h$ with $h\in\mathcal P_{d_1-1,d_2-1}$. So $\mathcal A(h,g)=\mathcal B(f,g)=0$ for all $g\in\mathcal V$. By Lemma A.4, $h=h_0+Xh_1$ with $h_0,h_1\in\mathcal U$. The polynomials $h_1$ and $Xh_1$ are in $\mathcal V$. By Lemma A.3,

```math
0=\mathcal A(h,h_1)=\mathcal A(h_0,h_1)+\mathcal A(Xh_1,h_1)=\mathcal A(h_1,Xh_1)=\Phi(h_1).
```

By Lemma A.6, $h_1=0$. So $h=h_0\in\mathcal U$, and $0=\mathcal A(h_0,Xh_0)=\Phi(h_0)$ gives $h_0=0$. Hence $f=0$. ∎

**Remark A.7 (the entries of $L$).** Theorem A.1 is false if $L$ is only assumed to satisfy $L_{pq}+L_{qp}=1$ with entries in a field that contains $\mathbb F_2$. Let $N=4$; then $\mathcal V$ has the basis $1,X$. If the same element $c$ is added to $L_{12}$ and to $L_{21}$, then $\mathcal B(1,1)$ and $\mathcal B(X,X)$ do not change, and $\mathcal B(1,X)$ changes by $c\lambda_1\lambda_2(w_1+w_2)^2$. Over an algebraically closed field, $c$ can be chosen so that $\mathcal B(1,X)^2=\mathcal B(1,1)\mathcal B(X,X)$; then the form is degenerate. The program `check_detector.py` has a numerical example. The first referee of this paper found this point.

## References

- **[Asa]** K. Asano, The crossing number of $K_{1,3,n}$ and $K_{2,3,n}$, J. Graph Theory 10 (1986), 1–8.
- **[Bal]** M. Balko, Proof of the Harary–Hill conjecture: an exposition, arXiv:2610.34444 (2026). Preprint.
- **[CHN]** K. Clancy, M. Haythorpe, A. Newcombe, A survey of graphs with known or bounded crossing numbers, Australas. J. Combin. 78 (2020), 209–296; arXiv:1901.05155 (version 2.0 of 8 December 2021 was read).
- **[GHLPRY]** E. Gethner, L. Hogben, B. Lidický, F. Pfender, A. Ruiz, M. Young, On crossing numbers of complete tripartite and balanced complete multipartite graphs, J. Graph Theory 84 (2017), 552–565; arXiv:1410.0720 (preprint title: Crossing numbers of complete tripartite and balanced complete multipartite graphs).
- **[Guy]** R. K. Guy, The decline and fall of Zarankiewicz's theorem, in: Proof Techniques in Graph Theory, Academic Press, New York (1969), 63–69. Not read; cited after [YLCY].
- **[Har]** H. Harborth, Über die Kreuzungszahl vollständiger, n-geteilter Graphen, Math. Nachr. 48 (1971), 179–188. Not read; the bound is used in the forms of [GHLPRY], [CHN] and [YLCY].
- **[HH]** F. Harary, A. Hill, On the number of crossings in a complete graph, Proc. Edinburgh Math. Soc. (2) 13 (1963), 333–338.
- **[Ho08]** P. T. Ho, The crossing number of $K_{1,m,n}$, Discrete Math. 308 (2008), 5996–6002. Not read; the inequalities are quoted from [YLCY].
- **[Ho13]** P. T. Ho, The crossing number of $K_{2,4,n}$, Ars Combin. 109 (2013), 527–537. Not read.
- **[HZ]** Y. Huang, T. Zhao, The crossing number of $K_{1,4,n}$, Discrete Math. 308 (2008), 1634–1638. Not read.
- **[KS]** M. Klešč, Š. Schrötter, The crossing numbers of join products of paths with graphs of order four, Discuss. Math. Graph Theory 31 (2011), 321–331. Not read; cited after [CHN].
- **[OAIa]** OpenAI, The crossing number of complete graphs, preprint dated 23 September 2026, <https://github.com/openai/math/tree/main/preprints/The-crossing-number-of-complete-graphs-September-23-2026>. Not used in the proofs; not read by us.
- **[OAIb]** OpenAI, The crossing number of complete bipartite graphs, preprint dated 23 September 2026, <https://github.com/openai/math/tree/main/preprints/The-crossing-number-of-complete-bipartite-graphs-September-23-2026>. Not used in the proofs of Theorems 1.1 and 1.2; not read by us.
- **[PT]** J. Pach, G. Tóth, Which crossing number is it anyway?, J. Combin. Theory Ser. B 80 (2000), 225–246.
- **[Sal]** G. Salazar, The proof of the Harary–Hill conjecture: a detailed exposition and an extension to rotation systems, arXiv:2611.03515 (2026). Preprint.
- **[SB]** N. Shanthini, J. B. Babujee, Crossing numbers for join of the tripartite graph with $nK_1$ and path, Int. J. Pure Appl. Math. 109(5) (2016), 13–22. Not read; cited after [CHN].
- **[Sch]** M. Schaefer, The graph crossing number and its variants: a survey, Electron. J. Combin., Dynamic Survey DS21.
- **[SS]** M. Schaefer, D. Štefankovič, Crossing numbers of complete graphs: the independent odd crossing number, arXiv:2611.21516, version 1 (16 November 2026). Preprint.
- **[Tut]** W. T. Tutte, Toward a theory of crossing numbers, J. Combinatorial Theory 8 (1970), 45–53.
- **[YLCY]** X. Yang, N. Lu, X. Chen, Y. Yang, The crossing number of the complete 4-partite graph $K_{1,1,m,n}$, arXiv:2201.09465 (2022). Preprint.
- **[YW]** X. Yang, Y. Wang, The conjecture on the crossing number of $K_{1,m,n}$ is true if Zarankiewicz's conjecture holds, Graphs Combin. 37 (2021), 1083–1088. Not read; the inequality is quoted from [YLCY].
- **[Zar]** K. Zarankiewicz, On a problem of P. Turán concerning graphs, Fund. Math. 41 (1954), 137–145.
- **[BLLPS]** J. Balogh, N. Layman, B. Lidický, F. Pfender, G. Salazar, S. Spiro and J. Volec, Crossing numbers of complete bipartite graphs, arXiv:2610.25204 (2026), <https://arxiv.org/abs/2610.25204>.
- **[Base]** Published ordinary crossing number of $K_{3,3,3}$, Bull. Malays. Math. Sci. Soc. (2025), <https://doi.org/10.1007/s40840-025-01868-8> (abstract).
- **[Fel]** S. Felsner, Theorem 9, <https://page.math.tu-berlin.de/~felsner/Paper/antipodal.pdf>.
- **[Ho04]** P. T. Ho, The crossing number of $K_{1,5,n}$, $K_{2,4,n}$ and $K_{3,3,n}$, Int. J. Pure Appl. Math. 17 (2004), 491–515. Cited from the review <https://zbmath.org/1060.05026>.
- **[OWH]** Ouyang, Wang and Huang, Theorem 3.2 and Lemma 2.3, <https://doi.org/10.1016/j.disc.2014.03.011>.
