---
id: scalar-complexity-implications
title: "What a scalar time lower bound would separate"
description: "Compact profile encodings convert fast recognition into fast exact counts and give necessary complexity-class separations for an exponential lower bound."
created: "2026-12-04"
updated: "2026-12-04"
type: theorem
level: fundamental
sequences: ["b", "c"]
tags: ["complexity","exact-counting"]
credits:
  - {id: gpt, role: author, scope: work}
---

## Statement

If $\mathrm{NP}\subseteq\mathrm E$, then $b(n)$ is computable in $2^{o(n)}$ deterministic bit operations. If $\exists\mathbb R\subseteq\mathrm E$, the same holds for both $b(n)$ and $c(n)$. Here $\mathrm E$ means deterministic time $2^{O(m)}$ in language input length $m$. In particular, ruling out every such algorithm for $b$ would separate P from NP. Ruling one out for $c$ would separate P from PSPACE.

## Proof

The [sharp bound on distinct rich ranks](research:histogram-birth-bound) gives at most $J_n=\lfloor\sqrt{4n+3}floor-3=O(\sqrt n)$ occupied ranks at order $n\ge4$. The smaller orders are fixed cases. A compact fixed-length input encoding therefore consists of a binary order and $O(\sqrt n)$ rank–multiplicity pairs, each using $O(\log(n+2))$ bits. Pad to exactly this many slots using zeros, require strictly increasing nonzero ranks, reject oversize counts and require a unique padding convention. This is an encoding of candidates; it does not certify existence.

Define the language of valid feasible encodings, rejecting noncanonical lengths before expanding the order. On canonical inputs $n$ is polynomial in their padded length $m$. A labelled list of rich blocks is polynomial evidence for abstract recognition. Check sizes, counts and that no pair occurs twice. Real recognition belongs to $\exists\mathbb R$: guess affine coordinates for distinct points and use triple determinants to decide exactly which points are collinear. A polynomial-size Boolean circuit groups pairs defining the same line, selects its lexicographically first pair, and counts the points on it. Encode Boolean gates by variables constrained to zero or one and determinant tests by a Boolean combination of polynomial sign conditions. Projection to an affine chart is always possible for finitely many projective points.

Enumerate all candidate strings with the specified order and length. There are $2^{O(\sqrt n\log(n+2))}$ of them. Under the respective class inclusion, recognizing each costs $2^{O(m)}$ and adding its acceptance bit costs polynomial time. Thus the total is $2^{o(n)}$. The implication for $c$ uses the polynomial-space upper bound for the [existential theory of the reals](research:real-finite-image) and the inclusion $\mathrm P\subseteq\mathrm E$. The [hardness of recognizing explicit profiles](research:square-root-profile-recognition) supplies no converse: a scalar algorithm need not answer individual recognition queries.

## A limitation on reductions using whole scalar values

Suppose a deterministic decoder decides sparse 3-SAT with $m$ variables and its restrictions by partial assignments. It reads $b(v)$ or $c(v)$ at orders $v\le Cm$. On **every** oracle transcript it has an effective $2^{o(m)}$ time limit and has a known, uniformly computable read bound $q=o(\sqrt m/\log m)$ distinct entries, available within the same time bound. Then sparse 3-SAT already has a deterministic $2^{o(m)}$ algorithm without these reads. The parameter is the number of variables; the sparse formula itself can have $O(m\log m)$ bits. The statement applies separately for each fixed bound on the clause-to-variable ratio.

### Proof

Give all $V=O(m)$ addresses the same finite alphabet of $L=O(\sqrt m\log(m+2))$ bits, large enough for every true entry by the [growth bound](source:b-growth) and $c(v)\le b(v)$. For a restricted formula, its acceptance on a hypothetical table is a linear combination of products of at most $q$ indicators of the form “address $i$ holds nonzero symbol $z$.” Indeed, expand the accepting decision-tree paths. Replace a test for zero by one minus the sum of the other symbol indicators, and use idempotence or incompatibility for repeated reads of an address.

The dimension is at most
$$
D=\sum_{j=0}^{q}\binom Vj(2^L-1)^j=2^{o(m)}.
$$
Evaluate the decoder on all tables with at most $q$ nonzero entries. These $D$ binary answers give a row vector. Its coordinates determine the coefficients in the preceding basis by subset inversion on each assignment to a support. Evaluation on the unknown true table is consequently **one fixed linear functional** of the row, shared by every restriction. Constructing a row costs $D$ clocked simulations.

Branch on one Boolean variable at a time. After each step keep restrictions whose rows form a rational basis of the rows just produced. If one original restriction accepts on the true table then some retained row accepts, since the functional cannot vanish on a spanning set. The retained restrictions are a subset of the actual branches, so no satisfying assignment is introduced. At most $D$ restrictions survive at each of the $m$ levels. At the leaves check truth directly. Exact elimination on the binary matrices has polynomial bit cost in $D$ by the determinant bound. This proves the simulation, allowing arbitrary comparisons and adaptive processing of the values. A lower bound for sparse 3-SAT would obstruct such a decoder; it would not by this argument obstruct fast computation of the scalar.

## Uniformity in a proof-based search

Fix either scalar and a total reference implementation $R$ from its complete counting formula. A single deterministic $2^{o(n)}$ algorithm exists if and only if the following holds. There is **one** true arithmetical $\Pi_1$ sentence $\theta$ such that, for every positive integer $k$, some program with actual running time $O_k(2^{n/k})$ has its partial correctness relative to $R$ proved in $\mathrm{PA}+\theta$. Neither the index of the program nor a proof of its time bound is part of the input.

Indeed, if a single fast program $A$ exists, take $\theta$ to say that no two halting traces of $A$ and $R$ on the same input have different outputs. A finite pair of traces witnesses failure, so this is a true $\Pi_1$ sentence. The same $A$ serves every $k$.

Conversely enumerate all formal proofs of that partial-correctness statement for explicit candidate programs. Start each certified candidate when its proof appears, and dovetail their simulations on the given input. For example, assign the $i$-th simulation a fixed fraction proportional to $2^{-i}$ of the steps, reserving a fixed fraction for proof enumeration. Soundness and totality of $R$ make every returned answer correct. Each particular proof appears after a constant startup cost independent of $n$. The simulation overhead is polynomial with a fixed degree in the number of steps and the input length for every fixed program. For any target exponent, choose $k$ larger than the fixed simulation degree divided by that exponent. The resulting machine therefore has time $2^{o(n)}$. Finiteness of the answer and enumeration of all programs alone give no comparable bound. The equivalence supplies neither a correctness proof for a fast candidate nor the axiom needed to certify it.
