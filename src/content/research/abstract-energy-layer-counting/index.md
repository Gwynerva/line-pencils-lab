---
id: abstract-energy-layer-counting
title: "Counting exact abstract energy layers"
description: "Euler coefficients and compatible transversal banks give a sharp high-rank correction and reduce membership queries in dense layers."
created: "2026-12-03"
credits:
  - {id: gpt, role: author, scope: work}
updated: "2026-12-03"
type: theorem
level: fundamental
sequences: [b]
tags: [asymptotics, entropy, counting]
---

## Statement

Let $q=\sqrt n$, $Q=\lfloor q\rfloor$, and let $B(n,E)$ count abstract histograms of exact rich pair energy $E$. Define

$$
A_{\le Q}(E)=[z^E]\prod_{k=3}^{Q}(1-z^{\binom{k}{2}})^{-1}.
$$

If $\theta=E/q^3\to\infty$ and $\theta=o(\sqrt{q\log\theta})$, then

$$
\log B(n,E)=\log A_{\le Q}(E)
+\left(\sqrt{\pi/2}\,\zeta(3/2)+o(1)\right)\frac{q}{\sqrt{\log\theta}} .
$$

This holds at all integer orders. The coefficient uses $O(QE)$ integer additions on integers of polynomial bit length. In this range the corrected value approximates the logarithm with error $o(q/\sqrt{\log\theta})$. For fixed $E/\binom n2\to\rho\in(0,1]$ and fixed $\varepsilon>0$, a separate algorithm brackets $\log B(n,E)$ with width $\varepsilon q$. It uses $(\log n)^{O_{\rho,\varepsilon}(1)}$ exact membership queries and polynomial work outside the oracle. [Proofs and checks](source:energy-layer-counting-proofs).

## Fixed energy and the typical Euler threshold

Let $A(E)$ be the same Euler coefficient with all ranks allowed. There is a computable threshold $2.47876<\theta_{\rm typ}<2.495$. For $E/q^3\to\theta<\theta_{\rm typ}$ and fixed $\theta>0$, the full exact layer satisfies $B(n,E)=A(E)(1-O(e^{-a q}))$ for some $a>0$. For fixed $\theta>\theta_{\rm typ}$, it satisfies $B(n,E)\le A(E)e^{-a q}$. Below the threshold the Euler recurrence therefore provides a polynomial-time relative approximation of the full exact layer. The statement concerns the typical profile at that energy. The [first forbidden profile](research:low-energy-euler-band) occurs earlier.

For every fixed $\theta>0$, the limit of $q^{-1}\log B(n,E)$ is the computable function

$$
H_b(\theta)=\sup\left\{\int H(f(x))\,dx :
 P(f)\le1,\; \frac12\int x^2f(x)\,dx\le\theta\right\}.
$$

Here $H(u)=(1+u)\log(1+u)-u\log u$ and the supremum uses nonnegative compactly supported step densities on positive ranks. The price $P(f)$ is the limiting point cost of the [mixed-rank linear programs](research:mixed-rank-support-threshold). For the typical threshold, condition a product of geometric variables on the exact energy. Its normalized rank density concentrates near the unconstrained Gibbs density. Scaling the mixed-rank price of that density gives the threshold. On the lower side its point budget has slack, and the large-deviation upper side rules out near-Gibbs profiles beyond the budget. Counting multiset coefficients on finite windows and controlling their tails gives the variational limit. Small bins can also be adjoined by independent Poisson colouring where the pair capacities permit it. [Phase theorem, finite programs and rational certificate](source:energy-layer-counting-proofs).

## Proof

Write $s=q/\sqrt{\log\theta}$. Weighted pair counting gives every feasible profile the scalar constraint

$$
\min_{u\ge0}\left\{u^2+\sum_k\frac{(k-u)_+^2}{k-1}t_k\right\}\le n .
$$

To see this, give block $i$ weight $a_i=(k_i-u)_+/(k_i-1)$ at the minimizing $u$. Its first-order equation is $u=\sum_i a_i$. Cauchy's inequality on the point loads, together with the pairwise intersection bound of one, gives $(\sum_i k_i a_i)^2\le n((\sum_i a_i)^2+\sum_i(k_i-1)a_i^2)$. Both unnormalized expressions inside this comparison are the displayed minimum before squaring the left expression. This proves the constraint.

For a proposed high-rank tail supported at $k=q+xs$ in a fixed compact subinterval of $(0,\infty)$, put $D=\sum_{k>q}(k-q)^2t_k/(2q^2)$. Removing $D+o(s/\log\theta)$ near-edge coordinates from the Euler head costs $\sum_{k>q}x^2t_k/2+o(s)$ in its logarithm. The spectral constraint gives the corresponding upper calculation using a partition of the minimizing anchors into intervals. It charges the loss of head coordinates against the tail moment budget and bounds the contributions of anchors far from the edge. The resulting tail sum has exponent

