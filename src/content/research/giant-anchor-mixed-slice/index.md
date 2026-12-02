---
id: giant-anchor-mixed-slice
title: "Mixed ranks around one large block: interior counts and dense faces"
description: "Two pair budgets determine the full interior, an explicit polytope gives its leading count, and local integer lattices classify dense saturated faces."
type: theorem
level: ordinary
sequences: [b]
tags: [exact-counting, subclasses, designs, asymptotics]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

Work with abstract pair-linear systems on $n$ points.

Fix a finite nonempty set $\mathcal R\subseteq\{3,4,\ldots\}$. There is exactly one block of rank $k>\max\mathcal R$; all other blocks have ranks in $\{2\}\cup\mathcal R$. Put $m=n-k$, and assume $\alpha m\le k\le\beta m$ for fixed $0<\alpha\le\beta<\infty$. For every integer $j\ge2$, put $w_j=\binom j2$. Write

$$
\begin{aligned}
E&=\binom m2,&X&=km,\\
W&=\sum_{r\in\mathcal R}w_rt_r,
&U&=\sum_{r\in\mathcal R}(r-1)t_r.
\end{aligned}
$$

Every realizable profile satisfies $W\le E+X$ and $W-U\le E$. Conversely, for fixed $\epsilon>0$ and all sufficiently large $m$, every nonnegative integer vector satisfying

$$
W\le E+X-\epsilon m^2,\qquad
W-U\le E-\epsilon m^2
$$

is realizable. The count inside this interior is exactly the sum of coefficients of

$$
\prod_{r\in\mathcal R}
\frac1{1-x^{w_r}y^{w_{r-1}}}
$$

with $x$-degree at most $\lfloor E+X-\epsilon m^2\rfloor$ and $y$-degree at most $\lfloor E-\epsilon m^2\rfloor$. The ordinary coordinate is $t_2=E+X-W$. These are complete counts in the specified class, independent of how many incidence witnesses a vector has. [Mixed ordinary ranks around one macroscopic abstract block](source:giant-anchor-mixed-slice).

## Proof

A rich block meets the anchor in at most one point. If it does, a rank-$r$ block uses $r-1$ cross pairs and $w_{r-1}$ exterior pairs; otherwise it uses $w_r$ exterior pairs. Thus the cross expenditure is at most $\min(X,U)$, proving necessity.

For sufficiency, choose integer numbers $a_r\le t_r$ of anchor-meeting blocks. A greedy prefix of the requested blocks, weighted by $r-1$, places the cross expenditure within $O_{\mathcal R}(1)$ of any desired intermediate value. The strict inequalities allow a choice leaving $\Omega(m^2)$ slack in both resources.

Give every rank and anchor-meeting status its own color, and increase each requested count by a small fixed multiple of $m^2$. Independently color physical pairs with probabilities proportional to their use by that color's clique template. A colored root pair has the same expected extension degree for either allowed pair type. Bounded differences give uniform concentration and the fixed clique size gives negligible pair codegrees. Pippenger–Spencer supplies slightly more than the requested number of pair-disjoint cliques in every color. Retain the requested counts, add the anchor, and fill unused pairs by ordinary blocks. [Asymptotic edge coloring of nearly regular hypergraphs](source:pippenger-spencer).

## The leading count for the whole class

If $k/m\to\kappa\in(0,\infty)$ and $d=|\mathcal R|$, the number of **all** profiles in the class, divided by $m^{2d}$, tends to

$$
\operatorname{vol}\left\{x\ge0:
\sum_rw_rx_r\le\frac12+\kappa,
\ \sum_rw_{r-1}x_r\le\frac12\right\}.
$$

The necessary polytope and sufficient interiors squeeze the lattice count because their boundaries have zero volume. Thus unclassified thin boundary regions do not affect the leading coefficient.

It is explicit. Put $a_0=0$, $a_r=r/(r-2)$ and $\tau=1+2\kappa$. All these nodes are distinct. The volume equals

$$
\frac1{d!\prod_r2w_{r-1}}
\sum_{j\in\{0\}\cup\mathcal R}
\frac{(\tau-a_j)_+^d}
     {\prod_{i\ne j}(a_i-a_j)}.
$$

After $z_r=2w_{r-1}x_r$, this is the volume of a standard simplex cut by $\sum a_rz_r\le\tau$. Integrating its last coordinate proves the formula by induction; the final coefficient is the elementary interpolation identity for the distinct nodes.

## The fully exterior-saturated face

Fix an active subset $\mathcal S\subseteq\mathcal R$ and $\delta>0$. Suppose $t_r\ge\delta m^2$ for $r\in\mathcal S$, with all other multiplicities zero, and

$$
W-U=E,\qquad D:=km-U\ge0.
$$

Every rich block must meet the anchor, and $D=t_2$. Put $s_r=r-1$, $a_r=r-2$,

$$
g_A=\gcd_r s_r,\qquad g_E=\gcd_r a_r,
\qquad \Lambda=\operatorname{span}_{\mathbb Z}\{(1,a_r):r\in\mathcal S\}.
$$

For all sufficiently large $m$, realizability is equivalent to the following arithmetic test. Constants are allowed to depend on the fixed class parameters.

