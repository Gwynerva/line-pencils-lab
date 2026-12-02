---
id: residue-certified-class
title: "Polynomial counting of a prime-residue abstract histogram class"
description: "Distinct-prime residue columns realize a specified growing class whose exact count has square-root-logarithmic exponential growth."
type: algorithm
level: ordinary
sequences: [b]
tags: [exact-counting, residue-packing, euler-products, subclasses]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

For a nonempty rich histogram with maximum rank $K$, write $R_j=\sum_{k\ge j}t_k$ for $1\le j\le K$, so $R_1=R_2=R_3$. Put $q_{K+1}=1$ and, descending in $j$, let $q_j$ be the smallest prime strictly greater than $q_{j+1}$ with $q_j^2\ge R_j$. Define the canonical cost $C(h)=\sum_{j=1}^Kq_j$.

Every histogram with $C(h)\le n$ is abstractly feasible on exactly $n$ points. Let $P(n)$ count all such histograms, together with the empty histogram. There is an exact algorithm using $O(n^8)$ integer additions, polynomial memory and polynomial bit cost. Moreover,

$$
\log P(n)=\Theta\!\left(\sqrt{n\log(n+2)}\right).
$$

Consequently the fraction of these numerical histograms having a real representative is at most $\exp(-\Omega(\sqrt{n\log n}))$. This compares sets of histograms, without recognizing which individual members are real.

## Method

Sieve the primes through $n$ and tabulate $\operatorname{Next}(q,R)$, the least prime greater than $q$ whose square is at least $R$. For each $K=3,\ldots,n$, start a state for every $R_K\in[1,n^2]$, with $q_K=\operatorname{Next}(1,R_K)$ and initial cost $q_K$. Descend from rank $j$ to $j-1$ by choosing every $R_{j-1}\in[R_j,n^2]$, replacing $q$ by $\operatorname{Next}(q,R_{j-1})$ and adding that prime to the cost. Reject costs above $n$.

At rank three, impose $R_2=R_1=R_3$ and add the next two primes. Accept when the final cost is at most $n$. Sum accepted state counts and add one. Keeping states indexed by current rank, tail, prime and cost gives the stated complexity. Counts have $O(n\log(n+2))$ bits.

## Correctness

Index the prescribed blocks by $i=0,\ldots,R_3-1$ in decreasing size. Column $j$ has $q_j$ points labelled by residues modulo $q_j$; block $i$ uses $(j,i\bmod q_j)$ whenever its size is at least $j$. Two blocks agreeing in columns $a<b$ would have $q_aq_b\mid i'-i$, while $0<i'-i<R_b$ and $q_aq_b\ge R_b$. This is impossible. Thus every pair belongs to at most one block. Complete unused pairs by ordinary blocks and pad to $n$ points.

Every histogram has exactly one positive descending tail sequence and one canonical prime sequence, so the dynamic program counts it once. It counts neither prime choices nor witness arrangements.

Standard prime estimates give the uniform construction bound

$$
N_b(h)\le C\sum_{j\le K}\sqrt{R_j}+CK^2\log(K+2)
 \le C\sqrt{E(h)\log(K+2)}+CK^2\log(K+2).
$$

For the entropy lower bound, take $K=\lfloor\alpha\sqrt{n/\log n}\rfloor$ with sufficiently small fixed $\alpha>0$ and choose each $t_3,\ldots,t_K$ independently from $0,\ldots,\lfloor n/K\rfloor$. The bound makes every certificate fit and supplies $\exp(\Omega(\sqrt{n\log n}))$ histograms. Conversely, $K$ distinct primes of total at most $n$ force $K=O(\sqrt{n/\log n})$, and each multiplicity is at most $n^2$. This gives the matching upper bound. The real comparison follows from the [real histogram growth bounds](research:real-entropy-bounds).

## A larger rank-capped Euler box

For every fixed $\epsilon>0$, there is an absolute $c>0$ such that all sufficiently large $n$ admit every histogram with

$$
K\le n^{1/2-\epsilon},\qquad E(h)\le c\,n^2/\log(n+2).
$$

For any cutoffs covered by that guarantee, the entire box has exact count

$$
\sum_{e=0}^{B}[z^e]\prod_{k=3}^{K}(1-z^{\binom k2})^{-1},
$$

computed in $O(KB)$ additions. The numerical constant and onset are not extracted; the canonical prime-cost predicate is explicit at every order. This rank-capped box and the rank-free band in the [exact low-energy partition count](research:low-energy-euler-band) have different hypotheses.

The residue columns are abstract labels. The result gives no straight-line realization and no equality $P(n)=b(n)$. Construction, prime bounds and all count arguments: [Prime-residue constructions and exact abstract histogram counts](source:residue-packing).
