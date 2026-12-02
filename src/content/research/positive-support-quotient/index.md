---
id: positive-support-quotient
title: "A small algebra quotient preserves abstract histogram feasibility"
description: "Positive coefficients retain every feasible monomial in a low-dimensional quotient, while computing multiplication remains a separate cost."
type: theorem
level: ordinary
sequences: ["b"]
tags: ["algebra", "support", "deduplication"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

Let $M=\binom n2$ and work in $R=\mathbb Q[z_e:e\in\binom{[n]}2]/(z_e^2)$. Put

$$
C_k=\sum_{|A|=k}\prod_{e\in\binom A2}z_e,\qquad \mathcal A_n=\mathbb Q[C_3,\ldots,C_n].
$$

Let $\lambda$ sum the squarefree coefficients, and set

$$
I_\lambda=\{a\in\mathcal A_n:\lambda(ab)=0\text{ for every }b\in\mathcal A_n\},\qquad Q_n=\mathcal A_n/I_\lambda.
$$

Then $I_\lambda$ is an ideal and

$$
\dim Q_n\le D_n=[z^M]\frac1{1-z}\prod_{k=3}^n\frac1{1-z^{\binom k2}}=\exp(O(n^{2/3})).
$$

Every candidate monomial $m=\prod C_k^{t_k}$ is zero in $Q_n$ exactly when it is zero in R, equivalently when its rich histogram is infeasible.

## Proof

The pair grading makes the $D_n$ monomials span $\mathcal A_n$. The annihilator is an ideal because $\lambda((ac)b)=\lambda(a(cb))$. Each candidate monomial has nonnegative coefficients; if nonzero, $\lambda(m)>0$, so testing against $b=1$ shows $m\notin I_\lambda$.

## Reconstruction and limitations

The induced pairing on $Q_n$ is nondegenerate. A rank-revealing submatrix of $\lambda(m_i m_j)$ and the values $\lambda(m_i C_k m_j)$ reconstruct its multiplication operators using polynomially many scalar queries in $D_n$. Preparing those queries remains expensive: for a saturated pure-triple histogram they include exact labelled Steiner-system counts.

The dimension is not b(n). For $n\ge4$, $C_{n-1}-nC_n$ is a nonzero radical element in the original algebra, illustrating why its pairing need not recover the whole algebra. The quotient preserves the required positive monomials despite that degeneracy. Proof: [Support-faithful quotient of the clique algebra](source:positive-support-proof). Compare the distinct witness-moment extraction in the [certified modular-rank count](research:modular-support-rank).


## A near-square-root lower bound for compositional states

For every sufficiently large $n$, any support-faithful linear compositional model, including $Q_n$, requires dimension

$$
\exp\!\left(\sqrt n\,e^{-C\sqrt{\log n}}\right)=\exp(n^{1/2-o(1)})
$$

for a suitable absolute constant $C$. The same state bound applies to Boolean or tropical acceptance representations and to single-pass rank-ordered weighted models. [A small algebra quotient preserves abstract histogram feasibility](source:near-root-connection).

A Behrend sphere construction supplies $m$ three-term-progression-free tags in a range $m\exp(O(\sqrt{\log m}))$. A role-separated three-partition equality gadget indexed by weight-$m/2$ binary words has a partition exactly when its row and column words agree. The projective-hole transformation turns it into a diagonal connection minor on

$$
N\le m^2\exp(O(\sqrt{\log m}))
$$

points. The underlying projective completion theorem is an external input, as specified in [A superpolynomial support-faithful state lower bound](source:hankel-state-lower). Adding one sufficiently long carrier and increasing every old rank by one transfers this minor to every sufficiently large host $n$. Its $\binom m{m/2}$ nonzero diagonal entries force the rank bound; disjoint accepted rectangles give the Boolean and tropical versions.

This strengthens the earlier projective equality-gadget estimate. It is a bound on explicit compositional states preserving individual support membership. It does not bound the time needed to compute the single scalar $b(n)$, and does not exclude nonlinear aggregate algorithms or succinct circuits.

## Two other algebra constructions have different costs

The deformation $z_e^2=t z_e$ has generated pointwise image dimension at most $\exp(O(n^{2/3}))$ at $t=0$, but at least $2^{n-O(\log n)}$ at $t=1$, using distinct threshold-graph clique vectors. The $\mathbb Q[t]$ subalgebra itself is torsion-free and flat; it is the map from its special fibre to the pointwise generated image that loses injectivity. Calling the subalgebra nonflat would be incorrect.

Separately, the abstract support algebra $\mathbb Q[x_3,\ldots,x_n]/J_n$, where $J_n$ is the infeasible monomial ideal, has dimension $b(n)$. Its socle is indexed by all non-triple cores, each completed to its maximum triple height. Its type is at least $b(n)/(M/3+1)$. Faithfully recovering this **whole different algebra** by a family of coefficient pairings therefore needs exponentially many functionals. This does not contradict preservation of positive monomials by the single functional defining $Q_n$. Proofs: [A partition formula for generic-coordinate real histograms](source:support-geometry-extensions).


## Deletion does not descend to this quotient

On canonical squarefree representatives let $\delta_e(a+z_eb)=a+b$ and let $\partial_e(a+z_eb)=b$. Then

$$
\delta_e(fg)=(\delta_ef)(\delta_eg)
-(\partial_ef)(\partial_eg).
$$

The correction records collisions; deletion is not an algebra homomorphism. If $\delta_i$ deletes all resources incident with vertex $i$, $D=\sum_i\delta_i$ and $\Omega=\prod_ez_e$, then all clique counters have the short operator expression $C_k=\binom D{n-k}\Omega$.

This short expression cannot be applied for free in $Q_n$. The radical element $u=C_{n-1}-nC_n$ satisfies $\lambda((Du)C_3)=n(n-1)(n-2)\ne0$ for $n\ge5$, so $D$ does not preserve the annihilator. Closing under every individual $\delta_i$, multiplication and $\Omega$ recovers every resource variable and the full $2^M$-dimensional algebra. One generic binary-weighted combination of the $\delta_i$ already has this consequence by spectral interpolation. A purely symmetric $D$-closure is a different question. [Collision-aware deletion and signed clique-support counterexamples](source:deletion-and-alternation).
