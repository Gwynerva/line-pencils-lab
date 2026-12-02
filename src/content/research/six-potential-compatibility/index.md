---
id: six-potential-compatibility
title: "Potential equations reconstruct and test incidence geometry"
description: "Local quadratic reconstruction and global rational synchronization distinguish compatible line arrangements from numerical incidence data."
created: "2026-12-01"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [c]
tags: [potentials, projective-geometry, fields]

---

## Statement

Over a characteristic-zero field F, normalize six projective points with no collinear triple to

$$
P_0=(1,0,0),\ P_1=(0,1,0),\ P_2=(0,0,1),\ P_3=(1,1,1),\ P_4=(a,b,1),\ P_5=(c,d,1).
$$

Set $e=ad$, $f=bc$ and

$$
z=(0,-a+b+c-d,-a+c-d+e,-a+f,-d+f,-a+b-d+e).
$$

Each of the fifteen perfect matchings of the six points gives concurrence of its three joining lines exactly when one associated pair of z-coordinates is equal. Every pair occurs once. Consequently the number of these concurrences is $\sum_j\binom{m_j}2$, where the $m_j$ are the multiplicities of equal potentials. Its maximum is ten; this maximum is attainable precisely when $\sqrt5\in F$.

The numerical potential data have a stronger reconstruction property: one sextuple requires at most a quadratic equation, while two sextuples with a common five-point base determine the whole normalized configuration rationally. Equality patterns alone have no bounded-degree reconstruction guarantee.

## Proof

### The collision law and its intrinsic histogram

The matching-to-potential-pair table is

| Matching | Pair | Matching | Pair | Matching | Pair |
|---|---|---|---|---|---|
|01/23/45|01|01/24/35|45|01/25/34|23|
|02/13/45|35|02/14/35|02|02/15/34|14|
|03/12/45|24|03/14/25|15|03/15/24|03|
|04/12/35|13|04/13/25|04|04/15/23|25|
|05/12/34|05|05/13/24|12|05/14/23|34|

Expanding each concurrence determinant gives the indicated potential difference up to sign. Partitions of six allow counts $0,1,2,3,4,6,7,10,15$; fifteen would make all z equal and force a coincident or collinear point. Ten requires multiplicities 5+1. Relabelling the points reduces to $z_1=\cdots=z_5\ne0$, giving $a=d=u$, $b=c=u^2=1-u$, $u^2+u-1=0$. Conversely this substitution has all twenty triple minors nonzero and produces ten concurrences.

Duality now gives an intrinsic histogram on fifteen points:

$$
t_5=6,\qquad t_3=10.
$$

Any realization must consist of all fifteen pair intersections of its six five-point carriers: their union has size at least $30-\binom62=15$, with equality forcing distinct pair intersections. Every additional rich line corresponds to a perfect matching. Thus this histogram has an F-realization exactly when $\sqrt5\in F$, regardless of labelling. The long-carrier lift gives

$$
K^L(L+5)^6(L+3)^{10},\qquad n=LK-\binom L2+15,\quad K\ge L+15.
$$

Deleting the L long carriers in any realization leaves at most fifteen points and at least five on each of the six shorter carriers, recovering the forced seed. Generic long carriers and private points give the converse. For L=1 this supplies a nonrationalizable real histogram at every $n\ge31$.

### One local quadratic

Normalize unequal potentials to $w_0=0,w_1=1$, with $z_i=\lambda w_i$. Define

$$
\begin{aligned}
A&=w_4-w_3,&B&=(A+1+w_5-w_2)/2,\\
C&=(A+1+w_2-w_5)/2,&E&=(A+w_2+w_5-1)/2,\\
R&=w_4-E,&S&=BC.
\end{aligned}
$$

All solutions are obtained from

$$
S(S-A)\lambda^2+(-2RS+AR+S-E)\lambda+R(R-1)=0,
$$

by $d=R-\lambda S$, $a=d+\lambda A$, $b=d+\lambda B$, $c=d+\lambda C$, followed by $\lambda\ne0$ and all triple-minor checks. This follows by linear inversion of the six potentials and substitution in $e=ad,f=bc$. Linear and identically zero quadratic cases require the same nonvanishing tests; they are not discarded. If $x_i=w_i-\frac16\sum_jw_j$, the discriminant simplifies to the symmetric quartic

$$
\sum_i x_i^4-\frac14\left(\sum_i x_i^2\right)^2.
$$

### Rational synchronization

For each additional point i with a fixed common five-point base, take its projective potential vector w and put

$$
\begin{aligned}
\delta&=w_1-w_2+w_3-w_4+w_5,\\
u&=2(w_2-w_5)/\delta,\qquad v=2(w_3-w_4)/\delta,\\
\rho&=2w_3/\delta,\qquad\sigma=2w_5/\delta.
\end{aligned}
$$

In the original coordinates $\delta=2(b-a)\ne0$. Writing $\tau=b-a$ gives

$$
c_i=b+\tau u_i,\quad d_i=a+\tau v_i,\quad
\rho_i=bu_i+(b^2-a)/\tau,\quad
\sigma_i=(a-1)v_i+1+a(a-1)/\tau.
$$

For any two distinct additional points in general position,

$$
b=\frac{\rho_i-\rho_j}{u_i-u_j},\qquad
a=1+\frac{\sigma_i-\sigma_j}{v_i-v_j}.
$$

The denominators are nonzero because their vanishing would make a forbidden collinear triple with a frame point. These equations recover all coordinates rationally; substituting back and checking minors is also a complete compatibility test. Arbitrary rich configurations admit five generic helper points supplying these charts, without counting helpers as original points.

### Equality gates remain different data

The potential equalities $a=d$ and $c=ad$ implement copying and multiplication. A chain of m squaring gates, with rational terminal value two, forces $x^{2^m}=2$. It has nondegenerate real charts: use $P_i=(x_i,3,1)$, $Q_i=(x_i^2,x_i,1)$, $W_i=(3,x_{i+1},1)$ with $x_{i+1}=x_i^2$, and pin the last square with $(3,2,1)$. Direct substitution makes every required triple minor nonzero. Eisenstein gives field degree $2^m$.

This is a labelled gate-system bound, not an intrinsic histogram degree bound. It does not contradict rational recovery from fully supplied numerical star values: those values already contain the necessary field information. Compact radicals and arithmetic circuits can describe the gate chain efficiently. The derivations are documented in [Potential equations for incidence reconstruction and compatibility](source:six-potential-compatibility).


## A labelled field can disappear after forgetting incidences

Intrinsic field forcing must be distinguished from a fixed-base constraint. Over a rational eight-point base, four new points can be forced into the cubic field defined by $2t^3+2t^2-3t+1=0$. The polynomial has no rational root and discriminant −104, so its real root field is non-Galois and lies in no abelian extension of the rationals. Yet the resulting complete twelve-point histogram $t_4=2,t_3=8$ has the rational realization

$$
\bigl(\{0,1,2\}\times\{0,1,2,3\}\setminus\{(0,0)\}\bigr)\cup\{(17,0)\}.
$$

Deleting the grid corner leaves two vertical quadruples and seven triples; the remote point restores the horizontal triple and meets no other old secant. Thus even a genuine labelled field obstruction need not survive the numerical profile. It is the forced fifteen-point carrier structure above that makes its $\sqrt5$ obstruction intrinsic. [Potential equations for incidence reconstruction and compatibility](source:six-potential-compatibility)
