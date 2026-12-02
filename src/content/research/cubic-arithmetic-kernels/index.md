---
id: cubic-arithmetic-kernels
title: "Exact triple-count spectra for subsets of cubic groups"
description: "Complement identities and prime-power arithmetic count specified cubic subsets without enumerating every geometric witness."
created: "2026-12-01"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [c]
tags: [cubic-groups, subclasses]

---

## Statement

For a finite abelian group $G$ of order $N$, define $\tau=|G[3]|$ and $e(y)=|\{x\in G:-2x=y\}|$. For a subset $A$, let $d=|A|$, let $T$ count distinct-element unordered zero-sum triples, let $W$ count unordered zero-sum triples allowing repetitions, and put $E_2=\sum_{y\in A}e(y)$. The notation $E_2$ here is a doubling statistic, distinct from histogram pair energy.

Set $T_G=(N^2-3N+2\tau)/6$ and $W_G=(N^2+3N+2\tau)/6$. Complementation acts exactly on numerical states by

$$
\begin{aligned}
d'&=N-d, &E_2'&=N-E_2,\\
T'&=T_G-\frac{d(N-1-d)}2+\frac{E_2}2-W,\\
W'&=W_G-\frac{d(N+1-d)}2-\frac{E_2}2-T.
\end{aligned}
$$

It is an involution on attained states. For odd $N$, $E_2=d$, so the marginal $T$- and $W$-spectra swap by reflection and translation.

Define

$$
M(2u)=\frac{u(u-1)}2,\qquad M(2u+1)=\left\lceil\frac{u^2}2\right\rceil.
$$

For $s\ge1$, prime $p>30(s+1)$ and $a\ge1$, the complete spectra over all $s$-element subsets of $C_{p^a}$ are respectively $\{0,\ldots,M(s)\}$ and $\{0,\ldots,M(s+2)\}$. Allowing an arbitrary free abelian factor does not enlarge these spectra.

Consequently, deleting any $s$ points from the full cyclic grid of order $N=p^a$ on an irreducible real cubic gives exactly the triple-count interval

$$
[Z_{N,s}-M(s+2),Z_{N,s}],\qquad
Z_{N,s}=\frac{N^2-3N+2}{6}-\frac{s(N-3)}2+\binom s2.
$$

The family contains exactly $M(s+2)+1$ numerical profiles. The empty deletion case has one profile and is treated separately.

## Proof

Write $R$ for the ordered zero-sum count, $H_A=|\{x\in A:-2x\in A\}|$ and $F_A=|A\cap G[3]|$. Then

$$
R=6T+3H_A-2F_A,\qquad W=T+H_A.
$$

For complements, inclusion–exclusion gives $R'=N^2-3dN+3d^2-R$, while $H_A'=N-d-E_2+H_A$ and $F_A'=\tau-F_A$. Substitution proves the exact state map. In even groups $E_2$ cannot generally be dropped: singleton masks with the same $T,W$ can have different numbers of doubling preimages.

For the prime-power bound, represent the selected cyclic labels by distinct roots of unity $z_i$. Replace their diagonal matrix by the similar companion matrix of $\prod_i(X-z_i)$. Reduction modulo $1-\zeta_{p^a}$ turns it into a regular unipotent block. Matrix rank cannot increase under this reduction. The eigenvalue-one kernel dimensions on the exterior and symmetric cubes therefore bound $T$ and $W$.

Those limiting kernel dimensions are $M(s)$ and $M(s+2)$. One can identify the regular nilpotent with the raising operator on $\operatorname{Sym}^{s-1}(K^2)$. In characteristic $p>3(s-1)$, the Clebsch–Gordan splittings and symmetry projectors use only invertible denominators. Each irreducible summand contributes one kernel vector, counted by the middle weight. The exterior-cube middle rank is $M(s)$; replacing weak indices $(i,j,k)$ by strict indices $(i,j+1,k+2)$ gives $M(s+2)$ for the symmetric cube. Logarithms and exponentials identify the unipotent and nilpotent kernels. For a free factor, first compress its finite relevant differences and triple sums by a separating integer functional, then reduce its Laurent variable at one.

Every intermediate value has an integer witness with coordinates bounded by $5s+5$: start from a centered interval, add one outer point to vary the number of completing unordered pairs one at a time, and use inactive positive padding for smaller cores. The same induction works for pairs with repetition. Reducing modulo $p>30(s+1)$ preserves both distinctness and every relevant zero sum; embedding $C_p$ in $C_{p^a}$ finishes the lower bound. Finally the complement identity for odd order gives $T(G\setminus A)=Z_{N,s}-W(A)$.

## A different exact region: the top multiset strip

For smooth points of an irreducible real cubic, set

$$
U(s)=\left\lfloor\frac{s(s+3)}6\right\rfloor+1,\qquad
L(s)=\left\lfloor\frac{s^2+2s+7}6\right\rfloor.
$$

In a fixed finite real cubic group of order $N$, for every $s\ge14$ the complete $W$-spectrum **above** $L(s)$ is

$$
\{U(s):s\mid N\}\ \cup\
\{U(s)-1:3\mid s,\ 3s\mid N\}.
$$

An element is omitted when its condition fails. This strip need not be an integer interval.

To prove this, the ordered closure defect $D$ of any finite subset is either zero or at least $s-1$. Quotient by its translation stabilizer of size $q$. At most one quotient element has a reflection preserving the quotient set; two would create an additional translation. If there are $t\ge2$ cosets, at least $t-1$ rows fail, giving $D\ge q^2(t-1)\ge s-1$. A single nonclosed coset has $D=s^2$. The identity $6W=s^2-D+3H_A+2F_A$, with $H_A\le s$ and $F_A\le3$, now bounds every noncoset by $L(s)$. A closed coset has $H_A=s$ and either one flex when $3\nmid s$, or zero or three when $3\mid s$. Subgroup and flex-free translate existence give precisely the divisibility conditions displayed above.

The torsion-free and two-torsion spectra are treated separately in [small-torsion cubic spectra](research:small-torsion-cubic-spectra).

## Use and scope

The prime-power interval counts use arithmetic on $O(\log N+\log s)$-bit integers. The top-strip pairs $(s,W)$ are counted by elementary divisor sums. Neither the general complement map nor a polynomial bound on numerical-state size prepares the unknown middle-density support. External points off the cubic and arbitrary real profiles remain outside these formulas. Full proofs and provenance: [Arithmetic formulas for cubic subset triple spectra](source:cubic-arithmetic-kernels). A restricted-family counterexample to generic image counting is the [graph-restricted cubic image count](research:cubic-mask-image-hardness).

The local standard-library [verification script](verify.py) checks complement identities and the closure-defect gap on all subsets of several small cyclic and noncyclic groups, and the specified top strip in four finite cyclic groups. These checks supplement the proofs without establishing their unbounded hypotheses.

Two different exact families use the dual geometry of cubic groups: the [prime cubic-secant count](research:prime-cubic-secant-count) counts private extensions with bounded undesignated rich lines, while the [cyclic three-family count](research:cyclic-three-net-count) counts masks and extensions of a three-family grid with no undesignated rich lines. Neither formula counts arbitrary cubic subsets or all of c(n).
