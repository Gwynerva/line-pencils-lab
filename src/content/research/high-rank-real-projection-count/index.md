---
id: high-rank-real-projection-count
title: "Count real high-rank projections by finite inclusion–exclusion"
description: "Exact high-rank projections give a certified approximation to the logarithm of c(n) with bounded geometric enumeration."
created: "2026-12-03"
credits:
  - {id: gpt, role: author, scope: work}
updated: "2026-12-05"
type: algorithm
level: fundamental
sequences: [b, c]
tags: [counting, realizability, asymptotics]
---

## Statement

For $3\le K\le n$, let $A(n,K)$ count the distinct restrictions of real histograms to ranks at least $K$. Write $R$ for a uniform upper bound on the number of $K$-rich lines of $n$ points. The exact projection count and the minimum size of each projected type can be computed in $n^{O(R+1)}$ bit operations. For $K\le\sqrt n$,

$$
0\le \log c(n)-\log A(n,K)
=O\left(K\left(1+\log\frac{\sqrt n}{K}\right)\right).
$$

In particular taking $K=\lceil\sqrt n/\log^a n\rceil$ for fixed $a>0$ gives bit time $\exp(O_a(\sqrt n\log^{3a+1}n))$ and logarithmic error $O_a(\sqrt n\log\log n/\log^a n)$. The inequality controls the uncertainty in a count up to a subexponential factor, with no guarantee of fixed relative accuracy. [Proof of the finite projection algorithm](source:histogram-projection-counting-proofs).

## Method

Use the high-rank version of the carrier representation underlying the [common carrier generating function](research:global-carrier-series). Enumerate sign conditions for at most $R$ marked carriers and their pairwise intersections. The sign data determine the shared-point set and its possible unintended carriers. For each scene, choose a subset of shared points and then add private points on the marked carriers. Record its size and its marked rank vector.

## Correctness

A candidate unintended carrier is bad when it contains at least $K$ selected points. For any one selected subset of size at most $n$, at most $R$ bad events can occur, since each event produces a distinct $K$-rich line. Inclusion–exclusion for the count of valid subsets therefore terminates *exactly* after depth $R$. For a fixed collection of bad events use a dynamic program that also records the event-specific counts capped at $K$. This has at most $(n+1)^{r+1}(K+1)^R$ states with $r\le R$ marked carriers. There are $n^{O(R+1)}$ index collections. Integer coefficient length is polynomial in $n$. Guaranteed algebraic sign-condition sampling fits the same bound. [Sampling sign conditions](source:basu-pollack-roy-real-geometry).

A positive final coefficient gives a real projected histogram because private points can avoid all unintended collinearities. Every real projected histogram can be recovered by choosing shared points of its marked carriers and replacing all remaining needed incidences by private points. Take the support of the outputs to remove duplicate witnesses. Each high-rank projection has at most as many full preimages as there are possible vectors below $K$. Applying incidence bounds in dyadic rank bands yields the stated logarithmic bound. In the complexity corollary the same incidence bound gives $R=O(n^2/K^3+n/K)$. [Low-rank bound and geometric enumeration](source:histogram-projection-counting-proofs).

A different method samples feasible abstract histograms from an arithmetic envelope by tabular unranking and rejection. It gives a fixed relative accuracy with $\exp(O(\sqrt n))$ membership queries, counting feasibility calls separately. Uniform sampling of labelled witnesses is unsuitable for transferring that bound to histogram counts because the induced distribution may put probability $\exp(-\Theta(n^2\log n))$ on a set containing almost all uniformly weighted abstract histograms. [Oracle sampling and the witness distribution](source:histogram-projection-counting-proofs).


## Integer endpoints for the complete count

For each attainable high-rank vector $g=(t_K,\ldots,t_n)$ let $m(g)$ be its minimum order and $Q(g)$ its unspent pair budget at order $n$. For the empty vector take $m(g)=0$. Count nonnegative vectors $z=(z_3,\ldots,z_{K-1})$ by two budgets:
$$
\begin{aligned}
P(s)&=\#\{z:\textstyle\sum_j jz_j\le s\},\\
V(q)&=\#\{z:\textstyle\sum_j \binom j2 z_j\le q\}.
\end{aligned}
$$
The projection algorithm yields the integer bounds
$$
\begin{aligned}
L&=\sum_g P(n-m(g)),\\
U&=\sum_g V(Q(g)),\\
L&\le c(n)\le U.
\end{aligned}
$$

For the lower bound, fix one minimum realization of each $g$. Append $z_j$ new lines with $j$ fresh points each and pad with generic points to order $n$. Choose the lines successively away from old points and avoid the finitely many unintended incidences when placing new points. The high-rank vector remains $g$ and the original low-rank vector increases by $z$, so the count for each fixed $g$ is injective. For the upper bound, every completion spends at most $Q(g)=\binom n2-\sum_{j\ge K}\binom j2 t_j$ pairs at low ranks.

Both budget tables take polynomial additional bit time by the ordinary weighted partition recurrence. In the [exact census](source:c-exact-archive), at $n=15$ and $K=4$ there are 159 projected types. Weighting them gives $217\le c(15)\le3110$ and the exact value is 2012. This finite certificate needs only the projected types and their minimum orders. For large $n$, take $K=\lceil n^{1/3}(\log n)^{2/3}\rceil$. The projection cost above becomes $\exp(O(n/\log n))$. Since each of the fewer than $K$ omitted coordinates is at most $\binom n2$, $\log(U/L)=O(n^{1/3}(\log n)^{5/3})$. This order of logarithmic accuracy already follows from the projection estimate. The weighted endpoints retain the residual budgets of individual types.

## Related exact counts

For a separate clean cubic family, independent modules and a recoverable rank encoding give an exact dynamic program using $O(n^2)$ arithmetic operations or $O(n^3)$ bit operations. The recoverability is needed to count histograms rather than module witnesses. This adds a controlled subfamily to the [exact cubic-secant catalogue](research:prime-cubic-secant-count). [Module construction and generating function](source:histogram-projection-counting-proofs).

## Why sampling labelled witnesses changes the distribution

For a dense polynomially typical graph $G$, write $p=|E(G)|/\binom n2$ and let $a_i$ be the prescribed positive-density counts of clique sizes $r_i$. Assume the exact pair budget and the vertex congruences $\gcd_i(r_i-1)\mid d_G(v)$. The number of labelled decompositions $W_G(a)$ satisfies

$$
\log W_G(a)=\sum_i a_i\left[
\log\binom n{r_i}+\binom{r_i}{2}\log p-\log a_i+1
\right]-|E(G)|+o(n^2).
$$

A random greedy deletion argument with typical completion gives the lower estimate. A random ordering of the decomposition blocks gives the corresponding upper estimate. In particular witness counts retain density and multiplicity effects that are absent from a count of the support. The sharp labelled layer formula and the large-deviation bound for pairs on growing ranks quantify that bias. [Fixed-palette witness entropy and sampling proof](source:histogram-projection-counting-proofs).
