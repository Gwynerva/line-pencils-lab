---
id: "critical-boundary-count"
title: "Counting all abstract histograms from infeasibility boundaries"
description: "A signed boundary-moment formula counts b(n) using polynomially many categories; computing their weights remains a separate problem."
created: "2026-12-01"
updated: "2026-12-03"
type: "theorem"
level: "ordinary"
sequences: ["b"]
tags: ["algebra", "exact-formula", "support"]

---

## Statement

Fix $n\ge3$. In $\mathbb Q[y_3,\ldots,y_n]$, let $I_n$ be the monomial ideal of abstractly infeasible rich profiles, and let $G_n$ be its minimal monomial generators. Write $g_{n,k,r}$ for the number of these numerical generators with smallest rank $k$ and $r$ blocks. Then

$$
b(n)=\sum_{k=3}^n(-1)^{k-3}\sum_r\binom r{k-2}g_{n,k,r}.
$$

Only categories satisfying

$$
(k-3)\binom k2\le\binom n2,\qquad r\le1+\left\lfloor\frac{\binom n2}{\binom k2}\right\rfloor
$$

can contribute. There are $O(n^2)$ such categories, with $k(k+1)\le 2n+12$, so $k=O(\sqrt n)$. For $n<3$, $b(n)=1$. [Counting all abstract histograms from infeasibility boundaries](source:critical-boundary).

## Proof

Deleting or shrinking an abstract block preserves feasibility. In the variable order $x_1=y_n,\ldots,x_{n-2}=y_3$, infeasibility is therefore strongly stable: replacing a variable by an earlier one preserves membership in $I_n$.

Each ideal monomial has a unique factorization $uv$ in which $u\in G_n$ and all indices in $v$ are at least the largest index in $u$. To see this, sort the factors and take the shortest initial prefix entering the ideal. Strong stability forces this prefix to be minimal; conversely minimality makes the prefix unique.

Let $B_{n,k}(t)=\sum_r g_{n,k,r}t^r$. The disjoint factorization gives

$$
Z_{b,n}(t)=\frac1{(1-t)^{n-2}}-\sum_{k=3}^n\frac{B_{n,k}(t)}{(1-t)^{k-2}}.
$$

All poles cancel because $Z_{b,n}$ is a polynomial. Expanding at $1-t=0$ and taking the constant term gives the scalar formula. Deleting the smallest block of a minimal generator leaves a feasible parent, so $(r-1)\binom k2\le\binom n2$. A nonzero binomial weight needs $r\ge k-2$, yielding the cutoff.

### A square-root cutoff

For a contributing generator, $r\ge k-2$. Deleting one smallest block leaves a feasible parent with at least $k-3$ blocks of size at least $k$. Take any $k-3$ of these blocks. The sum of their sizes minus the sum of their pairwise intersections is a lower bound on their union. It follows that

$$
\begin{aligned}
n&\ge k(k-3)-\binom{k-3}{2}\\
 &=\frac{k(k+1)-12}{2}.
\end{aligned}
$$

More generally, every minimal generator is obtained by appending one rank to a feasible parent. The [smaller candidate domain](research:abstract-pair-deletion#a-smaller-candidate-domain) therefore supplies an enumerable test set of size at most $(n-2)A_n$ for generator discovery. Certifying the parent and the other immediate deletions still requires exact feasibility decisions.

## Why it matters and what remains

Once the category counts are known, evaluation takes polynomial bit time. Their preparation remains unresolved: even the $k=3$ category contains the maximum-triangle-extension aggregate for every non-triple core. A small number of categories does not make those counts easy to obtain. This is a full exact formula, rather than a polynomial-time algorithm or a recurrence from previous scalar values. Real support is not a divisibility downset, so this ideal identity does not transfer to $c$.