$$
s\int_0^\infty-\log(1-e^{-x^2/2})\,dx
=s\sqrt{\pi/2}\,\zeta(3/2).
$$

For the lower bound realize the proposed high blocks as disjoint rows. Partition the remaining labels into nearly equal ordinary rows. Use a prime $P\sim\sqrt q$, with $P^2$ available symbols in every ordinary row. A first bank has $P^3$ transversal donors and meets high and ordinary rows. It is an outer affine code over $\mathbb F_P$ followed by inner affine codes, with larger inner alphabets where row sizes allow them. Distinct words agree in at most one row. On the ordinary rows its maps are $X\mapsto aX+B$ on $\mathbb F_{P^2}$ with $a\in\mathbb F_P$. The second bank uses all complementary slopes, only on ordinary rows. It has $(1+o(1))q^2$ donors. The two banks agree at most once and the high rows themselves are disjoint.

Only the largest head ranks need the first bank. Independent geometric multiplicities have expected demand $O(\theta s)$ there, which is $o(P^3)$ under the stated hypothesis. The other ranks fit in the second bank since their total expected length is $O(\theta q^2\log q)=o(q^3)$. Conditioning on the exact remaining energy has polynomial probability cost, using the coprime weights of ranks $3$ and $5$. The conditioned head therefore retains its Euler coefficient up to relative error tending to zero. Repeating the compact-window summation and then exhausting $(0,\infty)$ gives the same integral as the spectral upper bound. [Detailed bounds and finite pair checks](source:energy-layer-counting-proofs).

The weighted version gives concentration and finite-dimensional large deviations for the histogram of normalized ranks $(k-q)/s$ in fixed windows away from zero. The limiting density is $(e^{x^2/2}-1)^{-1}$. A critical-regime lower bound, with $\theta/\sqrt{q\log\theta}\to\lambda>0$, is supplied by the [tilted two-bank proof](source:energy-layer-counting-proofs).

When $E=o(n^2)$ and $E/q^3\to\infty$, a separate all-order construction based on mixtures of Ewens permutations gives

$$
\log B(n,E)=q\log(E/q^3)+(3+\log 2)q+o(q).
$$

This wider range controls the leading $q$-scale correction. The two-bank theorem additionally resolves the smaller spectral term on its stated narrower range. Optimizing the dyadic menu also gives a second coefficient greater than $2.5227769$ on orders $n=2^{2j}$, including saturation. [All-order Ewens construction and dyadic certificate](source:energy-layer-counting-proofs).

## Relative accuracy for restricted ranks

For the rank cutoff at the largest prime $p\le q$, if $\theta\to\infty$ and $\limsup\theta\log q/q<1$, the exact layer restricted to ranks at most $p$ has size $A_{\le p}(E)(1-O(e^{-q^a}))$ for some $a>0$. On $n=q^2$ with $q$ a power of two, the cutoff $q$ has this guarantee even for $E/\binom n2\to\rho\in(0,9/16)$. A fixed narrow interval of ranks $[a_0q,b_0q]$, where $0<a_0<b_0<1$, instead has a relative Euler approximation for each $E/\binom n2\to\rho<a_0/b_0$. These estimates apply to the designated rank restrictions. In particular the full layer can exceed the cutoff count exponentially in $q/\sqrt{\log\theta}$. [Relative Euler estimates](source:energy-layer-counting-proofs).

## Dense-layer method and correctness

Partition middle ranks into short intervals and retain their rounded block counts. A membership query uses the left endpoints and enough triples to reach a slightly reduced target energy. Necessity follows by shortening blocks and fractionally packing triangles in the released pairs, followed by [rounding fractional packings](source:haxell-rodl-packings). Conversely, a successful query realizes the counts in preceding intervals by shortening. Transfer to the target energy costs at most an arbitrarily small multiple of $q$ in the logarithm, including the saturated endpoint. Counting the interval cells by multiset coefficients and screening negligible cells leaves polylogarithmically many representatives. [Full transfer and algorithm](source:energy-layer-counting-proofs).

The oracle can be reduced to high-rank cores and a maximum fractional triangle packing over realizations of the core. The linear program for any given core realization is polynomial. The search for a suitable realization remains a separate cost. The earlier unrestricted estimate brackets $\log b(n)$ within $\varepsilon q$ at fixed accuracy using polylogarithmically many membership calls. The dense-layer estimate extends that query guarantee to prescribed positive-density energies. Exact unrestricted $b(n)$ remains open. [Unrestricted aggregation](source:energy-layer-counting-proofs).
