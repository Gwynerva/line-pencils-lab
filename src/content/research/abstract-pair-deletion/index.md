---
id: "abstract-pair-deletion"
title: "A complete recurrence for abstract intersection histograms"
description: "Pair deletion gives an exact recurrence for b(n), counting distinct feasible histograms rather than labelled block systems."
created: "2026-12-02"
updated: "2026-12-02"
type: "algorithm"
level: "fundamental"
sequences: ["b"]
tags: ["recurrence", "exact-counting", "graphs"]

---

## Statement

Let $G$ be the graph of unused pairs on $n$ labels. Set $Z_G=1$ when $G$ has no edges. Otherwise choose a fixed edge $e$ and define

$$
Z_G=Z_{G-e}+\sum_{\substack{A\text{ clique in }G\\e\subseteq A,\ |A|\ge3}}y_{|A|}Z_{G-\binom A2},\qquad b(n)=|\operatorname{supp}Z_{K_n}|.
$$

## Correctness

The pair $e$ either belongs to no rich block, or belongs to one unique rich block $A$. Removing all pairs of $A$ gives the second branch. Every branch decreases the edge count, so the recurrence terminates and covers all systems. Taking support removes multiple witnesses for one histogram.

## Method

For implementation, replace polynomial addition by set union and multiplication by $y_k$ by a shift of the $k$th histogram coordinate. Components combine by Minkowski sum. Residual graph isomorphisms preserve the entire support; equal degree sequences alone do not justify merging states.

This is a complete algorithm, with a conservative $2^{O(n^2)}$ bound. Support sets still store histogram codes. The measured symmetry improvement does not prove a smaller worst-case exponent. [pair-deletion derivation](source:b-transfer); the [certified modular-rank count](research:modular-support-rank). A downloadable standard-library small-order check is available in [the downloadable exact checks](source:core-check).


![Canonical pair deletion partitions the possibilities into an ordinary pair or a rich block](pair-deletion.svg)

## Exact Boolean bitsets

Let $D_n$ be the number of pair-budget histogram candidates. For every pair of candidates, group their difference by its last nonzero coordinate. Choose integer rank weights $0\le a_k\le D_n^2$ successively, avoiding the at most one forbidden value from each such pair. The resulting additive code $f(h)=\sum a_kt_k$ is injective on the entire candidate set.

Store support as $B_G=\bigvee_h2^{f(h)}$. The same recurrence becomes bitwise OR and left shifts by $a_k$, and $b(n)=\operatorname{popcount}(B_{K_n})$. Every legal child-plus-clique histogram remains in the candidate domain, so shifts preserve injectivity. This avoids computing witness multiplicities while still storing the complete support as bits. The maximum bit position is at most $D_n^2M/3=\exp(O(n^{2/3}))$ times a polynomial factor; candidate/hash preparation is included in that cost. The graph-state exponent remains. Proof and downloadable implementations: [additive support-transfer derivation](source:b-hash-transfer).


## Branching diagram

Each branch below reduces the number of available pairs; the rich-block branches range over all cliques containing the chosen pair.

```mermaid
flowchart TD
    accTitle: Exact pair deletion
    accDescr: An available pair is ordinary or belongs to one unique rich block.
    G["$$Z_G$$"] -->|Ordinary pair| O["$$Z_{G-e}$$"]
    G -->|Rich block A containing e| R["$$y_{|A|}Z_{G-\binom{A}{2}}$$"]
```


## Independent vertex-type search

Mark Kim’s complementary complete search first fixes admissible vertex-type distributions, then resolves the remaining pairs around one vertex at a time. Twin reduction and canonical memoisation preserve completability. His theorem and implementation provide an independent route to the finite abstract classifications: [Kim’s exhaustive abstract classifications](source:kim-linear-space-types) and [Kim’s code and data](source:kim-linear-space-code). This is a separate exact implementation, with no claimed polynomial bound for the full sequence.
