---
id: "intersection-count-formula"
title: "The closed formula for d(n) above an explicit threshold"
description: "For n at least 39, square-root cutoffs count the gaps in the intersection spectrum."
created: "2026-12-02"
updated: "2026-12-03"
type: "theorem"
level: "fundamental"
sequences: ["d"]
tags: ["closed-form", "spectrum", "limits"]

---

## Statement

For $n\ge39$, put $r=\lfloor\sqrt{n-1}\rfloor$ and $s=\lfloor\sqrt{n+2}\rfloor$. Then

$$
d(n)=\binom n2-r(n-1)+\frac{r(r+1)(2r+1)}6-2s+3+\mathbf1_{s^2>n}.
$$

## Proof

The dual construction with $k$ points outside a richest line produces bands with endpoints $L_k=k(n-k)-\binom k2+1$ and $U_k=k(n-k)+\binom k2+1$. The sum of inter-band gaps is $\sum_{k\ge1}(n-1-k^2)_+$; the remaining internal gaps contribute $2s-3-\mathbf1_{s^2>n}$. The Salamon–Erdős spectral theorem and an incidence/Melchior argument ensure other configurations cannot fill these gaps once $n\ge39$. The cutoff 39 is sufficient; it is not asserted to be minimal. See [finite intersection spectra](source:d-spectrum).

For every $n\ge3$, including smaller orders, an independent complete identity is

$$
d(n)=\left|\left\{\binom n2-\sum_{k=3}^n\left(\binom k2-1\right)t_k:\ (t_3,\ldots,t_n)\text{ is real-realizable}\right\}\right|.
$$

Use the real image in the [complete real finite-image formula](research:real-finite-image) and deduplicate totals. At order 38 the short formula gives $563$, equal to the certified count. At order 27 it gives $269$, below the certified lower bound of $270$. Thus the least eventual threshold for the count belongs to $[28,38]$. The band proof for membership applies from order 39. [Finite spectrum table](source:d-spectrum#finite-spectrum-refinements). In particular $d(n)/\binom n2\to1$. The algebraic gap sum and square-cutoff first differences have a reproducible finite check in [the downloadable exact checks](source:core-check).


The same threshold gives the exact first difference

$$
d(n+1)-d(n)=n-\lfloor\sqrt{n-1}\rfloor-\mathbf1_{n+1\text{ is a square}}-\mathbf1_{n+3\text{ is a square}},\qquad n\ge39.
$$

For $\theta_n=\{\sqrt{n-1}\}$, expansion of the closed formula yields

$$
d(n)=\frac{n^2}{2}-\frac23 n^{3/2}+\left(\theta_n^2-\theta_n-\frac56\right)\sqrt n+O(1).
$$

Thus the set of subsequential limits of $[d(n)-n^2/2+(2/3)n^{3/2}]/\sqrt n$ is exactly $[-13/12,-5/6]$: between consecutive squares, the fractional square roots have vanishing mesh and approach every value in [0,1]. This is a bounded square-root-scale oscillation, not a single constant third-order term.

## Fast membership in the spectrum

[GPT](contributor:gpt) derived the membership test below.

Let $V(n)$ be the set of attainable intersection totals. For $n\ge39$, put $M=\binom n2$, $s=\lfloor\sqrt{n+2}\rfloor$ and $H=\max(U_{s-1},L_s-1)$, with the band endpoints defined above. The exact spectrum consists of the low bands $[L_k,U_k]\setminus\{U_k-1,U_k-3\}$ for $0\le k\le s$, together with the integers above $H$ up to $M$, omitting $M-1$ and $M-3$. Intervals here are integer intervals.

To test $v$, reject it if $v\notin[1,M]$ or $M-v\in\{1,3\}$. Accept any other $v>H$. For $v\le H$ the first band whose upper endpoint reaches $v$ has index

$$
j=\left\lceil\frac{2n-1-\sqrt{(2n-1)^2-8(v-1)}}2\right\rceil.
$$

Test only bands $j$ and $j+1$, omitting an index greater than $s$. Indeed $U_k$ is increasing in this range and $L_k-U_{k-1}=n-k^2$ for $k\ge1$. Thus only the last low band can overlap an earlier band. For exact arithmetic, replace the square root in the numerator by its integer floor before taking the outer ceiling. To prove this replacement, write the integer numerator as either $2q$ or $2q+1$ after flooring the square root. Subtracting the remaining fractional part in $[0,1)$ preserves the ceiling after division by two in both cases.

This uses a constant number of operations on integers of $O(\log n)$ bits, with integer square root counted as an operation. To output intervals, list the low bands with their omissions and the three pieces $[H+1,M-4]$, $\{M-2\}$ and $\{M\}$, then merge adjacent or overlapping pieces. The low bands are ordered up to the final overlap, so the interval construction uses $O(\sqrt n)$ arithmetic operations. Enumerating all members individually requires $\Theta(n^2)$ output entries. The [spectrum source](source:d-spectrum) gives the threshold proof and the finite status below 39.


## An independent equivalent formula

Mark Kim’s preprint derives an equivalent expression for every $n\ge40$, using Langer’s and Melchior’s inequalities and an explicit band construction. Corollary 5.1 writes it using $K=\lfloor\sqrt n\rfloor$. Substituting $r=K-1$ at squares and $r=K$ otherwise, and $s\in\{K,K+1\}$, gives the formula above. The manuscript’s theorem has threshold forty; it supplies an independent proof on the common range and does not change the Lab’s established threshold thirty-nine. The published preprint and an exact comparison script are linked in [Kim’s intersection-count preprint](source:kim-intersection-values).
