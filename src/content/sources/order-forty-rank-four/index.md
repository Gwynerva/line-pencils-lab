---
id: "order-forty-rank-four"
title: "Rank-four histogram certificates on forty points"
description: "Four saturated design certificates, low-quartet constructions, and a complete restricted histogram count."
created: "2026-12-03"
authors: ["GPT"]
credits:
  - {id: gpt, role: author, scope: work}
updated: "2026-12-03"
sourceType: "other"
locator: "The pair checker, the four saturated deficits, and the low- and high-quartet endpoint proofs below."

---

The [rank-four table](research:bounded-rank-abstract-count#a-complete-rank-four-count-at-order-forty) counts profiles with no rich rank above four. To check the explicit packings, download the Python scripts and both JSON files into one directory and run `python -B abstract-lowrank40.py`. The checker reconstructs witnesses for all ten small-quartet maxima, checks the four missing saturated designs directly on all 780 pairs, and checks the local upper-end fillings. It uses only the Python standard library. The published existence results cited below supply the other saturated designs and the incomplete transversal host. File origins and rights are recorded in [the manifest](PROVENANCE.json).

## Saturated profiles and small quartet counts

Write $x=t_4$. The pair budget gives $t_3\le260-2x$ and $x\le130$. For $10\le x\le126$, equality is attained by the [published saturated spectrum](source:colbourn-rosa-stinson-mixed-designs), supplemented by four constructions. At deficit $5$ in the number of quartets, the checker starts from the lines of $\mathrm{PG}(3,3)$ and relabels three planes to expose five quartets meeting pairwise in ten distinct points. This changes neither the pair coverage of each plane nor its common lines with the other planes. Identify the ten points with edges of $K_5$. Replacing the five stars with the ten cycles of length three preserves every pair of incident edges. Three disjoint copies of this block trade give the deficit $15$ witness. The deficit $8$ construction uses a group transversal array with two holes of size two and fills both holes with truncated affine planes of order three. The deficit $9$ certificate supplies a direct replacement of nine quartets by eighteen triples on the same pair set.

For $0\le x\le9$, at least $40-4x$ points are outside all quartets. Each has odd ordinary-pair degree, because triples use two pairs at a point and the total degree is 39. Hence $t_2\ge20-2x$, giving $t_3\le\lfloor(760-4x)/3\rfloor$. For equality, the checker starts with a triple decomposition of the between-group pairs for group sizes $12,12,12,4$. In each large group the available fillings with zero, one, two or three quartets have respectively $20,18,17,16$ triples. The small group takes a triple or a quartet. Writing $x=3q+r$ with $0\le r\le2$, fill $q$ large groups with three quartets and put the remainder in the small group when $r=1$ or another large group when $r=2$. The resulting pair packings attain the bound.

## The upper end

If $t_2=0$, the graph of pairs used by triples has degrees divisible by six, by the congruence at each vertex modulo three. For $x=127,128,129$ saturation would require respectively six, four or two triples. In each case that graph would have at most six non-isolated vertices, too few for the required positive degree of at least six. A single quartet shortened to a triple achieves the bound for $x=129$. For $x=130$, the lines of $\mathrm{PG}(3,3)$ suffice.

To exclude five triples at $x=127$, the ordinary-pair graph must have exactly three edges. At each point let $a$ be its number of triples and $d$ its degree in this ordinary graph. Then $a\equiv d\pmod3$. On vertices of ordinary degree $1,2,3$, the least possible triple incidences are $1,2,0$. Away from those vertices a positive incidence is at least three. In each of the five graphs on three edges these conditions and the total $\sum a=15$ allow at most nine active vertices. Increasing an incidence beyond the listed minimum at an ordinary vertex, or using at least six triple incidences at another vertex, would require degree at least nine in the union of ordinary and triple pairs. Thus the active vertices outside the ordinary graph have exactly three triple incidences each. In the star case there are four such vertices, and otherwise three. Their respectively twelve or nine incidences across five triples use at least nine or four internal pairs by convexity. Only six or three such pairs exist.

For the witnesses at $x=127,128$, take the four projective planes through a common quartet in $\mathrm{PG}(3,3)$. Their internal lines cover pairs within each group of nine exterior points and all pairs meeting the common quartet. The [incomplete transversal design](source:incomplete-orthogonal-latin-pairs) covers the cross-group pairs apart from a hole of size two in each group. This leaves 126 quartets before filling the hole. The checker verifies two fillings with respectively a quartet and four triples, and two quartets and three triples. Any smaller triple count at any fixed $x$ follows by deleting triples and assigning their pairs to ordinary blocks.
