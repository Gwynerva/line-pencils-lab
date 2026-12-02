---
id: adjacent-rank-plane-boundary
title: "A sharp ordinary-pair threshold reconstructs an affine plane"
description: "Near a square order, abstract histograms with two neighboring rich ranks have exactly one possible low-ordinary profile, and it exists precisely when an affine plane exists."
created: "2026-12-02"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [b]
tags: [exact-counting, designs, subclasses, realizability]

---

## Statement

Let $q\ge5$ and $2\le a<(q+1)/2$ be integers, and put $n=q^2+a$. Allow only rich ranks $q,q+1$, and suppose the ordinary-pair count satisfies $h\le\binom a2$.

There is exactly one possible numerical profile:

$$
h=\binom a2,\qquad
 t_{q+1}=aq,\qquad t_q=q(q+1-a).
$$

It is abstractly realizable if and only if an affine plane of order $q$ exists. Thus the exact count in this entire low-ordinary region is one or zero, according to that existence condition. At every smaller value of $h$ it is zero.

## Why this matters

The result classifies every histogram in the stated region, rather than merely constructing one affine family. It replaces a large incidence search by a precise finite-plane existence question, while keeping that unresolved question explicit for general orders.

## Proof

Write $r_x$ for the number of rich blocks through point $x$, and $\delta_x$ for its ordinary-pair degree. Let $c_x,b_x$ count the rank-$q$ and rank-$(q+1)$ blocks through it. With $f_x=q+1-r_x$, local pair counting gives

$$
\begin{aligned}
c_x&=q+1-a+\delta_x-qf_x,\\
b_x&=a-\delta_x+(q-1)f_x.
\end{aligned}
$$

The second equality excludes $f_x<0$, because $a<q-1$. If $f_x\ge1$, the first gives

$$
\delta_x\ge q(f_x-1)+a-1\ge f_x(a-1).
$$

Put $F=\sum_x f_x$, and let $T=t_q+t_{q+1}$. Since $\sum_x\delta_x=2h$, one has $F\le a$. Pair and incidence counting give

$$
T=q(q+1)+
\frac{2(h-\binom a2)+2q(a-F)}{q(q+1)}.
$$

The fraction lies strictly between minus one and one under the hypotheses. It is an integer, so it vanishes. Hence

$$
h=\binom a2-q(a-F).
$$

Combining this with $(a-1)F\le2h$ gives $(2q-a+1)(a-F)\le0$. Therefore $F=a$ and $h=\binom a2$.

All local lower bounds are now equalities. Substitution in $c_x$ shows $f_x$ is zero or one. There are exactly $a$ special points with $f_x=1$, and they have $c_x=0$, $b_x=q$, $\delta_x=a-1$. Every other point has ordinary degree zero. Thus ordinary pairs form the complete graph on the special points, and no rich block contains two of them.

Every long block contains a special point. Otherwise its $q+1$ ordinary points, each on $q+1$ rich blocks, would meet $q(q+1)=T$ other blocks, although only $T-1$ exist. It contains exactly one, so deleting the special points turns every rich block into a $q$-point block on the remaining $q^2$ points. Every pair of remaining points is covered exactly once, and every point has degree $q+1$. For a point outside a block, exactly $q$ incident blocks meet it, leaving one parallel block. This is an affine plane of order $q$.

Conversely, take an affine plane of order $q$, choose $a$ parallel classes and add one new point to every line of each chosen class. Use a different new point for each class. Rich pairs never repeat; only the pairs of new points remain ordinary. This realizes exactly the displayed profile.

## Scope and references

An affine plane exists at every prime-power order. The theorem does not assume that all affine planes are Desarguesian, nor that planes exist at every order. It concerns abstract histograms; a finite affine plane does not provide a real straight-line realization.

The rank restriction, point range and ordinary-pair cutoff are essential hypotheses. More general nearby finite-plane and antipodal-plane windows require additional completion arguments and are not inferred by extrapolation. Source: [Affine-plane reconstruction at the adjacent-rank ordinary-pair threshold](source:adjacent-rank-plane). The independent affine donor-count class in the [affine shortening determinant](research:affine-shortening-count) does not classify this region.
