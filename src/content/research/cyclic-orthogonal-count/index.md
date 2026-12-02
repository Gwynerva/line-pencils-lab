---
id: "cyclic-orthogonal-count"
title: "Bell numbers count histograms of cyclic orthogonal constructions"
description: "Character signs reduce the complete specified geometric class to set partitions of its active prime factors."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["cyclic-groups", "bell-numbers", "subclasses"]

---

## Statement

For $n\ge1$, consider all faithful real orthogonal representations of the cyclic group $C_{2n}$ that send its order-two element to $-I$. Their n projective matrix points, followed by an incidence-preserving planar projection, define a class of real histograms. Let $G_{\rm cyc}(n)$ count its distinct rich histograms.

Write $n=2^e m$ with m odd, and let

$$
\prod_{p\mid m}(1+v_p(m)x)=\sum_j a_jx^j.
$$

With $\operatorname{Bell}_j$ denoting the number of set partitions of j elements,

$$
G_{\rm cyc}(m)=\sum_j a_j\operatorname{Bell}_j,\qquad G_{\rm cyc}(2^e m)=e\sum_j a_j\operatorname{Bell}_{j+1}\quad(e\ge1).
$$

## Proof

For odd n, choose active primes, one positive exponent level at each active prime, and a partition of the active primes. A block C gives rank $k_C=\prod_{p\in C}p^{u_p}$ and multiplicity $t_{k_C}=n/k_C$. The factorization of the ranks recovers the choices, so no profile is counted twice.

Indeed, on a rich matrix line all characters have the same cosine phase. At each prime power their phase signs agree up to a common signature. Composite ranks are permitted exactly when their prime signatures match, giving the partition. Conversely the Chinese remainder theorem realizes every signature partition and truncates its prime-power levels. Faithfulness can be supplied by one faithful character without changing the attainable profile set.

For even n the 2-primary component has e possible non-scalar levels and contributes one distinguished partition object. Its singleton lowest-level block has ordinary rank two and contributes no rich entry; all other choices are recovered from the unique even rich rank. This gives the second formula. [The cyclic mixed-prime partition law](source:cyclic-compiler).

## Computation and scope

After factorization, a Bell triangle and the short product compute the count in polynomial time in $\log n$. Trial division includes factorization in an unconditional polynomial-in-n bound. This is the entire stated cyclic class, not all c(n).

The sharp density bound for arbitrary finite orthogonal groups at ranks at least six is proved in the [orthogonal phase bound](research:orthogonal-phase-bound); it does not replace the exact cyclic count above.

The complete primary abelian orthogonal class has the quasipolynomial algorithm in the [primary abelian orthogonal compiler](research:primary-abelian-orthogonal-compiler). The Bell formula here is faster and covers cyclic groups of mixed-prime order.
