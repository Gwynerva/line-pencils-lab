---
id: "pure-triple-spectrum"
title: "An asymptotic count of real histograms with only triple rich lines"
description: "A sharp missing upper interval determines the first correction to the number of attainable triple multiplicities."
created: "2026-11-29"
updated: "2026-12-04"
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["pure-triples", "spectrum"]

---

## Statement


Let $T(n)$ be the set of integers $t\ge0$ for which $n$ real points have exactly $t$ three-point lines and no lines containing four or more points. Then

$$
|T(n)|=\frac{n^2}{6}-\left(\frac19+o(1)\right)n^{3/2}.
$$

Every sufficiently low and middle count occurs: for some absolute $C$ and all sufficiently large $n$,

$$
\{0,\ldots,\lfloor n(n-3)/6-Cn^{3/2}\rfloor\}\subseteq T(n).
$$

## Proof

Near the top, put $B_j=(n^2-3n-jn)/6$. A uniform inverse theorem confines attainable values to bands whose ideal endpoints are $B_j$ and $B_j+j^2/6$, up to errors negligible for the final count. A cyclic-subgroup deletion construction fills their interiors with arbitrarily small relative loss. The total gap is therefore

$$
\frac16\sum_{k\ge1}(n-k^2)_+=\left(\frac19+o(1)\right)n^{3/2}.
$$

The inverse step uses local Green–Tao lemmas and a stronger cubic-growth argument valid for every fixed $K=O(\sqrt n)$. The sharp band estimate also uses the uniform external-secant bound. The arithmetic construction finds nested cyclic subgroups through a second-derivative exponential-sum estimate. A fixed-parameter global structural theorem alone would not justify the growing-parameter range.

The upper spectrum has genuine gaps; counting every integer up to its maximum overcounts the profiles. The formula determines the first correction term, not the exact all-n spectrum or a numerical onset. This is a slice of c(n), not a formula for the whole sequence. [Asymptotic real triple-count spectrum and its missing interval](source:pure-triple-spectrum).

## A uniform finer deficit

For every fixed $\epsilon>0$, there are constants $c_\epsilon>0$ and $n_\epsilon$ such that, for every $n\ge n_\epsilon$,

$$
|T(n)|\le\frac{n^2}{6}-\frac{n^{3/2}}9-c_\epsilon n^{5/4-\epsilon}.
$$

This is a one-sided bound, not an exact next-term asymptotic.

### Proof

The uniform cubic inverse and band estimate above give, near $B_j$ with $j\asymp\sqrt n$, a core closed cubic coset with $s$ deletions and $a$ external points, where $j=s+2a$. For $1\le L=o(j)$, a realizable triple count in the window from $B_j+C(j+1)$ to $B_j+Lj$ necessarily satisfies

$$
0\le a\le20(L+1),\qquad |m-j|\le6000(L+1),\qquad m\mid n+j-3a.
$$

Indeed, exact inclusion–exclusion bounds $a$ by $O(L)$ and bounds the ordered closure defect of the deleted set by $10(L+1)j$. The majority-coset inverse then places that set within $O(L)$ points of a closed coset of size $m$. Its intersection with the original core has more than half its points, forcing its subgroup inside the core subgroup; hence $m$ divides the core size $n+j-3a$.

Writing $j=m+b$, the number of resonant $j$ in $[\sqrt n/100,\sqrt n/50]$ is at most

$$
O\!\left((L+1)^2\max_{|d|\le C'(L+1)}\tau(n+d)\right),
$$

where $\tau$ counts positive divisors. Use the elementary bound $\tau(x)\le\exp(3\log x/\log\log x)$ and choose

$$
L=\left\lfloor n^{1/4}\exp\!\left(-\frac{4\log n}{\log\log n}\right)\right\rfloor.
$$

Only $o(\sqrt n)$ indices are resonant. Every other index excludes an interval of length $\Omega(L\sqrt n)$ inside its own broad band. These intervals are disjoint from one another and from the outer-band gaps, which already exclude $n^{3/2}/9-O(n)$ values. Thus the extra deficit is $\Omega(nL)$; this exceeds $n^{5/4-\epsilon}$ eventually for each fixed $\epsilon>0$. The exact identity and majority inverse, including uniform constants and the distinct-band check, are identified in [Asymptotic real triple-count spectrum and its missing interval](source:pure-triple-spectrum).

The fractional-power correction also excludes several finite formula classes and forces both Euler signs for this slice: the [pure-triple formula obstructions](research:pure-triple-formula-obstructions).

The complete pure-triple layer also has a theoretical exact $n^{O(\sqrt n)}$ algorithm; its cubic few-ordinary submodel has an effective parameter algorithm: the [exact pure-triple algorithms](research:pure-triple-exact-algorithms).

The lower interval alone also suffices for an [exact sample-based enumeration](research:mixed-real-column-decoder) of the remaining candidate counts. This algorithm does not use the inverse estimate for the sizes of the gaps.
