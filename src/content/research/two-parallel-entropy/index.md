---
id: two-parallel-entropy
title: "Entropy of histograms supported by two parallel line families"
description: "The complete class of real histograms whose rich lines use only two directions has an explicit exponential growth constant."
type: theorem
level: ordinary
sequences: [c]
tags: [entropy, subclasses, graph-capacity]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

Let $C_{\parallel,2}(n)$ count full histograms admitting a real realization on $n$ points in which every line containing at least three points belongs to one of two parallel families. Either family may be empty; ordinary lines have no direction restriction. Then

$$
\lim_{n\to\infty}\frac{\log C_{\parallel,2}(n)}{\sqrt n}
=2(\lambda+\beta)\approx3.5841255106905 .
$$

The exact constant is defined by the following equations; the decimal above is an approximation. For the unique solution $z\in(0,1)$, set

$$
w=-\log z,\qquad \xi=-\log(1-z),\qquad
L=\int_0^w\frac{t}{e^t-1}\,dt,
\qquad \frac{L}{w^2}=\frac{4\operatorname{Li}_2(z)}{\xi^2}.
$$

Define $a=(1+L/w^2)^{-1/2}$, $\lambda=w/a$ and $\beta=\xi/(2a)$. In particular $\mu=\beta-\lambda>0$.

The root is unique. As a function of w, $L/w^2$ strictly decreases, whereas $\operatorname{Li}_2(z)/\xi^2$ strictly increases. The latter follows from

$$
(1-z)\xi^2\le z^2<2z\operatorname{Li}_2(z),
$$

using $\xi\le2\sinh(\xi/2)$. The endpoint limits have opposite order. The exact brackets used below also prove $\mu>0$.

## Why this matters

This solves the exponential counting problem for an entire geometric subclass. Its constant is strictly smaller than $2\pi/\sqrt3$, the constant when a point may lie on any two rich carriers; see the [double-carrier count](research:double-carrier-class). The restriction to two directions has a measurable counting cost.

## Proof

### A bipartite graph describes the geometry

After an affine change of coordinates, the two families are rows and columns. A point is an edge of a simple bipartite graph, and its carrier lengths are vertex degrees. Conversely every finite bipartite graph has such a real realization with no unintended rich lines: choose algebraically independent row and column coordinates. A determinant of three points from different rows and columns is a nonzero polynomial in those coordinates.

Put $q=\sqrt n$. For the $uq$ largest carrier degrees, let $A(u)n$ be their total. At most $u^2n/4$ graph edges have both ends among these vertices, so

$$
A(u)\le1+u^2/4+o(1),\qquad \int x\,d\nu(x)\le2,
$$

where $\nu=q^{-1}\sum_{k\ge3}t_k\delta_{k/q}$. Maximizing $A(u)-u^2/4$ gives a threshold $a'$ with

$$
(a')^2+\int(x-a')_+\,d\nu(x)\le1+o(1).
$$

The weighted partition product with weight $\lambda x+\mu(x-a')_+$ bounds the logarithmic count by $qK(a')+o(q)$, where

$$
K(a')=2\lambda+(1-(a')^2)\mu+
\frac{\pi^2}{6\lambda}
-\frac{\mu}{\lambda\beta}\operatorname{Li}_2(e^{-\lambda a'}).
$$

Here $K''<0$ and $K'(a)=0$. The defining parameter equation and
$L+w\xi+\operatorname{Li}_2(z)=\pi^2/6$ give $K(a)=2(\lambda+\beta)$. Counting uncolored degree multiplicities directly avoids counting different bipartitions of one histogram. A polynomial threshold grid absorbs the choice of $a'$.

### A degree law attaining the bound

The target total degree density is

$$
f(x)=\frac1{\exp(\lambda x+\mu(x-a)_+)-1}.
$$

First use units with $\lambda=1$ and put $\gamma=\beta/\lambda$. Give each side a mass $w$ of large vertices, fill the square between them completely, and place no edges between small vertices. Split the remaining large degrees into the two decreasing quantile functions

$$
R_A(s)=\frac{-\log(1-e^{-\gamma s})-w}{\gamma},
\qquad
R_B(s)=\frac{-\log(1-e^{-\gamma(s+w)})-w}{\gamma},
\quad 0<s<w.
$$

A Ferrers graph supplies $R_B$, using small-degree density
$\nu_B(y)=1/(e^{\gamma(y+w)}-1)$. The other side uses
$\nu_A(y)=1/(e^y-1)-\nu_B(y)$. The parameter equation makes the remaining edge masses agree.

The bipartite capacity inequalities for $R_A$ are $D(s)\ge0$, with

$$
D(s)=\int_0^w\min(y,s)\nu_A(y)\,dy-\int_0^sR_A(v)\,dv.
$$

Both endpoints vanish and

$$
D''(s)=-F(s)+F(\gamma s)+F(\gamma(s+w)),
\qquad F(t)=(e^t-1)^{-1}.
$$

The exact parameter brackets $0.36<w<0.37$ and $1.59<\gamma<1.66$ imply $D''<0$. Indeed $F(s)-F(\gamma s)>0.37F(s)$. For $s\le w/2$ compare $0.37/0.21$ with $1/0.5724$; for $s\ge w/2$ compare $0.37/0.45$ with $1/(0.8586+0.8586^2/2)$. In both cases the first quantity is larger. The accompanying checker certifies these comparisons and the parameter brackets using rational arithmetic.

Thus finite maximum-flow approximations realize the target degree law: partition both sides into small cells, use cell areas as capacities, and apply the displayed inequalities to every cut. Remove tails with vanishing first moment and refine the partition. Random finite graphs approximate the resulting step graphons. Restoring the original scale gives unit edge mass and total degree density $f$.

### From a degree law to distinct histograms

Blow up one finite graph by an integer factor $t$, replacing every edge with a complete $t$ by $t$ block. Carrier lengths and carrier counts scale by $t$, while the number of points scales by $t^2$. On each compact rank window, independently raise lengths into adjacent short intervals by attaching edges with new opposite endpoints. Those endpoints have degree one and introduce no further rich carrier.

An interval with $m$ carriers and $h$ available integer ranks gives $\binom{m+h-1}{m}$ distinct uncolored multiplicity lists. Products over disjoint intervals therefore count distinct histograms. Their Stirling limit is $\int H(f)$, where $H(v)=(1+v)\log(1+v)-v\log v$. Choose the largest blow-up fitting the point budget and fill unused positions with isolated graph edges. Refining intervals, removing tails and improving the finite approximation gives the lower bound on every sufficiently large order, matching the upper bound.

## Scope

This is an exact asymptotic theorem for the two-direction class. It does not give a finite formula for $C_{\parallel,2}(n)$, a growth constant for all c(n), or a general geometric reconstruction algorithm.

## References

The original proof and an independent exact parameter checker are recorded in [Proof of the two-direction histogram entropy formula](source:two-parallel-entropy).
