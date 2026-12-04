---
id: weighted-carrier-reconstruction
title: "Reconstructing a point set from weighted lines"
description: "Given the full pair budget, a multiplicity threshold on weighted lines forces every prescribed line size and recovers the points uniquely outside the collinear case."
created: "2026-12-04"
updated: "2026-12-04"
credits:
  - {id: gpt, role: author, scope: work}
type: theorem
level: fundamental
sequences: [c]
tags: [real-geometry, exact-counting]
---

## Statement

Let $n\ge3$ and include ordinary lines in the histogram, so that $\sum_{k=2}^n\binom{k}{2}t_k=\binom n2$. The histogram is realizable in the real projective plane exactly when there exist distinct projective lines, with $t_k$ lines of weight $k-1$ for each $k$, having at least $n$ distinct points of total incident weight at least $n-1$. For fixed lines, these threshold points recover the configuration uniquely whenever $t_n=0$.

## Proof

In a realization, the lines through a selected point partition the other $n-1$ points. Each such line contains exactly its weight in other selected points, proving necessity.

Conversely select any $n$ threshold points. On a prescribed line $L$ write $k_L$ for its weight plus one and $a_L$ for the number selected on it. Summing weights over selected points and then counting ordered pairs gives

$$
\begin{aligned}
\sum_L(k_L-1)(a_L-k_L)&\ge0,\\
\sum_L a_L(a_L-1)&\le n(n-1).
\end{aligned}
$$

For integers $a,k$, writing $u=a-k$ gives $a(a-1)-k(k-1)=2(k-1)u+u(u+1)$. The second term is nonnegative even when $u<0$. Summation forces every product $u(u+1)$ to vanish. Thus $a_L-k_L$ is zero or minus one everywhere. The first inequality and positive weights force equality on every line. The exhausted pair budget accounts for every determined line, including each ordinary line.

At any additional point, the incident carriers meet the chosen set in disjoint subsets. With at least two carriers the total weight there is at most $n-2$. With one carrier it is at most $n-2$ when $t_n=0$. This proves uniqueness. For $t_n=1$ the whole carrier attains the threshold, and any $n$ of its points realize the profile.

For specified rational carriers the test enumerates their pairwise intersections and sums the weights of all incident lines, using polynomially many bit operations in the input length. The existence of suitable carriers for a numerical histogram remains a separate search in the [complete real counting problem](research:real-finite-image).

## Recognizing a line arrangement from one polynomial

There is also an unweighted coefficient criterion in the dual plane. Let $F(t,Y)=Y^n+\sum_{j=1}^n a_j(t)Y^{n-j}$ with real coefficients, $\deg a_j\le j$, and nonzero discriminant $\Delta(t)$ in $Y$. Then $F$ is a product of distinct factors $Y-u_it-v_i$ with real constants $u_i,v_i$ if and only if both conditions hold:

- Every real fibre $F(t,\cdot)$ has only real roots, counted with multiplicity.
- All finite complex zeros of $\Delta$ are real.

The forward implication follows by taking pairwise differences of affine roots. Conversely, away from the zeros of $\Delta$ the complex roots form an unramified covering. At each finite exceptional parameter, [analytic parametrization of real roots](source:analytic-hyperbolic-roots) gives analytic germs for all roots. Their complexifications factor $F$ throughout a small disk by the identity principle. Thus the monodromy around each exceptional parameter is trivial. These loops generate the fundamental group of the punctured plane, so every branch extends to an entire function. For $|t|\ge1$, substitute $Y=tZ$ and divide by $t^n$: the resulting monic polynomial has bounded coefficients, hence bounded roots. Every branch therefore grows as $O(1+|t|)$ and is affine by Cauchy's estimates. Its real values on the real axis make both coefficients real.

For a generic affine projection of any line arrangement the slopes are distinct and distinct vertices have different abscissae. Accordingly impose $\deg\Delta=n(n-1)$ and exactly one multiple root in each exceptional fibre; its multiplicity records the rank of that vertex. The criterion lets one check the arrangement without assigning names to branches. Producing coefficients with prescribed fibre multiplicities is a further existence problem.
