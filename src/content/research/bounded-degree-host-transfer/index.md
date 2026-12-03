---
id: "bounded-degree-host-transfer"
title: "Marked incidence laws transfer within each fixed degree of dual geometry"
description: "Any limiting marked incidence law on a dual curve of bounded degree is attainable at every large order without increasing that degree."
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["limits", "carrier-degree", "constructions"]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

Fix an integer $D\ge1$ and $B>0$. Consider real projective configurations of $n$ selected points with $q=\sqrt n$, at most $Bq$ marked carriers, and at most $Bq$ selected points on each marked carrier. The dual labels of the marked carriers lie on a nonzero real algebraic curve of total degree at most $D$. The curve, its real parameters and the marked mask may vary with $n$.

Give carriers and selected points colors from fixed finite sets. Normalize carrier counts and carrier degrees by $q$, and point counts by $q^2$. Record the joint degree vector of each carrier by point color, and the number of incident marked carriers of each color at each selected point. Length-window boundaries must have zero mass under the limiting carrier law.

Every subsequential limit of these marked statistics is attainable by configurations of **exactly $N$ points at every sufficiently large order $N$**. Approximation error tends to zero as $N\to\infty$. Their marked dual labels still lie on a curve of degree at most $D$; a uniform bound depending on $D,B$ replaces $B$ if necessary. The theorem includes repeated carrier colors on distinct incident carriers. It does not prescribe the lengths of unmarked determined lines or transfer an arbitrary unchanged selection mask. [Transfer on dual curves of bounded degree](source:archive-bounded-degree-host-transfer).

## Proof

Remove the bounded number of labels at component intersections and singularities, and selected nodes dual to line components. Their total marked-incidence cost is $o(q^2)$. The collinear-triple theorem of Raz, Sharir and de Zeeuw leaves, after another $o(q^2)$ loss, only three types of selected high node: labels on linear components, labels on one irreducible cubic, or two labels on a conic and one on a line. The estimate permits repeated nonlinear components. The line and cubic exceptions are retained, not discarded.

The external geometric classification is [Polynomials vanishing on Cartesian products: The Elekes–Szabó Theorem revisited](source:raz-sharir-de-zeeuw-collinear-triples), Theorem 6.1. The group charts for cubic and conic pieces are [On sets defining few ordinary lines](source:green-tao-ordinary-lines), Theorem 2.5 and Proposition 7.3.

Dense additive or logarithmic relations decompose into finitely many coefficient boxes at each fixed accuracy. A label shared by a positive fraction of two pieces forces compatible projective parameter charts. Unit equations rule out incompatible multiplicative charts; convex sumset bounds and their parabolic consequence separate the remaining incompatible charts. Compatible pieces therefore have one common coefficient module with a fixed finite coefficient field for the sieve. The progression covers use [Freiman’s theorem in an arbitrary abelian group](source:green-ruzsa-freiman) and [John-type theorems for generalized arithmetic progressions and iterated sumsets](source:tao-vu-john-progressions). Stabilization of the finite scalar catalogue uses the iterated-sumset bound in [Sumsets and the convex hull](source:matolcsi-ruzsa-sumsets), Theorem 1.5; the field quotient and chart compatibility still require the manuscripts’ own arguments. These rank and arithmetic data may depend on the accuracy.

In active module rank at least two, a random finite-field hyperplane preserves the chosen flags and controls row errors by the large sieve. Rank one needs a different argument: first replace the selected mask by a bounded logistic function with the same row marginals to the required accuracy. Approximate it by a finite sum of products of one-label functions. A fourth-moment Chinese remainder estimate then transfers those products; it does not assert concentration for an arbitrary unchanged rank-one mask. Cubic and compact conic pieces use replication of a fixed finite template. Color-degree gluing restores arbitrary selected doubles between independent pieces.

An initial construction can clone components, increasing the degree by an accuracy-dependent amount. To retain $D$, keep the original line and conic components and move each arithmetic module by independent small changes of its group parameters. Every label has a nonzero one-parameter motion. For a mixed triple, one module supplies only one label; its motion avoids the finitely many intersections of the other two labels' secant with its component. Triples on a line component are excluded separately. Incompatible charts within one module produce only $o(q^2)$ remaining false triples by the same uniform chart comparison at the final scale. Cubic components may move projectively while staying cubic.

For a rank-one row of length scale $M$, the fourth-moment estimate is bounded by a constant times

$$
\frac{P}{|\mathcal P|^3}+\frac{1}{|\mathcal P|^2}+\frac{P^8}{M},
$$

where $\mathcal P$ is the admissible prime set of size $\asymp P/\log P$. Two applications of Cauchy–Schwarz remove the arbitrary one-label weights. A shift fixing the row form changes the other label form; distinct-prime contributions have zero complete-period mean, repeated-prime patterns give the first two terms, and incomplete periods give the last. Choosing $P$ as a sufficiently small power of $M$ makes the error vanish. This is the ingredient needed after logistic replacement, rather than a concentration assertion for the original mask.

Sieve errors are summable over scale reductions. A final short interval of primes reaches the target scale, and an $o(N)$ correction fixes the exact point count. Pair linearity bounds the marked flags lost in this correction. [Transfer on dual curves of bounded degree](source:archive-bounded-degree-host-transfer), especially the rank-one estimate and the final argument preserving the original degree.

## Consequences and limits

These hypotheses cover fixed numbers of arbitrary pencils, variable parallel directions, irreducible cubic pieces and their compatible mixtures with conics. Merely transferring each piece separately would not preserve shared carrier labels; the common-module and phase arguments are essential.

At fixed degree and fixed length cutoffs, the corresponding marked-histogram entropy has a limit given by attainable marked laws. The theorem does not show that a fixed degree captures entropy-maximizing witnesses for the whole $c(n)$. It also differs from [low-degree carrier removal](research:carrier-entropy-removal): the degree bound here is imposed on **dual carrier labels**, whereas removal there concerns a curve containing the selected points themselves.
