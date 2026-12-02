---
id: "primary-abelian-orthogonal-compiler"
title: "A complete histogram algorithm for primary abelian orthogonal groups"
description: "A small quadratic module gives a complete quasipolynomial histogram algorithm for primary abelian orthogonal groups, including every representation and rich rank."
created: "2026-12-02"
updated: "2026-12-02"
type: "algorithm"
level: "ordinary"
sequences: ["c"]
tags: ["orthogonal-groups", "characters", "subclasses", "exact-counting"]

---

## Statement

Fix a prime $p$. For odd $p$, consider every abelian group $P$ of order $n=p^d$, every faithful real orthogonal representation of $P$, and the matrix group obtained by adjoining $-I$. For $p=2$, consider every abelian group $A$ of order $2n=2^d$, every involution $z\in A$, and every faithful real orthogonal representation sending $z$ to $-I$. Here $d\ge1$.

Projectivize the matrices and apply a generic real linear projection to the projective plane that preserves all dependent and independent triples. Each resulting configuration has exactly $n$ points. There is an algorithm that lists its entire set of attainable rich histograms, without repetition, and counts them in

$$
n^{O((\log(n+2))^2)}
$$

bit operations and polynomial space. The cost includes all group structures, representations, representation dimensions, rich ranks, preparation and deduplication. Repeated irreducible constituents do not affect a histogram and need not be enumerated.

This is a complete algorithm for the specified class of real configurations. It gives no algorithm of that complexity for all $c(n)$ or for arbitrary mixed-prime abelian groups. The faster closed formula for cyclic groups of every order remains the [cyclic orthogonal count](research:cyclic-orthogonal-count).

## Method

### Character tests and maximal circles

For odd $p$, write

$$
P=\bigoplus_{i=1}^{r}\mathbb Z/p^{\lambda_i}\mathbb Z,
\qquad \sum_i\lambda_i=d,
\qquad e=\max_i\lambda_i.
$$

For $p=2$, use $A$ in place of $P$ with the same invariant-factor notation. A real representation is specified, up to multiplicity, by a set $X$ of additive characters, with conjugate characters identified. Faithfulness means that their common kernel is zero; when $p=2$, also require $\chi(z)=1/2$ in $\mathbb Q/\mathbb Z$ for every $\chi\in X$. Choose $\chi_0\in X$.

For an element of exact order $p^a$, write

$$
\begin{aligned}
g_i&=p^{\max(\lambda_i-a,0)}x_i,\\
\ell_{\chi,a}(x)
&=\sum_i\chi_i p^{a-\min(\lambda_i,a)}x_i
\pmod {p^a}.
\end{aligned}
$$

The element lies on a matrix circle through the identity exactly when, for every $\chi\in X$,

$$
\ell_{\chi,a}(x)^2-\ell_{\chi_0,a}(x)^2
\equiv0\pmod {p^{a+\delta}},
\qquad \delta=\begin{cases}0,&p\ne2,\\1,&p=2.\end{cases}
$$

For $p=2$, squares of residues modulo $2^a$ are well defined modulo $2^{a+1}$. Let $R_a$ count the elements of exact order $p^a$ passing these tests and set

$$
C_a=\frac{R_a}{\varphi(p^a)},\qquad C_{e+1}=0.
$$

All rich histogram entries follow from

$$
\begin{aligned}
t_{p^a}&=\frac{n}{p^a}(C_a-C_{a+1})
&& (p\ne2,\ a\ge1),\\
t_{2^{a-1}}&=\frac{n}{2^{a-1}}(C_a-C_{a+1})
&& (p=2,\ a\ge3).
\end{aligned}
$$

All other rich entries are zero; ordinary pairs satisfy the usual pair-budget identity. In the second line, an order-four circle has only two projective points and contributes no rich entry.

### One small module for every order

For each $\chi\in X$, form the vector $Q_\chi$ of product differences

$$
\chi_i\chi_j-(\chi_0)_i(\chi_0)_j,\qquad i\le j.
$$

Store its $(i,j)$ coordinate modulo $p^{\min(\lambda_i,\lambda_j)}$. For $p=2$, store diagonal coordinates instead modulo $2^{\lambda_i+1}$. These vectors lie in a finite module of order $p^D$, where

$$
\begin{aligned}
D&=\sum_{i\le j}\min(\lambda_i,\lambda_j)+\delta r,\\
D&\le\frac{d(d+1)}2+\delta d.
\end{aligned}
$$

At most $D$ original vectors generate their full submodule. Keep their characters, $\chi_0$, and at most $r$ original characters generating the whole dual group. Thus at most $D+r+1$ characters preserve faithfulness and every histogram entry.

Enumerate the partitions of $d$, the distinguished involutions when applicable, and all character lists of this bounded length. Test faithfulness and the displayed congruences directly on the finite group. For polynomial-space deduplication, enumerate candidate histogram vectors first and test whether each is attained; each coordinate is between zero and $\binom n2$.

## Correctness

### Matrix lines are group circles

Translate a projective line containing three group matrices so that it contains $I,U,V$, with $V=aI+bU$. Distinct projective points imply $ab\ne0$. Orthogonality gives

$$
(a^2+b^2)I+ab(U+U^{\mathsf T})=I.
$$

