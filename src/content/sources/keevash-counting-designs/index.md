---
id: keevash-counting-designs
title: "Typical clique decompositions in Counting designs"
description: "Sufficient typicality and divisibility conditions guarantee exact decompositions into a fixed clique."
created: "2026-12-02"
updated: "2026-12-03"
sourceType: article
locator: "Theorems 2.1 and 2.2, p. 2 (triangles and counts); Theorem 6.2, section 6, p. 21 (fixed cliques, graph uniformity r=2)."
url: "https://people.maths.ox.ac.uk/keevash/papers/count-designs-final.pdf"
authors: ["Peter Keevash"]

---

Peter Keevash, *Counting designs*. Theorem 6.2 supplies a clique decomposition of a sufficiently large, sufficiently typical divisible hypergraph. The Lab uses its graph case with fixed clique size and a fixed positive density.

The degree and edge-count divisibility conditions, bounded-root typicality, and the theorem's density-dependent tolerance must all hold. The proof in the [fixed-rank quasipolynomial count](research:bounded-rank-abstract-count) constructs these hypotheses while keeping each requested block count exact. A pair budget alone does not permit this application. The triangle-specific input used by [Affine constructions and parity-controlled triangle completions](source:abstract-completion) is Theorem 2.1. The paper is linked rather than reproduced.

## Counting Steiner triple systems

Theorem 2.2 counts labelled Steiner triple systems of admissible order $n\equiv1$ or $3\pmod 6$. Its logarithmic estimate is used in the [abstract full-type count](research:full-incidence-type-count#abstract-block-systems).
