---
id: "modular-support-rank"
title: "Count profiles by a certified modular recurrence rank"
description: "A large enough prime prevents witness multiplicities from cancelling."
created: "2026-12-02"
updated: "2026-12-02"
type: "algorithm"
level: "ordinary"
sequences: ["b"]
tags: ["moments", "recurrence", "deduplication"]
---

Encode each abstract rich histogram injectively as $H\in[0,K)$ with the mixed radices of [[research:real-finite-image]]. Let $M=\binom n2$, and choose a prime $p>\max(K,(M+1)^{M+1})$. Sum over all labelled abstract systems $\omega$:

$$\mu_j=\sum_\omega H(\omega)^j\pmod p,\qquad 0^0=1.$$

**The minimal recurrence order of $(\mu_j)_{j\ge0}$ is exactly b(n).** Indeed $\mu_j=\sum_hW_hh^j$. The codes are distinct modulo $p$ and each positive weight $W_h$ is smaller than $p$: a system determines a partition of the $M$ pairs, and there are at most $(M+1)^{M+1}$ such partitions. Vandermonde invertibility gives the claimed order, including the zero code.

If $A=[z^M](1-z)^{-1}\prod_{k=3}^n(1-z^{\binom k2})^{-1}$, the first $2A$ moments suffice. Berlekamp–Massey uses $O(A^2)$ field operations and $O(A)$ field elements after those moments are prepared. Preparing them remains expensive; an arbitrary small random prime is not a certified substitute. [[source:moments]].