Consequently $U=cI+sJ$ for a real orthogonal complex structure $J$, where $s\ne0$. The orthogonal matrices in $\operatorname{span}(I,J)$ form a circle, whose intersection with the finite group is cyclic. Conversely every such cyclic circle gives a projective carrier. A generic projection preserves this finite incidence structure: each independent triple excludes a proper algebraic set of projections.

Faithfulness ensures that some character evaluates to a unit on every element of exact order $p^a$. For odd $p$, equality of the squares of two units modulo $p^a$ is equivalent to equality up to sign. For $p=2$, the corresponding equivalence uses modulus $2^{a+1}$: one of the valuations of $u-v,u+v$ is exactly one, so the other must be at least $a$. The order-two case is immediate. Therefore the congruences express precisely equality of the cosine phases. In the even case they also force $g^{2^{a-1}}=z$, by faithfulness.

Each nonscalar circle is uniquely determined by $I$ and any nonscalar element in it. Thus $C_a$ counts cyclic subgroups of order $p^a$, each belonging to one maximal circle. A maximal circle of order $p^b$ contains exactly one such subgroup for every $a\le b$. Subtraction gives the number of maximal circles of each order. Translation acts transitively on the projective points, so dividing their incidence counts by their projective size proves the formulas for $t_k$. The scalar subgroup $\{I,-I\}$ is excluded from this subtraction because it belongs to every circle.

### Compression preserves every layer

The coefficient of $x_ix_j$ at order $p^a$ is multiplied by

$$
p^{2a-\min(\lambda_i,a)-\min(\lambda_j,a)},
$$

and also by two off the diagonal. The inequality

$$
\min(\lambda_i,a)+\min(\lambda_j,a)-a
\le\min(\lambda_i,\lambda_j)
$$

shows that the stored precision suffices for every layer. The extra diagonal bit and the off-diagonal factor two give exactly the required extra bit for $p=2$. Thus each order-level quadratic form is a linear image of $Q_\chi$. Generators of their module preserve all common zeros.

Each strict enlargement of a submodule increases its order by a factor at least $p$, so at most $D$ original vectors suffice. A basis of the images of $X$ modulo $p$ in the dual group lifts to a generating set of at most $r$ original characters: iterating the equality modulo $p$ terminates because the group is finite. Retaining those characters preserves faithfulness and adds no constraint outside the old module.

There are at most $n^{O(D+r)}$ lists, and direct evaluation costs a polynomial in $n$. There are only $O(\log n)$ possible rich ranks, so the outer histogram enumeration costs $n^{O(\log n)}$ time with polynomial space. Since $d=O(\log(n+2))$, these costs give the stated bit bound.

## The prime-exponent specialization

For an odd prime $p\ge7$, put

$$
Z(X)=\{s\in\{-1,1\}^d:(a\cdot s)^2=1\text{ for all }a\in X\}.
$$

Define

$$
\mathcal C_p(d)=\{|Z(X)|/2:X\subseteq\mathbb F_p^d\},
\qquad L=1+\binom d2.
$$

For all groups of order $2p^d$ and exponent $2p$ with a central involution represented by $-I$, the entire histogram set is

$$
t_p=p^{d-1}C,\qquad C\in\mathcal C_p(d),
$$

with no other rich rank. It suffices to enumerate sets $X$ of size at most $L$.

Indeed, for the elementary abelian group choose basis characters. Their equal-phase test restricts the phase vector to the sign cube. Each additional character gives

$$
q_a(s)=\sum_i a_i^2-1+2\sum_{i<j}a_ia_js_is_j.
$$

These polynomials span a space of dimension $L$, so $L$ original equations preserve the zero set. The high-rank normal-core theorem in the [orthogonal phase bound](research:orthogonal-phase-bound) handles the nonabelian groups: their $p$-lines are cosets of one elementary abelian core. A smaller core adds no new values, because adjoining a coordinate with the equation $(s_1+2s_j)^2=1$ forces $s_j=-s_1$ and preserves the number of solutions. A zero character realizes the empty rich histogram.

For $d\ge3$, the largest and second-largest values of $t_p$ are respectively

$$
(2p)^{d-1},\qquad \frac34(2p)^{d-1}.
$$

A nonzero multilinear polynomial of degree at most two on the sign cube is nonzero on at least one quarter of it, by induction on the variables. One nontrivial $q_a$ therefore removes at least one quarter. Equality is attained by $a=(1,1,1,0,\ldots,0)$, since precisely six of the eight sign triples have sum $\pm1$.

## Scope and evidence

The attached finite checks compare direct phase equalities, the quadratic tests and explicit inclusion-maximal cyclic subgroups for eleven small primary-group cases. A separate exact mask-closure calculation checks nine prime-exponent cases. These finite checks support the implementation; the proof above supplies the unbounded result. [Quadratic-module compilation of primary abelian matrix configurations](source:primary-abelian-compiler).

For mixed primes, independent local square equations can choose different signs on different primary components; they do not enforce a single global sign. The relevant general short-subsystem question remains the [character-sign Helly conjecture](research:mixed-kernel-helly-conjecture). The normal-core theorem alone also does not extend the all-rank count to arbitrary nonabelian groups of higher prime-power exponent.
