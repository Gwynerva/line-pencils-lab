---
id: canonical-peeling-compiler
title: "Exact counting after eliminating low-rank incidence demands"
description: "A deletion procedure counts complete terminal histogram classes while retaining the geometric constraints imposed by auxiliary lines."
type: algorithm
level: ordinary
sequences: [b, c]
tags: ["subclasses", "geometric-kernels", "dynamic-programming"]
created: "2026-12-01"
updated: "2026-12-04"
credits:
  - {id: gpt, role: author, scope: work}
---

## Statement

On a multiset of $r$ positive carrier demands, remove all $L$ entries at least $r-1$, subtract $L$ from the others, and discard nonpositive entries. Repeat deterministically. Each step pays the sum of removed demands minus $\binom L2$. Let $C$ be the accumulated cost.

Suppose the terminal has at most $G$ demands at least $3$, with arbitrarily many demands $1$ and $2$. The complete class has an exact aggregate counter for both models, including all geometric preparation, with bit costs

$$
\begin{aligned}
c:&\quad 2^{O(G^2)}
 +2^{O(G\log(G+2))}\operatorname{poly}(n+G),\\
b:&\quad 2^{O(G^2\log(G+2))}
 +2^{O(G\log(G+2))}\operatorname{poly}(n+G).
\end{aligned}
$$

The polynomial exponent is absolute. Thus $G=O(\sqrt{\log n})$ for $c$, or $G=O(\sqrt{\log n/\log\log n})$ for $b$, gives whole classes counted in polynomial time. Intermediate terminal candidates and original carrier counts are unrestricted.

## Method

Peeling carries upper capacities and zero-demand helper slots. These record any rich side lines forced by the surviving geometry; the [line-deletion obstruction](research:clean-skeleton-deletion) explains why they cannot be forgotten.

For $a\le G$ high demands $D_i\ge3$, retain only points shared by at least two high carriers. There are at most $\binom a2$ such points. Enumerate their real incidence and side-collinearity types using a sign-condition atlas on $2a$ line parameters, and then their selected physical-node subsets. Match side-rich lines injectively to eligible helper or demand-$2$ slots. Capped capacities and saturated helper counts give finitely many states.

Let $p$ count demands $2$, $S_D=\sum_iD_i$, and $E_D=\sum_i\binom{D_i}2$. For the prepared finite front of pairs $(g,\kappa)$, the exact real terminal minimum is

$$
\min_{(g,\kappa)}
\max\left(S_D-g,\rho(E_D+p+\kappa)\right),
\qquad
\rho(u)=\min\{q:\tbinom q2\ge u\}.
$$

Demand-$1$ slots become helpers, retaining the nonempty-point condition. A coin dynamic program aggregates large high demands by their count, $S_D$ and $E_D$. Interval transfer uses Gaussian binomials for sorted long demands and ordinary multiset coefficients for dying demands. Each numerical profile has one decomposition and one birth cost $C+N_{\mathrm{terminal}}$; padding is counted once.

## Correctness

In any witness retain all shared high points, move private high points generically on their unique carrier, and move unnecessary points to generic off-carrier positions. No new rich line appears, and every surviving side-line rank decreases or stays fixed. Every lost rich side line releases at least three ordinary-pair units, enough to reassign its former demand-$2$ label to an ordinary line. Hence the finite-front construction is necessary as well as sufficient. It preserves actual geometry rather than deleting individual real incidences.

The shared-node atlas prepares the real fronts in $2^{O(a^2)}$ bit operations. Abstract skeleton enumeration gives the stated abstract bound. Capping the accumulated offset and helper types preserves every future terminal constraint. Nonnegative birth costs justify degree truncation; coin and interval histories count multisets rather than witnesses. The detailed recurrence, proof, and independent kernel checks are in [Deleting low incidence demands while preserving geometric constraints](source:canonical-peeling).

## A parameter-free certificate class

For an arbitrary terminal define

$$
Q=\max\left(S_D,\rho(E_D+p),
\mathbf1_{\text{nonempty terminal}}\right).
$$

