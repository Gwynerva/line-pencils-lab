---
id: norm-grid-donor-barrier
title: "A sparse set of norm values limits grid-based donors"
description: "Arbitrary masks in short integer boxes cannot supply a dense macroscopic donor layer after similarities from a slowly growing scale palette."
type: obstruction
level: ordinary
sequences: [b]
tags: [donors, finite-fields, pair-energy, subclasses]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

Fix a positive definite integral binary quadratic form $Q$. For primes $p\to\infty$, allow arbitrary subsets of carriers

$$
u+g([-L,L]^2\bmod p),
\qquad u\in\mathbb F_p^2,
\quad g\in\operatorname{GL}_2(\mathbb F_p),
$$

where $Q(gv)=\mu_gQ(v)$ and the multipliers $\mu_g$ range over at most $s_p$ values. If

$$
s_p\left(1+\frac{L^2}{\sqrt{\log(2+L)}}\right)=o(p),
$$

every pair-linear family of such blocks contains $o(p^2)$ blocks of size at least $\varepsilon p$, for every fixed $\varepsilon>0$. In particular this holds when $L=O(\sqrt p)$ and $s_p=o(\sqrt{\log p})$.

The masks, centres and similarities may vary arbitrarily. The result holds whether or not the reduction of $Q$ is isotropic. It does not cover arbitrary projective changes of coordinates or a larger scale palette.

## Proof

Every within-carrier difference has the form $g(v)$, where $v$ is the reduction of an integer vector in $[-2L,2L]^2$. Its norm therefore lies in the union of $s_p$ dilates of the integer values of $Q$ up to $O_Q(L^2)$.

For a fixed positive definite integral binary form, the number of positive represented integers up to $X$ is $O_Q(X/\sqrt{\log(2+X)})$. A primary sufficient input is [Estimates for representation numbers of quadratic forms](source:blomer-granville-quadratic-forms), Theorem 3 with $\beta=0$, for a fixed fundamental discriminant. To reduce a general form $Q=ax^2+bxy+cy^2$ to this case, write $4ac-b^2=df^2$ with $d$ squarefree. Then

$$
4aQ(x,y)=(2ax+by)^2+df^2y^2
$$

is the norm of an algebraic integer in the maximal order of $\mathbb Q(\sqrt{-d})$. Its principal norm form has fundamental discriminant. Multiplication by the fixed integer $4a$ is injective on the set of values, giving the required upper bound. Nonprimitive forms cause no further difficulty.

Thus only

$$
O_Q\!\left(s_p\left(1+
\frac{L^2}{\sqrt{\log(2+L)}}\right)\right)=o(p)
$$

norm labels occur. For all sufficiently large $p$, each level $Q(w)=c$ contains at most $2p$ vectors: fix one coordinate and solve the nondegenerate quadratic in the other. This includes the zero level in the split case. Each difference vector gives $p^2$ ordered pairs of physical points. Hence the union of all permitted carriers uses only $o(p^4)$ possible pairs.

Distinct blocks in a pair-linear family use disjoint unordered pairs. Each block of size at least $\varepsilon p$ consumes $\Omega_\varepsilon(p^2)$ of them, proving the claimed $o(p^2)$ count.

## Remaining value and limitations

This is a pair-label obstruction for arbitrary masks in an integer-box model. The number of available finite-field directions alone need not detect it. The bounded-complexity mask assumptions of the [tangent-register resource bound](research:algebraic-donor-resource) are not imposed here. The proof does not supply an upper bound for unrestricted $b(n)$, nor does it exclude carriers with unrestricted scale multipliers.

The original model statement and pair-label argument are in [Norm labels obstruct similarity images of integer grids](source:norm-grid-donor-barrier). The general-form norm-scaling reduction above makes the precise scope of the primary representation-count input explicit.
