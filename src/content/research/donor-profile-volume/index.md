---
id: donor-profile-volume
title: "Convex volumes approximate independently realizable donor profiles"
description: "An explicit rounding bound compares integral profile counts with a Minkowski-sum volume and yields a variational formula for the full abstract count."
type: theorem
level: fundamental
sequences: [b]
tags: [entropy, asymptotics, donors, convexity]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

For $1\le i\le d$, let $A_i\subset\mathbb Z_{\ge0}^r$ be finite, contain zero, and be downward closed coordinatewise. Assume every coordinate unit vector belongs to at least one $A_i$. There are $M_i$ independently usable donors of type $i$. Set

$$
S=\sum_i M_iA_i,\qquad
P=\sum_iM_i\operatorname{conv}(A_i),\qquad
M_*=\min_iM_i.
$$

Here $M_iA_i$ is an integer sumset, while multiplication of a convex body means dilation. If $M_*>r+d$, then

$$
\left(1-\frac{r+d}{M_*}\right)^r\operatorname{vol}_r(P)
\le |S|
\le\left(1+\frac r{M_*}\right)^r\operatorname{vol}_r(P).
$$

Thus the logarithmic error is $O(r(r+d)/M_*)$ when $M_*\gg r+d$. Independent realizability in one compatible donor geometry is essential.

## Proof

Put $\eta=(r+d)/M_*$. For an integer $x\in(1-\eta)P$, express $x$ by fractional template counts with type totals $(1-\eta)M_i$. An extreme feasible solution has at most $r+d$ positive coefficients across all types. Round them upward. This uses at most $M_i$ donors of every type and gives a coordinatewise superprofile of $x$. Downward closure removes its excess. Consequently, every integer point of $(1-\eta)P$ belongs to $S$. A downward-closed body has at least as many nonnegative integer points as its volume, by flooring coordinates into unit cubes. This proves the lower bound.

The disjoint unit cubes based at points of $S$ lie in $P+[0,1]^r$. Assign each coordinate unit segment to an admitting donor type. At most $r$ additional copies per type suffice, so

$$
P+[0,1]^r\subseteq
\sum_i(M_i+r)\operatorname{conv}(A_i)
\subseteq(1+r/M_*)P.
$$

Taking volumes proves the upper bound.

## Application to the full abstract count

Put $q=\sqrt N$. Use geometric rank windows from approximately $q/\log^2q$ to $q$, of relative width $1+\log^{-2}q$. For one pair-linear donor packing $\mathcal B$, let $T_j$ count donors in window $j$, and let $c_j$ be its lower rank endpoint. Discard types with $T_j<q\log^3q$. For the remaining types define

$$
A_j=\{0,e_k:4\le k\le c_j\},\qquad
P_{\mathcal B}=\sum_jT_j\operatorname{conv}(A_j).
$$

Then

$$
\log b(N)=\max_{\mathcal B}\log\operatorname{vol}(P_{\mathcal B})+o(q).
$$

The maximization is over capacity vectors having one compatible packing witness. Convex mixtures of unrelated witnesses are not permitted.

To justify the discarded types, choose a witness maximizing the original full-count window product. If their total rank width is $W$, their contribution is $O(W\log\log q)$. Euler's partition bound with parameter $q^{-3}$ bounds the complementary product by $(q-W)\log q+O(q)$. Since the full maximum is at least $q\log q-O(q)$, one has $W=O(q/\log q)$ and discarded logarithmic contribution $o(q)$. A common downward rank shift of $O(q/\log^2q)$ makes the remaining requests fit their original donors; lost low-rank counters have only $o(q)$ logarithmic coding cost. The displayed volume comparison now has uniform error $O(q/\log^3q)$.

Use the active rank coordinates of each witness; its dimension may depend on the witness. For active ranks in descending order, let $B_i$ be the number of retained donors that admit rank $i$. The volume is explicitly

$$
\operatorname{vol}_r(P_{\mathcal B})
=\det\left[\frac{B_i^{j-i+1}}{(j-i+1)!}\right]_{i,j=1}^r.
$$

Entries below the subdiagonal are zero and subdiagonal entries are one. This follows by dilating the integral suffix-capacity polytope, applying its binomial determinant count, and taking the leading Ehrhart coefficient. It computes the objective for a supplied witness; it does not solve the outer geometric maximization. The downloadable `check-volume.py` independently compares this determinant with the leading coefficient of exact lattice counts in 125 small nested-capacity cases.

## Comparing one donor witness across orders

Let $q=\sqrt{N_0}$, $Q=\sqrt N=\lambda q$, with $\lambda$ bounded above and below by positive constants. Use corresponding rank windows of integer widths $w_j,w'_j$, where $w'_j=\lambda w_j+O(1)$. Their retained total widths are $q-o(q)$ and $Q-o(Q)$; the number of windows satisfies $J\log N=o(Q)$. Assume the donor densities $T_j/w_j,T'_j/w'_j$ tend to infinity uniformly. Then $\sum_jw_j^2/T_j=o(q)$ and its target analogue hold. For the two **individual compatible witnesses**, put

$$
F(q,T)=\sum_j\log\binom{T_j+w_j}{w_j}.
$$

Then Stirling's formula gives

