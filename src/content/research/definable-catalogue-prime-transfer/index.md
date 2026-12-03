---
id: definable-catalogue-prime-transfer
title: "Definable donor catalogues transfer to a dense set of prime orders"
description: "A fixed first-order construction occurring in unbounded characteristic recurs on one Frobenius class of primes, preserving donor quotas and all-order histogram lower bounds."
created: "2026-12-02"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [b]
tags: [donors, finite-fields, entropy, transfer]

---

## Statement

Fix a first-order description in the language of rings of a point set $V_a$, finitely many donor identifier sets $D_{i,a}$ and their incidence relations. Tuple lengths and formula complexity are fixed; the parameter $a$ may be chosen anew in each field. Masks are allowed only as part of this fixed description.

Suppose that along infinitely many finite fields of orders $Q$ and unbounded characteristics it defines pair-linear physical donor catalogues with

$$
|V_a|\sim vQ^{2h},\qquad
|D_{i,a}|\sim d_iQ^{2h},\qquad
|B|\sim s_iQ^h
$$

uniformly over each donor type. Here $h$ is a fixed positive integer and the constants are positive, with $s_i\le\sqrt v$ and at least one $s_i=\sqrt v$.

Then the same leading parameters and pair-linearity occur over every sufficiently large prime in some fixed Frobenius conjugacy class of a finite normal extension of $\mathbb Q$. Relative counting errors are $O(p^{-1/2})$. In particular, put

$$
x_i=s_i/\sqrt v,\qquad \lambda_i=d_i/v.
$$

Cyclic partitioning and shortening give the universal lower bound

$$
\liminf_{n\to\infty}
\frac{\log b(n)-\sqrt n\log\sqrt n}{\sqrt n}
\ge2+\int_0^1
\log\!\left(\sum_{i:x_i\ge u}\lambda_i\right)\,du.
$$

The theorem preserves an existing compatible catalogue. It neither constructs one from a fractional relaxation nor applies to arbitrary masks of growing description complexity or to constructions confined to one fixed characteristic. [A first-order transfer theorem for finite-field donor catalogues](source:definable-donor-transfer)

## Proof

### A single sentence expresses the required catalogue

The uniform finite-field counting theorem [Definable sets over finite fields](source:definable-finite-fields) gives finitely many possible leading pairs $(d,\mu)$ for each fixed formula and definable parameter strata recognizing those pairs. The assumed uniform asymptotics select particular strata for $V$, every identifier set and every donor fiber. Thus the leading constants are rational; in particular the endpoint equality uses rational numbers with $s_i^2=v$.

Write one sentence $\exists a\,\Theta(a)$ requiring those strata and requiring that distinct donor identifiers share at most one physical point. Fixed type tags distinguish identifier families. A fixed extension degree may be interpreted by coordinate tuples and a multiplication table. No variable-length extension or comparison with an approximate cardinality is needed inside the sentence.

### From extension fields to prime fields

By [The elementary theory of finite fields](source:ax-finite-fields), Theorems 11–12, the spectrum of this sentence differs by only finitely many field orders from a Boolean combination of root-existence conditions for fixed integer polynomials. Let $L$ be the normal splitting field of their squarefree parts. Exclude its finitely many bad primes.

Over $\mathbb F_{\ell^m}$, a root condition is true exactly when the $m$-th power of a Frobenius element fixes an appropriate root. Choose one sufficiently large characteristic from the original sequence and let $g$ be that Frobenius power. Every sufficiently large prime whose Frobenius conjugacy class is the class of $g$ realizes the same finite Boolean root pattern, hence the catalogue sentence. This step allows the original extension degrees $m$ to vary.

### Short intervals and the histogram endpoint

For this fixed $L$, the unconditional effective Chebotarev theorem gives every required class a prime in

$$
[X-2X/\log^2X,\ X-X/\log^2X]
$$

for every sufficiently large $X$. Its possible exceptional-zero contribution is negligible here because $L$ is fixed. [Effective versions of the Chebotarev density theorem](source:lagarias-odlyzko-chebotarev)

Take $X=(n/v)^{1/(2h)}$. The deliberate lower offset dominates the relative $O(p^{-1/2})$ error in the point count, so $N=|V_a|\le n$ and $n-N=O(n/\log^2n)$. Add the extra labels without rich blocks and fill unused pairs ordinarily.

Each donor type supplies cyclic piece intensity $\lambda_i/u$ up to normalized rank $x_i$. The type reaching one preserves a positive right-edge quota. The cyclic neighboring-window argument in the [affine shortening determinant](research:affine-shortening-count), applied to these finite type intensities, yields the displayed integral. The related finite local partition laws are treated in the [finite donor-menu entropy formula](research:finite-donor-menu-entropy). Finite type boundaries, relative $O(p^{-1/2})$ errors and padding change the logarithmic count by only $o(\sqrt n)$. The same transfer applies to any fixed finite local partition law with an established window estimate.

## Current use and limits

This gives a sufficient route from one definable mixed-donor construction on any unbounded-characteristic subsequence to an all-order lower bound. It does not improve the present universal coefficient without such a construction. Strong binary examples in characteristic two supply a subsequential gain and remain outside its hypothesis.

The [tangent-register resource bound](research:algebraic-donor-resource) has a different purpose: it bounds a geometric catalogue under smoothness and flag conditions, while the present theorem transfers existence and quotas without those geometric assumptions.
