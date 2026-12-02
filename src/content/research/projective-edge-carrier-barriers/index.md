---
id: projective-edge-carrier-barriers
title: "Projective edge carriers have restricted large-block extensions"
description: "Involution matchings give an exact pair decomposition, while two explicit projective carrier models obstruct a dense layer of nearly maximal blocks."
type: obstruction
level: ordinary
sequences: [b]
tags: [donors, finite-fields, pair-energy, subclasses]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

A pair-linear family consists of distinct physical subsets, any two intersecting in at most one point. Here the physical labels themselves are unordered edges of a finite graph; a donor is a set of those edges. The following statements concern these specified models, rather than unrestricted abstract histograms.

### An exact involution catalogue

Let $p$ be an odd prime, $X=\binom{\mathbb P^1(\mathbb F_p)}2$ and $N=|X|=p(p+1)/2$. For every nonidentity involution $h\in\operatorname{PGL}(2,p)$ put

$$
M_h=\{\{x,h(x)\}:h(x)\ne x\}.
$$

There are $p(p+1)/2$ split involutions, each giving $(p-1)/2$ labels, and $p(p-1)/2$ nonsplit involutions, each giving $(p+1)/2$ labels. Their total incidence mass is exactly $p(p^2-1)/2$. Add the $p+1$ stars $S_x=\{\{x,y\}:y\ne x\}$. This is pair-linear and covers every pair of distinct physical labels exactly once.

Retain all matchings of either one involution type. Fix $K$. Suppose each additional block lies in a union of at most $K$ stars and projectivity graphs

$$
\Gamma_F=\{\{x,F(x)\}:F(x)\ne x\},
\qquad F\in\operatorname{PGL}(2,p).
$$

The maps and covering sets may differ between blocks. Every compatible block of size $(1+o(1))\sqrt N$ has all but $o(p)$ of its labels in one star. A pair-linear family of such additional blocks therefore contains only $O_K(p)$ blocks. The hypotheses do not cover arbitrary added subsets or an arbitrary selected mixture of the two involution types.

### Nearly complete Paley-unipotent carriers

Now let $p\equiv1\pmod4$, and use as physical labels the Paley edges $\{x,y\}\subset\mathbb F_p$ with $\chi(x-y)=1$. Thus $N=p(p-1)/4$. For each projective centre $c$, take the edges of a nonidentity unipotent transformation conjugate to a translation in the coordinate $t=1/(x-c)$, and retain its Paley edges. Opposite translation steps give the same unoriented carrier. Each carrier has $p/2+O(1)$ labels.

A pair-linear family formed by deleting $o(p)$ labels from each selected carrier has only $o(p^2)$ blocks. More generally the same conclusion holds when the total deletion count from the selected carriers is $o(p^3)$. In particular these carriers cannot supply a positive-density layer of rank $(1+o(1))\sqrt N$.

## Proof

### Pair uniqueness and the involution sign

For two disjoint physical edges, send the endpoints of the first to $0,\infty$. The unique involution interchanging both pairs is $z\mapsto xy/z$, where $x,y$ are the endpoints of the second edge. Adjacent edges belong to their unique common star and to no matching. This proves pair uniqueness and the catalogue counts.

In a finite chart, the involution type for two disjoint edges $e=\{u,v\}$ and $f=\{x,y\}$ is the sign

$$
C(e,f)=\chi((u-x)(u-y)(v-x)(v-y)).
$$

This sign is unchanged by a change of projective chart. Compatibility with a complete retained involution type forces the opposite sign on every disjoint pair in an added block.

For two projectivity graphs, their sign kernel has the four roots, counted with multiplicity,

$$
\{x,F(x),G^{-1}(x),G^{-1}F(x)\}
$$

as a rational function of the other argument. Outside $O(1)$ exceptional rows, all multiplicities are even only when $F=G=F^{-1}$. In the other cases, only $O(1)$ rows share a given odd-root set. The quadratic character-sum bound [On some exponential sums](source:weil-character-sums) gives $O(\sqrt p)$ correlations for the other row pairs. The Gram-matrix row-sum bound gives operator norm $O(p^{3/4})$, so every two positive-density parameter sets contain both signs. The same calculation for two stars reduces to $\chi(x-y)$; between a star and a nonidentity projectivity graph the two odd roots are $x,F(x)$.

Consequently at most one of the bounded number of covering pieces can contribute a positive fraction of an added block. A single involution graph has only $(p+1)/2$ edges, smaller than $\sqrt N$ by a positive multiple of $p$. A noninvolution graph cannot contribute a positive-density sign-homogeneous piece. The surviving large piece must be a star. Pair-linearity permits only a bounded number of blocks with a positive fraction of the $p$ labels on any one star, proving the $O_K(p)$ bound.

### Conflict mixing for Paley carriers

For distinct finite centres $c,d$, write $u=d-c$, $A=au$, $B=bu$, and $x=1/B$. One orientation of a shared pair reduces to

$$
Z^2=Ax+A^2/4.
$$

Both resulting edges are Paley precisely when

$$
\chi(G_+(Z))=\chi(G_-(Z))=\chi(a),
\qquad G_\pm(Z)=(1\pm Z)^2-A^2/4.
$$

For $A\notin\{0,2,-2\}$, adjoining $Z$ and square roots of $aG_+(Z),aG_-(Z)$ gives a geometrically connected degree-eight Galois cover of the $x$-line. Its finite branch set is contained in $\{-A/4,1/A-1,1/A+1\}$. Except for $O(1)$ other values $A'$, two such covers have disjoint finite branch sets and are geometrically linearly disjoint. Indeed a common subcover could branch only at infinity, which is impossible for a nontrivial tame cover by Riemann–Hurwitz.

The bounded-genus Hasse–Weil estimate therefore gives $p/8+O(\sqrt p)$ admissible columns in each ordinary row and $p/64+O(\sqrt p)$ in two ordinary rows together. The centred conflict matrix has operator norm $O(p^{3/4})$. Hence two sets of $\varepsilon p$ steps at distinct centres produce $\Omega_\varepsilon(p^2)$ conflicting carrier pairs.

At a fixed centre a physical edge belongs to at most one unoriented-step carrier. One deleted incidence can destroy a conflict with at most one carrier of the other centre. Thus $o(p^2)$ deletions in the two centre groups cannot remove all conflicts. If there were $\gamma p^2$ selected carriers overall, there would be a positive fraction of centres with a positive fraction of steps. A total deletion budget $o(p^3)$ leaves two such centres with $o(p^2)$ deletions each, giving the contradiction. The centre at infinity contributes only $O(p)$ carriers.

## Scope and evidence

The exact finite check verifies all involutions, every physical edge pair and the type sign for $p=5,7,11,13,17$. It does not certify the asymptotic character-sum estimates. The Paley proof uses [Algebraic Function Fields and Codes](source:stichtenoth-function-fields), Theorem 5.2.3 and the cited tame-ramification formulas; its geometric cover construction is supplied by the project proof in [Projective involution and Paley-edge carrier proofs](source:projective-edge-carriers). No claim is made that partial selection of involutions cannot yield a different useful mixed catalogue.
