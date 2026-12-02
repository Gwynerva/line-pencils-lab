---
id: giant-anchor-uniform-slice
title: "Exact abstract counts with one large block and one other rich rank"
description: "A resolvable design and dense clique completion determine the full uniform-rank slice below the half-order anchor range."
created: "2026-12-02"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [b]
tags: [exact-counting, subclasses, designs]

---

## Statement

Fix an integer $s\ge2$ and $0<\eta<1$. Put n=k+m. For all sufficiently large m satisfying

$$
m\equiv s\pmod{s(s-1)},\qquad
s+1<k\le(1-\eta)\frac{m-1}{s-1},
$$

consider abstract histograms with exactly one rank-k block and all remaining rich blocks of rank s+1. Define

$$
\begin{aligned}
A_0&=km/s,&d&=m-1-k(s-1),\\
e_0&=md/2,&\ell&=d\bmod s,&w&=\binom{s+1}{2}.
\end{aligned}
$$

The possible multiplicities are the full interval $0\le t_{s+1}\le T$, where

$$
T=A_0+\left\lfloor\frac{e_0-m\ell/2}{w}\right\rfloor
-\mathbf1_{\ell=0,\ e_0\not\equiv0\pmod w}.
$$

Thus the slice has T+1 histograms, with ordinary coordinate

$$
t_2=\binom n2-\binom k2-wt_{s+1}.
$$

The onset depends on s and $\eta$ and is not explicitly computed. The displayed congruence and fixed-rank hypotheses are essential to this version. [Uniform-rank completions around one abstract anchor](source:giant-anchor-uniform-slice)

## Why this matters

The anchor may occupy a fraction below $1/s$ of all points, extending exact control beyond near-pencil formulas. The s=2 case is a triangle-packing problem already solved at every order in the [single-anchor triple count](research:single-anchor-triples). Here the same mechanism treats any fixed other rich rank. The near-pencil reduction in the [stable near-pencil count](research:stable-pencil-bands) and the half-order reduction in the [large-block reduction](research:large-block-reduction) cover different regimes.

## Proof

### A universal upper bound

Call a rank-(s+1) block lifted if it meets the anchor. Let A,C count lifted and wholly external blocks. Every lifted block uses s external points. At an external point v, at most k lifted blocks occur, so $A\le A_0$.

Set h=A₀−A and let $u_v$ be k minus the lifted degree at v. The degree of unused external pairs is congruent to $\ell-u_v$ modulo s and is therefore at least that value. Since $\sum_vu_v=sh$, the number $E_H$ of unused external pairs obeys $E_H\ge m\ell/2-sh/2$.

Pair counting gives

$$
w(A+C)=wA_0+e_0-P,\qquad
P=E_H+sh\equiv e_0\pmod w.
$$

Thus $P\ge m\ell/2+sh/2$, proving the floor bound. When $\ell=0$ and $e_0\not\equiv0\pmod w$, one also has $P\ge w$. For h=0, the nonempty unused graph has positive degrees divisible by s and hence at least w edges. If $1\le h<s$, at most h anchor classes are incomplete, so $u_v\le h$, while at least s external points have positive $u_v$. Therefore $E_H\ge(s^2-sh)/2$ and $P\ge s(s+h)/2\ge w$. For $h\ge s$, already $P\ge sh\ge w$. This proves the correction term.

### Attaining the bound

A resolvable $2$-$(m,s,1)$ design exists for every sufficiently large admissible m. It has $(m-1)/(s-1)$ parallel classes. Choose k classes uniformly, attach the blocks of each selected class to its own anchor point, and retain every such block. This gives exactly A₀ lifted blocks. The free external graph G is d-regular, of density at least $\eta$.

For any fixed root set, pairs to another vertex belong to distinct resolution classes except at $O_s(1)$ vertices. Its expected common-neighborhood count has the required density power. Exchanging one selected class changes that count by only $O_s(1)$ per root. Permutation concentration and a union bound therefore permit a simultaneously typical G. The resolvable-design input is [Existence of thickly resolvable block designs](source:thickly-resolvable-designs).

Choose an unused-pair graph H whose edge count is the least value allowed by the upper bound. When $\ell=0$, take H empty if $w\mid e_0$; otherwise use an s-regular graph with $w+(e_0\bmod w)$ edges on a bounded number of vertices. Such a graph embeds in a bounded clique of G.

When $\ell>0$, let e be the least integer at least $m\ell/2$ congruent to e₀ modulo w. Put $Z=(2e-m\ell)/s$, an integer between zero and s. A bounded exceptional graph supplies degree $\ell+s$ at Z vertices and degree $\ell$ at its other vertices. On the remaining even number of vertices, use $\ell$ successive perfect matchings. Their existence follows from the positive-density typical graph's common-neighbor and edge-distribution estimates. Hence H has the required degrees, edge count and bounded maximum degree.

The graph G−H remains typical, every degree is divisible by s, and its edge count is divisible by w. The fixed-clique decomposition theorem therefore partitions it into $K_{s+1}$, attaining T. [Typical clique decompositions in Counting designs](source:keevash-counting-designs) Delete any number of non-anchor rich blocks and replace their pairs by ordinary blocks to obtain every smaller multiplicity, without changing the unique anchor.

## Counting a whole anchor range

For fixed rational $\eta$ and an optional fixed rational lower bound $k\ge\alpha n$, the sum of T+1 over all admissible k is eventually a quasipolynomial of degree at most three. On each of finitely many residue classes, $\ell$, the floor remainder and the correction indicator are fixed. The remaining summand is quadratic in k, and its admissible endpoints are rational linear bounds in n. Sum the first three power sums on each progression. Distinct k cannot collide because the anchor is the unique largest block.

## Limitations

This is a complete abstract slice under the displayed congruence, not a real-plane construction. Removing the congruence or mixing several non-anchor rich ranks needs stronger typed decomposition arguments and separate hypotheses; the separate mixed-rank hypotheses and criteria are stated in the [mixed-rank one-anchor count](research:giant-anchor-mixed-slice), while the [typed-anchor decomposition criterion](research:typed-anchor-decomposition) gives the general dense typed framework. The theorem does not determine all b(n), an effective finite onset, or a complexity lower bound for any unrestricted count.

The downloadable checker compares the s=2 specialization with the independently transcribed Bryant–Khodkar residue table in 88804 cases, for external orders from 6 to 600. It does not establish a finite onset or verify higher-rank existence by computation.