$$
\begin{aligned}
\frac{F(Q,T')}{Q}-\log Q
={}&\frac{F(q,T)}q-\log q\\
&+\frac1Q\sum_jw'_j
\log\frac{T'_j}{\lambda^2T_j}+o(1).
\end{aligned}
$$

For this specified comparison, equality of second coefficients is equivalent to the weighted logarithmic correction tending to zero. A sufficient condition for no loss is that its negative part be $o(Q)$; uniformly $T'_j\ge(1-o(1))\lambda^2T_j$ is a stronger sufficient condition.

This criterion evaluates a target witness after it has been built. It does not construct its geometry, and fractional pair balance alone does not supply that witness. If a concrete lifted table has $E=o(Q^3/\log^2Q)$ repeated physical pairs and target quotas at least $cQw'_j$, deleting at most $E$ individual block incidences and a common downward rank shift repairs the repetitions with only $o(Q)$ logarithmic loss. The proof and the distinction between actual conflicts and a fractional budget are in [Window, volume and two-anchor reductions for abstract histogram entropy](source:donor-entropy-reductions), `b-window-lift-criterion.md.txt`.

A supplied near-square-root block layer has a uniformly typical induced graph on almost all labels by the [near-square-root typical core](research:right-edge-typical-core). This supplies a structural core, while exact completion of exceptional vertices needs the additional hypotheses in [canonical triangle completion](research:canonical-donor-completion).

## A finite-scale sufficient condition for convergence

Put $B_n=(\log b(n)-\sqrt n\log\sqrt n)/\sqrt n$ and $B^+=\limsup B_n$ and $B^-=\liminf B_n$. The following condition reduces convergence to a finite number of donor quotas at each fixed accuracy. It does not construct those donors.

For $\delta=1/J\downarrow0$, take a maximizing-witness subsequence along $B^+$. After further subselection, let $\lambda_j$ be the limiting number of donors, divided by $n$, in the rank band $[j\delta\sqrt n,(j+1)\delta\sqrt n)$, for $1\le j<J$; include the upper endpoint in the final band. Then every $\lambda_j>0$, and

$$
B^+\le1+\sum_{j=1}^{J-1}\delta\log(\lambda_j/\delta)
      +O(\delta(1+|\log\delta|)).
$$

Suppose that, for every such $\delta$ and every sufficiently large target order $N$, one compatible packing on $N$ labels has **disjoint donor groups** consisting of:

- $(1-\eta_\delta)\lambda_jN+O(1)$ donors of length at least $(j\delta-o(1))\sqrt N$, for each $1\le j<J$;
- a separate $\alpha_\delta N+O(1)$ donors of length at least $\sqrt N-o(\sqrt N/\log N)$.

Here $\eta_\delta\to0$, $\alpha_\delta>0$, and $\delta|\log\alpha_\delta|\to0$. Errors are uniform within each group as $N\to\infty$ at fixed $\delta$. Then $B^-=B^+$. The same conclusion holds when these witnesses exist at lower-dense orders whose square roots are within $o(\sqrt N/\log N)$ below every target square root.

To prove the upper estimate, combine the fine-window weak-composition factors inside each coarse band. Windows intersecting band boundaries cost $o(\sqrt n)$. The pair-budget generating-function bound on ranks below $\delta\sqrt n$ contributes at most $\delta\sqrt n\log\sqrt n+O(\delta(1+|\log\delta|)\sqrt n)$. A zero $\lambda_j$ would force its normalized band contribution to negative infinity, contradicting the known lower bound $B_n\ge2-o(1)$.

For the lower estimate, shorten each group into the preceding, disjoint rank band. The separate reserve fills the final band up to $\sqrt N-o(\sqrt N/\log N)$. After first taking $N\to\infty$ and then removing a fixed small downward shift of the band boundaries, Stirling gives

$$
\begin{aligned}
B^-\ge{}&1+\sum_{j=1}^{J-1}\delta\log(\lambda_j/\delta)\\
&+(1-\delta)\log(1-\eta_\delta)
  +\delta\log(\alpha_\delta/\delta).
\end{aligned}
$$

The errors vanish as $\delta\downarrow0$. One donor supplies at most one requested rank; unused pairs become ordinary blocks, so distinct high-rank outputs remain distinct histograms. Fractional capacity, unrelated witnesses for different bands, and completion of an already supplied packing do not establish this hypothesis. The complete proof is in [window, volume and two-anchor reductions for abstract histogram entropy](source:donor-entropy-reductions), `b-coarse-quotas-transfer.md.txt`.

## Sources

The rounding theorem and the one-witness variational reduction are proved in [Window, volume and two-anchor reductions for abstract histogram entropy](source:donor-entropy-reductions). The nested-capacity determinant is the continuous counterpart of the [affine shortening determinant](research:affine-shortening-count), using [Affine donor capacities and exact shortening counts](source:affine-shortening). The alternative two-anchor reduction is the [two-anchor entropy reduction](research:two-anchor-entropy-reduction).

A finite-group pair-resource test for translated donor prototypes is the [subgroup-fiber resource bound](research:coset-fiber-budget). It excludes the stated rank-one matrix family from supplying a dense square-root-scale donor layer, without limiting other donor witnesses or scalar histogram counting.

A different exact variational formula applies to a fixed finite menu of donors with bounded numbers of parts: the [finite donor-menu entropy formula](research:finite-donor-menu-entropy). Its joint-law constraints cannot be replaced by two moment budgets.