Generic private high points, ordinary lines and fresh one-point carriers give a clean real certificate on $Q$ points. All profiles with $C+Q\le n$ can be counted in polynomial time without bounding $a$: their terminal coin aggregate is polynomial in $n$. This certificate may exceed the true minimum. When $\rho(E_D+p)\ge S_D$, it is exact, as proved in the [pair-budget attainment criterion](research:pair-dominated-residual).

Even the parameter-free certificate class has original mass at most $4n$, and therefore misses exponentially many real profiles. Arbitrarily large high-active terminals remain outside the exact bounded-$G$ class. No full polynomial counter for either sequence follows.

## A reservoir of helper carriers

Let $R_X(q)$ be the maximum number of rich lines on $q$ points in model $X$, and put $q_X(m)=\min\{q:R_X(q)\ge m\}$. A terminal with $m$ demands equal to $3$, any number of demands equal to $1$, and at least $q_c(m)$ helper slots of capacity at least $3$ has exact minimum $q_X(m)$ in either model, in the eventual range where the real maximum formula applies.

Necessity follows because the $m$ designated rich lines require $R_X(q)\ge m$. For sufficiency, take a pure-triple maximizing witness, label $m$ of its rich lines as active and every remaining rich line as a helper. The overshoot in the maximum is less than $q_X(m)$, so the helper reservoir suffices. Extra demand-$1$ lines are generic. Labeling side lines is essential: deleting their incidences would be invalid over the reals.

The real maximum and its eventual qualification are in the [Bessel activity limit](research:support-activity-limit). The abstract maximum is the ordinary maximum triangle-packing number, even when larger blocks are allowed. Its weighted parity proof, the polynomial aggregate sum after long readdition, and the general equivalence between helper kernels and higher-rich-line extrema are in [Exact counting after eliminating low-rank incidence demands](source:rich-count-extrema). No exact higher-rank extremal oracle or complete unrestricted terminal compiler is inferred.

## How often the first deletion applies

Let $P(n)$ count the nonempty abstract histograms with a rich carrier of size at least $r-1$. Put $q=\sqrt n$. Then
$$
\log P(n)=q\log q-q\log\log q+O(q).
$$
Thus the fraction of the full catalog admitting even the first such deletion is $\exp(-q\log\log q+O(q))$. This measures coverage of the deletion rule independently of how expensive its terminal subproblem is.

### Proof

Delete a largest block of size $k$ and put $m=n-k$, $z=\sqrt m$. From every other block of size $j\ge4$ retain $j-1$ points outside the deleted block; there are enough because two blocks meet in at most one point. Discard triples. The resulting abstract histogram has at most $r-1\le k$ blocks. Its ranks, together with $k$ and the number of discarded triples, recover the original histogram by increasing every retained rank by one. The latter two integers cost only a polynomial number of choices. The ranks at most $z$ admit at most $\binom{k+\lfloor z\rfloor}{\lfloor z\rfloor}$ multiplicity vectors. The [tail count in the growth proof](source:b-growth) gives $\exp(O(z))$ feasible vectors on ranks above $z$. The empty residual contributes one choice.

For fixed $k$ the logarithm is consequently at most $z\log(1+k/z)+O(q)$. Write $t=k/n$. Since $z\log(q/z)\le q/e$, it suffices to bound $q\sqrt{1-t}\log(1+tq)$. When $t\le1/\log q$ the claimed bound follows directly. Otherwise let $y=t\log q$. Use $\sqrt{1-t}\le1-t/2$, $\log(1+tq)\ge(\log q)/2$ and $1+tq\le2tq$. The remaining error divided by $q$ is at most $\log(2y)-y/4+O(1)$, which is bounded above.

Conversely take $k=\lfloor n/\log q\rfloor$ and a prime $p\le\sqrt{n-k}$ with $p=q-O(q/\log q)$, available from the [short prime interval theorem](source:bhp-prime-gap). In the affine plane of order $p$ reserve $D=\lfloor k/(2p)\rfloor$ distinct lines for each size $j=3,\ldots,p$, disjoint as lists of lines. For each $j$, use any number from zero to $D$ of its lines, shortening each to $j$ points. Add the separate $k$-block and pad with unused points. Distinct choices of multiplicities give distinct profiles, all with $r-1\le pD\le k$. Their number is $(D+1)^{p-2}$ and has the stated logarithm. Dividing by the [full abstract count](sequence:b) gives the fraction above.