1. Require $g_E\mid m-1$. Put $\lambda_A=m\bmod g_A$ and require $D\ge k\lambda_A$.
2. With at least two active ranks, choose one $a_0$, put $g_D=\gcd_r(a_r-a_0)$ and $d_V=g_D/g_E$. Let $\lambda_V$ be the least nonnegative solution modulo $d_V$ of

   $$
   m-1-a_0(k-e')\equiv0\pmod{g_D}.
   $$

   Require $D\ge m\lambda_V$.
3. With one active rank, require the constant exterior missing degree $e'_*=k-(m-1)/a_r$ to be an integer at least zero, and $D=me'_*$.
4. If $D<D_0$ for a sufficiently large fixed constant $D_0$, additionally test for a simple bipartite graph with $D$ edges, whose degrees $e_y$ on the anchor and $e'_v$ outside satisfy

   $$
   e_y\equiv m\pmod{g_A},\qquad
   (k-e'_v,m-1)\in\Lambda.
   $$

Only $D$ nonisolated vertices on either side need be considered in this final constant-size test; pad by zero degrees and use the Gale criterion. With several active ranks, bounded $D$ forces $\lambda_A=\lambda_V=0$; with one rank it forces $D=0$ eventually. [A theorem on flows in networks](source:gale-network-flows).

### Proof of the boundary test

The graph is precisely the set of uncovered cross pairs. At an anchor vertex, the covered degree is a sum of $s_r$; at an exterior vertex the covered cross and exterior degrees are sums of $(1,a_r)$. This proves necessity, including the minimum allowed missing degrees. The global degree congruences follow from the prescribed multiplicities.

For sufficiency, construct the missing graph first. For large $D$ below a small fixed multiple of $m^2$, distribute increments in the permitted degree congruence classes as evenly as possible. Both degree sequences differ from their means by $O(1)$. Their maximum degree $\Delta$ satisfies $D\ge\Delta^2$ after choosing the small-density and large-constant cutoffs. The Gale inequalities follow: for prefixes below $\Delta$, their right side is at least $tD/\Delta\ge t\Delta$; for larger prefixes it is the full total $D$. For bounded $D$, the explicit finite test supplies the graph. A positive fixed missing density is handled by the interior-style random coloring.

One elementary lattice-rounding lemma then supplies exact color quotas. For a fixed integer matrix $L$, an integral total $T$, and $\mu=T/N'$, suppose $b_j$ lie in the integer image of $L$, satisfy $b_j=L\mu+O(1)$ and $\sum_jb_j=LT$. There exist integer rows $x_j=\mu+O(1)$ with $Lx_j=b_j$ and $\sum_jx_j=T$. Round locally using bounded preimages of finitely many residual vectors; distribute the remaining kernel discrepancy evenly using a fixed integer kernel basis.

Apply the lemma to the anchor weights $s_r$ and to the exterior matrix with columns $(1,a_r)$. The positive-density rank hypothesis makes all quotas positive. Random colorings with exact row quotas, followed by bounded-load swaps, enforce column quotas while preserving every required fixed-order typicality test. For a sparse missing graph, keep its edges fixed and use one active color as the swap buffer. The resulting graphs meet the local and global typed-clique divisibility conditions. Keevash's partite typical-decomposition theorem gives the required cliques. [The existence of designs II](source:keevash-designs-ii).

The count is obtained from the coefficient of $x^E$ in

$$
\prod_{r\in\mathcal S}
\frac{x^{L_0w_{r-1}}y^{L_0s_r}}
     {1-x^{w_{r-1}}y^{s_r}},
\qquad L_0=\lceil\delta m^2\rceil,
$$

retaining exactly those $y$-degrees $U$ whose $D=km-U$ passes the test. Active sets create no duplicates because they are recovered from the positive multiplicities.

## A different face with no ordinary pairs

Keep the same dense active-rank hypothesis, but assume

$$
W=E+X,\qquad U\ge X+\epsilon m^2.
$$

For all sufficiently large $m$, realizability is equivalent to

$$
g\mid m,\qquad g\mid m-1+k,
\qquad g=\gcd_{r\in\mathcal S}(r-1).
$$

Now positive proportions of both anchor-meeting and wholly exterior blocks are needed. Necessity follows from the anchor degree lattice and the exterior lattice generated by $(1,s_r-1)$ and $(0,s_r)$. For sufficiency, choose anchor-meeting counts $A_r=(X/U)t_r+O(1)$ with $\sum_rs_rA_r=X$, using a fixed Bézout correction. Both subtypes remain dense. The lattice-rounding lemma, quota-preserving random colorings and typical clique decompositions complete all pairs. Wholly exterior colors use the ordinary typical-decomposition theorem. [Typical clique decompositions in Counting designs](source:keevash-counting-designs).

The count is the coefficient sum with $x$-degree $E+X$ and $y$-degree at least $\lceil X+\epsilon m^2\rceil$ in

$$
\prod_{r\in\mathcal S}
\frac{x^{L_0w_r}y^{L_0s_r}}{1-x^{w_r}y^{s_r}}.
$$

The intersection $U=X$ belongs to the previous face and has its different exterior lattice. Sparse active ranks and the remaining unsaturated thin boundary are not classified here. The onset constants, including $D_0$, are not numerically extracted. The congruent uniform-rank interval in the [uniform-rank one-anchor count](research:giant-anchor-uniform-slice) has a separate scope; the general typed framework is the [typed-anchor decomposition criterion](research:typed-anchor-decomposition).
