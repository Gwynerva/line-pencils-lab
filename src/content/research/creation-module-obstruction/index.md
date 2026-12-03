---
id: creation-module-obstruction
title: "Incidence creation operators have unbounded homological obstructions"
description: "Adding rich lines through ordinary pairs gives injective operators individually, but no regular sequence of two positive creation operators exists."
type: obstruction
level: ordinary
sequences: [b, c]
tags: ["creation-operators", "koszul-homology", "real-geometry"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

Let $M$ be the span, inside $\mathbb Q[t,X_3,X_4,\ldots]$, of monomials $t^NX^h$ whose histogram has a noncollinear real representative on $N$ points. Generic insertion on an ordinary pair makes it a module over $B=\mathbb Q[u_3,u_4,\ldots]$, where $u_i=t^{i-2}X_i$.

Every nonzero creation polynomial acts injectively on $M$. After quotienting by any nonzero $v\in B_+$, every positive creation polynomial is a zero divisor. Thus no regular sequence from $B_+$ has length two.

For any $m\ge2$ distinct creation generators, their Koszul homology on $M$ is nonzero in degree $m-1$, in infinitely many point degrees. A universally bounded homological correction length cannot follow from acyclicity of these operators.

## Proof

For sufficiently large $n$ with $3\nmid n$, a closed cyclic cubic coset has

$$
T=\frac{n^2-3n+2}{6}
$$

triple lines. The monomial $z=t^{n-1}X_3^{T-1}$ is not in $M$: such a profile on $n-1$ points would have just three ordinary lines, contradicting the Kelly–Moser lower bound. But $u_i z\in M$ for every $i\ge3$, by promoting one triple of the coset to rank $i$ with private points. Therefore $B_+z\subset M$.

The class of $vz$ in $M/vM$ is nonzero, since cancellation in the ambient domain would otherwise put $z$ in $M$. Every $w\in B_+$ kills it modulo $vM$. This proves the regular-sequence assertion.

For selected generators $u_{i_1},\ldots,u_{i_m}$, form the alternating Koszul element with coefficients $u_{i_j}z$ in degree $m-1$. Its boundary vanishes by commuting products. If it were a boundary, coefficient comparison in the unique incoming top differential would give $u_{i_j}a=u_{i_j}z$ for some $a\in M$, again forcing $a=z$. Thus the class is nonzero. The source supplies all signs and grading conventions. [Homological obstructions for incidence creation operators](source:creation-holes).

This obstructs a free or regular partition-module justification. It does not imply a negative scalar Hilbert numerator, large negative residual entropy, or failure of the [signed-partition ratio criterion](research:signed-partition-smoothing).
