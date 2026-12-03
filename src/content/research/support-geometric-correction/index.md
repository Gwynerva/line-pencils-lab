---
id: "support-geometric-correction"
title: "The first geometric correction to the histogram activity limit"
description: "Seven-line incidence patterns determine the leading difference between abstract and real dilute activity polynomials."
created: "2026-12-01"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["b", "c"]
tags: ["asymptotics", "geometry", "generating-functions"]

---

## Statement

With $Z_{X,n}$ as in the [Bessel activity limit](research:support-activity-limit), locally uniformly for complex $z$,

$$
n^8\bigl(Z_{b,n}(z/n)-Z_{c,n}(z/n)\bigr)\longrightarrow\Psi(z).
$$

The entire function $\Psi$ is explicitly determined by finitely many seven-carrier interval kernels. It is positive for real $z>0$. This is a fixed-activity scaling theorem, not an asymptotic for $b(n)-c(n)$. [The first geometric correction to histogram activity](source:support-bessel-correction).

## Finite kernel formula

For $L\ge1$, let $D=(D_1,\ldots,D_7)$ run over sorted integer multisets satisfying $\max(1,3-L)\le D_i\le5$. Let $N_b(D)$ be the minimum point count of the corresponding abstract partial-carrier kernel. Let $N_c(D;L+D)$ be its clean real minimum with upper lengths $L+D_i$; no unlisted rich line is permitted. Put

$$
A_L=\sum_D\bigl(N_c(D;L+D)-N_b(D)\bigr).
$$

There are at most $330$ demand multisets. A private-point witness has at most $35$ points. Hence $0\le A_L\le11550$, and for $L\ge35$ the upper bounds are irrelevant: $A_L=A_\infty$. Then

$$
\Psi(z)=\sum_{L\ge1}\frac{A_Lz^{L+7}}{L!(L-1)!}.
$$

Equivalently it is $A_\infty z^{15/2}I_1(2\sqrt z)$ plus a polynomial of degree at most $41$, where the Bessel expression denotes its entire power series. These constants are finite, effectively computable kernels; their numerical values are not asserted here.

## Proof

Exact long removal reduces a profile with $L$ long and seven short carriers to demands $D$ above. At most six active residual carriers cannot distinguish abstract and clean real minima, by the [six-carrier realization theorem](research:six-carrier-clean-realization). The Fano demand $3^7$ has minima $7$ and $8$, proving positivity.

For each kernel the difference of the two minimum-point shifts cancels the padding pole. Its fixed-$r$ contribution is therefore

$$
\frac{(N_c-N_b)n^{L-1}}{L!(L-1)!},\qquad r=L+7.
$$

Profiles with eight or more short carriers contribute lower powers. To sum uniformly, discard $r>C\log n$ using the negative-binomial tail bound of the [Bessel activity limit](research:support-activity-limit). For the remaining profiles with $s\ge7$ short and $q=r-s\ge1$ long carriers, count short multisets and bound exact-sum long partitions by

$$
p_q(T)\le\frac{(T+q^2)^{q-1}}{q!(q-1)!}.
$$

The possible long sums lie in an interval of $O(r^2)$ integers. After multiplication by $n^8(R/n)^r$, the resulting double series is bounded by a constant times

$$
\sum_{q\ge1,\ s\ge7}\frac{(q+s)^2(eR)^q(2eR)^s n^{7-s}}{q!(q-1)!}.
$$

This is uniformly summable for $n>4eR$; terms with $s\ge8$ vanish, and $s=7$ gives the displayed kernel series by dominated convergence. The detailed interval-kernel proof and conventions are in [The first geometric correction to histogram activity](source:support-bessel-correction).

## Scope

The preparation uses only fixed-size kernels, but the limit holds on fixed compact sets of $z$. Total counts require $z=n$; substituting this growing value into the limit is unjustified. Higher geometric corrections need additional short-core orders.
