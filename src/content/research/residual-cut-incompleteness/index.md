---
id: residual-cut-incompleteness
title: "Cut tests do not certify triangle completion of a donor packing"
description: "An explicit affine donor family passes every cut inequality with a quadratic margin but its fixed residual has a quadratic fractional triangle deficit."
type: theorem
level: ordinary
sequences: [b]
tags: [donors, graphs, constructions, obstructions]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

For every sufficiently large affine-plane order $Q$, there is a pair-linear packing on $N=Q^2$ labels with $(1/2+o(1))N$ blocks of size $Q$ and all its other blocks of size $\Theta(Q)$. Its uncovered-pair graph $G$ satisfies

$$
\max_{S\subseteq V(G)}e_G(S,V\setminus S)
\le \frac23e(G)-\Omega(N^2),
$$

but every fractional triangle packing in $G$ leaves $\Omega(N^2)$ edges uncovered. All blocks are disjoint parts of lines in one affine plane. [Residual cut certificates and limits of donor partition models](source:residual-completion-barriers).

This obstructs completion of the **specified packing**. It does not show that its rich histogram has no alternative realization admitting a triangle completion, and it is not an upper bound on $b(n)$.

## Proof

### Finite certificate

Use colors $A,B,O_1,\ldots,O_5$, with relative masses $1,3/5,1,\ldots,1$ and total mass $33/5$. Independently on every affine line, keep the full line with probability $1/2$, separate color $B$ from its complement with probability $10/30$, and separate color $O_j$ from its complement with probability $1/30$ for each $j$.

The expected residual has no edges within a color. In units $1/[30(33/5)^2]$, its edge masses are

$$
E_{AB}=6,\quad E_{AO_j}=1,\quad
E_{BO_j}=33/5,\quad E_{O_iO_j}=2\ (i\ne j).
$$

The total mass is $64$. A fractional cut is affine in each color's selected fraction, so its maximum is attained by whole color classes. If $j$ ordinary colors are on $B$'s side, the two choices for $A$ give cut masses

$$
39+\frac{22}{5}j-2j^2,
\qquad
38+\frac{12}{5}j-2j^2.
$$

Their maximum for $0\le j\le5$ is $207/5<128/3$. Thus all fractional cuts have a strict margin below two thirds of the total mass.

Every triangle using an $AB$ edge also uses an $AO_j$ edge. The former have total mass $6$, the latter only $5$, so at least one unit of $AB$ mass remains uncovered. Equivalently, give $AB$ edges dual weight $-1$, $AO_j$ edges weight $+1$, and all others weight zero. Every triangle has nonnegative weight but the whole residual has negative weight.

### Realizing all cuts simultaneously

Independently color points in the prescribed proportions. Hoeffding's inequality and a union bound over the $Q(Q+1)$ lines give a coloring with every color's proportion within $o(1)$ on every line. All nonempty parts consequently have size $\Theta(Q)$.

Condition on this coloring and choose the line partitions independently. Let $X$ be residual adjacency minus its conditional expectation. For $x\ne y$, at most $Q$ terms of $(XX^{\mathsf T})_{xy}$ use the line $xy$. Other terms have mean zero, and each can be dependent on only $O(Q)$ other terms. Hence

$$
\mathbb E[(XX^{\mathsf T})_{xy}^2]=O(NQ+Q^2),
\qquad
\mathbb E\|XX^{\mathsf T}\|_F^2=O(N^3Q)=o(N^4).
$$

Markov's inequality gives $\|X\|_{\mathrm{op}}=o(N)$ with probability tending to one. All cut masses, the total edge mass and the two dual-certificate masses therefore differ from their finite-color values by $o(N^2)$ simultaneously. The strict margins survive. Pair-linearity follows because every physical pair lies on exactly one original affine line.

## A separate obstruction to realizing a residual model

There is an additional constraint when a residual is proposed as the result of splitting a nearly complete family of long donors. Suppose the parent family has minimum block size $k_0\to\infty$ and initially misses $e_0=o(N^2)$ pairs. For three distinct fixed color classes of positive density, let $C_{ij}$ be the fraction of cross-color pairs covered after disjointly partitioning each donor. Then

$$
C_{ij}+C_{jk}\le1+C_{ik}
+O\!\left(\sqrt{e_0/N^2+1/(k_0-1)}\right).
$$

For a centered color indicator $f$, pair-linearity gives

$$
\sum_D\left(\sum_{x\in D}f_x\right)^2
=\sum_x(r_x-1)f_x^2
-2\sum_{xy\text{ initially uncovered}}f_xf_y.
$$

Since $r_x(k_0-1)\le N-1$, the right side is $O(e_0+N^2/(k_0-1))$. Cauchy–Schwarz compares actual cross-color donor weights with size-squared weights to the displayed error. Choose a donor with probability proportional to its squared size and one point of each color inside it. Being in the same part is transitive, which proves the inequality.

For example, five cyclic shifts of $\sqrt{3/137}(5,0,3,3,0)$ give a nonnegative Gram coverage model whose residual passes all cut tests but has a fractional triangle deficit. Its coverage values on a suitable triple are $90/137,90/137,27/137$, violating $90/137+90/137\le1+27/137$. Thus this particular model cannot arise by splitting such a parent packing. The seven-color construction above supplies an actual affine residual instead; the two obstructions address different questions.

The complete arguments, including the five-color certificate and its slower-growing-rank realization, are in [Residual cut certificates and limits of donor partition models](source:residual-completion-barriers). Positive completion criteria require additional hypotheses, as in [canonical triangle completion](research:canonical-donor-completion) and the [multipole donor construction](research:multipole-donor-menus).

The full finite color-coverage cone and the additional transitivity restriction for whole-coset packings are characterized in the [donor color-coverage criterion](research:donor-color-coverage). Its general converse uses slowly growing ranks and does not construct an arbitrary square-root-scale donor law.
