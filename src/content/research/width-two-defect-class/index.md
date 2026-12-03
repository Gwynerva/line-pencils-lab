---
id: width-two-defect-class
title: "Exact counts for histograms in a three-rank window"
description: "When complementary line defects are at most two and total defect is at least twelve, abstract and real minimum sizes coincide."
type: theorem
level: ordinary
sequences: [b, c]
tags: ["subclasses", "carrier-defects", "clean-realization"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

Let $r\ge6$ rich carriers have lengths $k_i\in\{r-3,r-2,r-1\}$, and define $D=\sum_i(r-1-k_i)$. For every $D\ge12$,

$$
N_b(h)=N_c(h)=\binom r2-\left\lfloor\frac{2D}{3}\right\rfloor.
$$

At fixed $r,D$, the number of such histograms is

$$
\left\lfloor D/2\right\rfloor-\max(0,D-r)+1.
$$

Summing this quantity over $r\ge6$, $12\le D\le2r$ satisfying the displayed minimum at most $n$ counts the whole class on $n$ points. There are $O(n)$ summands.

## Proof

Relative to $r$ generic lines with all double intersections, the total defect obeys $D\le3(\binom r2-G)$, where $G$ is the incidence saving. Hence at least $\binom r2-\lfloor2D/3\rfloor$ points are necessary.

For $D\equiv0\pmod3$, realize triple concurrence nodes of the prescribed carrier defects: defect-two carriers are edges of a simple graph of maximum degree three, defect-one carriers are one-ended ports, and each concurrence vertex has total degree three. The required graph exists once the number of concurrence vertices is at least four. Generic planar joins are clean; a finite classification of the six-edge cores proves the relevant non-collinearity polynomials are nonzero. Thus these real arrangements attain the bound.

For the other residues, omit one ordinary selected carrier intersection, with one generic private point added when needed. Selecting the ports as in the proof keeps that intersection ordinary and gives precisely the required two incident defects. The cases $D=12,13,14$ fit these constructions explicitly. Whole-point deletion preserves cleanliness; generic fill creates no unintended rich line.

Finally, if $a,b,c$ count the three ranks, then $2a+b=D$ and $a+b+c=r$. Counting the possible integers $a$ gives the stated multiplicity. Different $r,D,a$ determine different histograms. Full construction and finite polynomial-identity certificate description: [Exact counts for histograms in a three-rank window](source:width-two-defects). Defects at least three require further mechanisms; this is a complete slice of both sequences.
