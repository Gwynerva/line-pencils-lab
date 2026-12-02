---
id: "mixed-kernel-helly-conjecture"
title: "Do character-sign constraints have short defining subsystems?"
description: "A conjectural uniform Helly bound would reduce compatibility of mixed-prime sign conditions to small subsystems."
created: "2026-12-02"
updated: "2026-12-02"
type: "conjecture"
level: "ordinary"
sequences: ["c"]
tags: ["characters", "helly-property", "open-problem"]

---

## Statement

Let A be a finite abelian group, let $\widehat A=\operatorname{Hom}(A,\mathbb Q/\mathbb Z)$ be its additive character group, and fix $a_0\in\widehat A$. For a finite set $X\subseteq\widehat A$, put

$$
Z(X)=\{g\in A:\ a(g)=a_0(g)\text{ or }a(g)=-a_0(g)\text{ for every }a\in X\}.
$$

It is conjectured that an absolute C always permits a subset $Y\subseteq X$ with $|Y|\le C(\log_2|A|)^2$ and $Z(Y)=Z(X)$. The trivial group is handled with the empty subsystem.

## Evidence and motivation

Each condition is a union of two character kernels. In the faithful primary orthogonal class, quadratic module spans give the complete algorithm in the [primary abelian orthogonal compiler](research:primary-abelian-orthogonal-compiler). This geometric result alone does not establish a subsystem bound for arbitrary nonfaithful character systems. Cyclic mixed-prime groups have the partition law of the [cyclic orthogonal count](research:cyclic-orthogonal-count). The unresolved case is simultaneous sign compatibility across several primary components in a noncyclic group.

Separate local square equations can admit different signs at different primes, so their intersection need not enforce the original global condition. A short irredundant example also supplies no universal upper bound. Even a weaker polynomial-in-$\log|A|$ subsystem theorem would help compile this geometric group class; it would not count all c(n). This remains a conjecture. [A Helly conjecture for mixed-prime character signs](source:mixed-kernel-helly).

## A quadratic lower bound is necessary

There are arbitrarily large groups for which $\Omega((\log|A|)^2)$ original conditions are indispensable. Thus a linear-size subsystem bound is false; the proposed quadratic upper bound remains open.

### Proof of the lower bound

For a prime $Q\ge5$, use $Q^2$ six-point blocks on $6Q$ points:

$$
B_{x,y}=\{(\infty,x)\}
\cup\{(s,y+sx):s=0,1,2,3,4\}.
$$

Different blocks meet at most once. On $\mathbb F_3^{6Q+1}\times\mathbb F_5^{6Q+1}$, let $a_0$ have coefficient vector $(1,0)$ and let $a_i$ have vector $(1,-2b_i)$ on each component, where $b_i$ is the block incidence vector. The witness $(1,b_j)$ has the same local sign $1-2|B_i\cap B_j|\in\{1,-1\}$ at both primes when $i\ne j$. For $i=j$ the value is $-11$, equal to $+1$ modulo three and $-1$ modulo five, so precisely its own global sign condition fails.

Factoring out the common character kernel preserves every private witness and gives a faithful group of order at most $15^{6Q+1}$. All $Q^2$ conditions remain necessary, proving the quadratic lower bound. The exact construction and rank interpretation are in the attached proof in [A Helly conjecture for mixed-prime character signs](source:mixed-kernel-helly). The lower bound concerns subsets of the original conditions, rather than all possible algorithms or encodings.
