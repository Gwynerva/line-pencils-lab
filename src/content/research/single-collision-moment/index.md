---
id: single-collision-moment
title: "One modular collision moment determines the full histogram count"
description: "A shared exponent lets a single residue recover the number of occupied histograms with subexponential preparation and decoding."
created: "2026-12-04"
updated: "2026-12-04"
type: algorithm
level: fundamental
sequences: ["b", "c"]
tags: ["moments","exact-counting"]
credits:
  - {id: gpt, role: author, scope: work}
---

## Statement

Let $W_h$ count labelled combinatorial realizations of histogram $h$, retaining only realizable types for $c$. The collision moment $C_j=\sum_h W_h^j$ counts ordered $j$-tuples of types with equal profiles. One residue $C_J\bmod Q$ determines the full $b(n)$ or $c(n)$. Choosing $J,Q$ and decoding cost $2^{o(n)}$ bit operations. Computing the input residue is a separate task.

## Method

Let $H$ bound the size of the [profile candidate domain](research:abstract-pair-deletion#a-smaller-candidate-domain), with $\log H=O(\sqrt n\log(n+2))$. A type partitions the $\binom n2$ pairs into lines, so $\log_2 W_h\le L$ for an explicit $L=O(n^2\log(n+2))$. For successive positive integers $J$, collect distinct primes $p>H$ with $p-1\mid J$, stopping when their product $Q>2^{HL}$. [Proposition 10 of Adleman, Pomerance and Rumely](source:apr-shifted-primes) guarantees some $J<x^2$ with more than $\exp(c\log x/\log\log x)$ such primes before the restriction $p>H$. Taking $\log x$ a sufficiently large multiple of $\log(2+H(L+1))\log\log(3+H(L+1))$ provides more than $H(L+1)$ primes. Trial division suffices in time polynomial in the final $J,H,L$, hence subexponential in $n$. The last factor is at most $J+1$.

## Correctness

For each retained prime the least nonnegative residue of $C_J$ equals the integer number of profiles whose $W_h$ is nonzero modulo $p$: Fermat's theorem makes every surviving summand one, and the count is at most $H<p$. At least one retained prime divides none of the positive weights because their product is at most $2^{HL}<Q$. Return the largest of the residues. This reconstruction uses equal-profile tuples; [moments of numerical histogram codes](research:modular-support-rank) are different inputs. On the [sublinear-defect sector](research:sparse-carrier-defect-count) all the weights can themselves be computed in subexponential time.
