---
id: balanced-core-completion
title: "Balanced cores obstruct real triangle completion"
description: "For every fixed rich rank, balanced cores admit complete abstract triangle spectra but exclude an asymptotically large upper interval over the reals."
created: "2026-12-02"
updated: "2026-12-02"
type: obstruction
level: ordinary
sequences: [b, c]
tags: [triangle-completion, geometric-obstruction, cubic-curves]

---

## Statement

For each fixed integer $h\ge4$, let $n=h(2^d-1)$ and consider the non-triple core $t_h=n/h$. This core has a real representative in which every point has used-pair degree $h-1$. Abstractly, every integer

$$
0\le T\le T_{\mathrm{abs}}=\frac{n(n-h)}6
$$

occurs as its triple count. There is nevertheless a constant $c_h>0$ such that every real representative with complete rich histogram $h^{n/h}3^T$ satisfies

$$
T\le T_{\mathrm{abs}}-c_hn^{3/2}
$$

for all sufficiently large $n$ in this sequence. The conclusion concerns every representative of the histogram, rather than a particular placement of its core.

## Proof

Write $Q=\mathbb F_2^d\setminus\{0\}$ and use the point set $Q\times\mathbb Z/h\mathbb Z$. Each fiber $\{a\}\times\mathbb Z/h\mathbb Z$, for $a\in Q$, is a core block. For every unordered binary triple $\{a,b,a+b\}$, include the triples with layer labels $x+y+z=0$. Every cross-layer pair belongs to exactly one triple, while each within-layer pair belongs to its core block. The number of triples is $n(n-h)/6$. Deleting arbitrary triples proves the entire abstract interval. Generic private points on $n/h$ real lines realize the core alone.

Use the bounded-rank inverse estimate: for fixed $R$, a real configuration with maximum rich rank at most $R$ and $t_2\le\kappa n$, in the range $2\le\kappa\le\varepsilon_R\sqrt n$, has

$$
\sum_{j=4}^R t_j\le A_R\kappa^2.
$$

The inverse theorem places all but $O_R(\kappa)$ points on a closed cubic coset. A line of rank at least four contains an exceptional point. Lines containing two such points number $O_R(\kappa^2)$; the uniform external-secant bound gives $O_R(\kappa)$ remaining lines.

If $t_2$ already exceeds a fixed positive multiple of $n^{3/2}$, the desired bound follows. Otherwise set $\kappa=\max(2,t_2/n)$ and apply the estimate with $R=h$. Since $t_h=n/h$, it forces $\kappa\ge\sqrt{n/(hA_h)}$. Thus $t_2\ge c'_hn^{3/2}$. The exact pair budget

$$
t_2=3(T_{\mathrm{abs}}-T)
$$

finishes the proof.

## Significance and limits

Balancing the pairs already used by a core does not establish real triangle completion. This obstruction excludes an entire upper interval of abstractly feasible histograms. It neither determines the complete real spectrum nor proves that its upper bound is attained.

The bounded-rank inverse uses the local Green–Tao lemmas and the uniform real external-secant bound, with their ranges specified in [Balanced cores and the gap between abstract and real triangle completion](source:balanced-core-completion). The same inverse mechanism appears in the [complete pure-triple spectrum](research:pure-triple-spectrum). The [real incidence-balancing theorem](research:real-incidence-balancing) preserves the core, rather than its possible geometric completions.
