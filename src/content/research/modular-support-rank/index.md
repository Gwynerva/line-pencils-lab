---
id: "modular-support-rank"
title: "Counting feasible histograms by modular recurrence rank"
description: "An explicit prime bound prevents cancellation of witness weights and turns a modular rank into an exact distinct-histogram count."
created: "2026-12-02"
updated: "2026-12-03"
type: "algorithm"
level: "ordinary"
sequences: ["b"]
tags: ["moments", "recurrence", "deduplication"]

---

## Statement

Let $M=\binom n2$ and $K=\prod_{k=3}^n(1+\lfloor M/\binom k2\rfloor)$. Encode each abstract rich histogram injectively as $H\in[0,K)$ with those mixed radices, as in the [complete real finite-image formula](research:real-finite-image). Write $H=\sum a_kt_k$ for its mixed-radix rank weights. Choose a prime $p>\max(K,(M+1)^{M+1})$. Sum over all labelled abstract systems $\omega$:

$$
\mu_j=\sum_\omega H(\omega)^j\pmod p,\qquad 0^0=1.
$$

**The minimal recurrence order of $(\mu_j)_{j\ge0}$ is exactly b(n).**

## Correctness

Indeed $\mu_j=\sum_hW_hh^j$. The codes are distinct modulo $p$ and each positive weight $W_h$ is smaller than $p$: a system determines a partition of the $M$ pairs, and there are at most $(M+1)^{M+1}$ such partitions. Vandermonde invertibility gives the claimed order, including the zero code.

## Method

Let $A_n$ be the size of the [smaller candidate domain](research:abstract-pair-deletion#a-smaller-candidate-domain), computed by its integer dynamic program. Since $A_n\ge b(n)$, the first $2A_n$ moments suffice. Berlekamp–Massey uses $O(A_n^2)$ field operations and $O(A_n)$ field elements after preparation. The domain bound reduces this part of the cost to $\exp(O(\sqrt n\log n))$ field operations. The cost of the labelled witness moments and the certified prime requirement still apply. [modular-moment derivation](source:moments).


## Preparing moments by graph orbits

For a used-pair graph G, let $a_G$ be its clique-partition polynomial. Distinguishing one block gives the edge-Euler identity

$$
|E(G)|a_G=\sum_{A\text{ clique in }G,\ |A|\ge3}\binom{|A|}{2}y_{|A|}a_{G-\binom A2}.
$$

A forward transfer stores the **total** mass of each graph-isomorphism orbit, applies the number of permissible insertions from one representative, and divides by the target edge count. Orbit-size factors must not be inserted again. Replacing multiplication by $y_k$ with the binomial shift $\mu'_j=\sum_{i\le j}\binom ji a_k^{j-i}\mu_i$ prepares the moments without histogram dictionaries.

If $p>2A_n$, factorial normalization turns this shift into convolution of $\mu_i/i!$ with $a_k^j/j!$. To compute it with carry-safe integer packing, choose a digit base larger than $2A_np^2$, multiply, extract digits, and reduce modulo $p$. This improves the arithmetic in each state without shrinking the graph catalog. The supplied implementation uses the original pair-budget bound and an explicit finite menu of certified primes. Proof, arithmetic accounting and code: [Exact orbit-moment convolution for clique configurations](source:orbit-moment-transfer).

## Smaller random primes and isolation

One can preserve all positive histogram coefficients with high probability by choosing a uniformly random prime from a suitably large polynomial range in the number of candidate codes and the logarithm of the witness bound. A union bound over prime divisors gives a one-sided Monte Carlo count; taking the maximum over independent repetitions reduces failure exponentially. This preserves the graph-orbit backend and saves field bits, rather than states.

Independent point-triple tags offer another faithful weighting, but a fixed numerical specialization depends on labels and breaks the ordinary orbit merge. Canonical transition-path tags preserve that merge with larger polynomial-bit data. Neither scheme justifies using a label-dependent scalar in an unchanged symmetry quotient.

There is also simultaneous universal isolation with polynomial-bit random vertex tags: assign a clique the **additive cost** equal to the product of its vertex tags. Distinct packings give distinct multilinear cost polynomials, so a polynomial zero bound and a union bound isolate all packings at once. The leading coefficient in every nonempty histogram fibre becomes one, even in small characteristic. Computing the minimum-cost fibre remains unresolved; isolation is not an efficient evaluator. Multiplicative witness weights alone fail, since all Steiner systems have the same point degrees. Exact probabilities and bit ranges: [Counting feasible histograms by modular recurrence rank](source:modular-noncancellation).
