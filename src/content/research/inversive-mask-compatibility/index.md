---
id: inversive-mask-compatibility
title: "Compatibility and resource bounds for lines and inverted lines"
description: "An exact four-incidence test describes arbitrary line–circle masks; projective masks and complete line directions satisfy a sharp asymptotic incidence ceiling."
created: "2026-12-02"
updated: "2026-12-02"
type: obstruction
level: ordinary
sequences: [b]
tags: [donors, finite-fields, pair-energy, subclasses]

---

## Statement

Let $K=\mathbb F_{p^2}$ for odd primes p, let $G=K^\times$, and choose $\theta\in K\setminus\mathbb F_p$. Put $S=\theta+\mathbb F_p$. Consider affine lines not through zero and their images under $J(w)=1/w$, with zero omitted. Each system separately is pair-linear. Initially choose one arbitrary mask on each carrier.

At a physical point w, every nonradial tangent direction has a unique representative h for which $\alpha=w/h\in S$. Write $A(\alpha,w)$ and $B(\alpha,w)$ for the two mask-incidence indicators. The mixed family is pair-linear exactly when, for distinct $\alpha,\beta\in S$ and every $h\in G$,

$$
A(\alpha,h\alpha)A(\beta,h\beta)
B(\beta,h\alpha)B(\alpha,h\beta)=0.
$$

This criterion has two useful resource consequences as $p\to\infty$.

1. If both indicators are invariant under multiplying w by any element of $\mathbb F_p^\times$, their total incidence mass is at most $(1+o(1))p^3$. Their complexity may grow with p.
2. Retain every line in any chosen set of directions, with direction fraction $a_p$. On each inverted carrier now allow any number of pair-linear masks. For fixed $\varepsilon>0$, masks of size at least $\varepsilon p$ have total incidence mass at most $(1-a_p)p^3+o_\varepsilon(p^3)$. Including the retained lines gives at most $p^3+o_\varepsilon(p^3)$.

These are bounds for the stated donor models, not upper bounds for the full sequence b(n). [Exact compatibility of line masks and inverted line masks](source:inversive-masks)

## Proof

### The exact conflict test

A nonradial pair is uniquely $w=h\alpha,z=h\beta$ with $\alpha,\beta\in S$. Its straight carrier has direction h. The inverted carrier through the same points has tangent labels $\beta$ at w and $\alpha$ at z, since its tangent at w is proportional to $hw/z$. Thus the displayed product identifies precisely a repeated physical pair. Radial pairs belong to neither carrier family under consideration.

### Masks invariant under scalar multiplication

There are $|S||G|=(1+o(1))p^3$ possible tangent contacts. A fixed positive excess of the sum of A and B therefore makes $H=\{A=B=1\}$ positively dense. Pass to the cyclic quotient $C=G/\mathbb F_p^\times$, of order $p+1$. The elements of S represent every class except one, so H descends to a dense subset of $C^2$.

The finite multidimensional Szemerédi theorem supplies a nontrivial square $(u,x),(u+d,x),(u,x+d),(u+d,x+d)$. One may restrict to a sufficiently large fixed integer box and then embed it into the cyclic group, avoiding wraparound. Lift its two labels to $\alpha,\beta\in S$ and choose representatives w,z with $w/z=\alpha/\beta$. Scalar invariance preserves all four incidences, contradicting the conflict test. [Hypergraph regularity and the multidimensional Szemerédi theorem](source:gowers-multidimensional-szemeredi)

### Complete directions and arbitrary large circle masks

Write a nondegenerate inverted carrier as $c(1+t)$, where $c\in K^\times$ and $t\bar t=1$. The direction code of a chord joining parameters t,u is $-(c/\bar c)tu$. Let $F_c$ be the resulting forbidden product set from the retained directions.

For an admissible circle mask X, the parameters $t\in X$ with $t^2\in F_c$ contain no nontrivial three-term progression in the cyclic group of order $p+1$: its endpoints would have forbidden product. The same finite density theorem gives only $o(p)$ such parameters, uniformly in the mask and forbidden set.

A carrier supports $O_\varepsilon(1)$ masks of size at least $\varepsilon p$ by its pair budget. Because their intersections have size at most one, their total length exceeds the size of their union by only $O_\varepsilon(1)$. Their combined length is consequently at most the number of t with $t^2\notin F_c$, plus $o_\varepsilon(p)$.

As c varies, $c/\bar c$ runs uniformly through the circle group. Every fixed diagonal parameter is forbidden on exactly fraction $a_p$ of the carriers. Summing proves the claimed ceiling. The exceptional carriers through zero contribute only $O_\varepsilon(p^2)$ incidences.

## Limits and remaining question

The incidence coefficient one is attainable. Fix one square class of center codes $-c/\bar c$ in the circle group, and split each of those circles into its two parameter cosets of the square subgroup. Every chord within a part has the chosen code sign, because its parameter product is a square. Retain all ordinary line directions with the opposite code sign. The two geometries remain pair-linear, each contributes $(1/2+o(1))p^3$ incidences, and their sum is $(1+o(1))p^3$. Exceptional origin carriers affect only lower-order terms. This supplies a sharp positive model, not an entropy gain above the affine incidence budget. [Exact compatibility of line masks and inverted line masks](source:inversive-masks)

Arbitrary masks on both geometries need not be invariant under scalar multiplication, and individual line intercepts need not form complete directions. Neither resource proof covers this general case. A dense relative square in the full incidence space would obstruct a positive excess, but no such general density theorem is asserted here. The exact four-factor test remains valid and is stronger than merely forbidding a square inside H.
