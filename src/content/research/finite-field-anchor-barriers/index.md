---
id: finite-field-anchor-barriers
title: Near-full anchors obstruct alternative finite-field blocks
description: Arbitrary macroscopic masks from Figueroa or fixed semilinear developments cannot add positive resource beside a positive density of almost complete carrier blocks.
created: '2026-12-02'
updated: '2026-12-02'
type: obstruction
level: ordinary
sequences:
- b
tags:
- finite-fields
- donors
- obstructions

---

## Statement

Call a block family linear when two distinct blocks share at most one point. Its resource is the sum of its block sizes, counting each block once.

### Figueroa developments

Let $p\to\infty$ through odd primes, put $q=p^3$, and let $\sigma$ be the $p$-Frobenius on $\operatorname{PG}(2,q)$. A point $P$ is general when $P,P^\sigma,P^{\sigma^2}$ form a triangle; define general lines dually. On the common domain of general points, put

$$
\mu(P)=P^\sigma P^{\sigma^2}.
$$

The map $\mu$ is a bijection from general points to general lines. The two developments are inverse images of lines under $P\mapsto P$ and $P\mapsto\mu(P)$, where the second image is regarded as a point of the dual plane. Thus their carriers are general ordinary lines $L$ and the sets of general $P$ for which $\mu(P)$ passes through a general point $R$. Each development is linear by itself.

Fix $\varepsilon>0$. Any linear family of masks of these carriers, all of size at least $\varepsilon q$, has resource at most

$$
\bigl(1+O_\varepsilon(1/p)\bigr)q^3.
$$

Multiple compatible masks on one carrier are allowed. There is a stronger anchored conclusion: if a positive density of carriers in one development initially carry their full blocks and the total number of deleted incidences is $o(q^3)$, then compatible masks from the other development of size at least $\varepsilon q$ have total resource $o(q^3)$. Deletions are counted separately on different carriers.

### Fixed semilinear families

Fix $d\ge2$ and let $Q=p^d$ with $p\to\infty$ through odd primes. On $\mathbb F_Q^2$, retain at least $\delta Q^2$ distinct ordinary lines $y=a'x+t'$, where $\delta>0$ is fixed, with total deletion $o(Q^3)$. Fix a bounded number of pairs $(b,j)$ with $b\ne0$ and $0<j<d$. The coefficients $b$ may depend on the field. Consider alternative carriers

$$
\{(x,ax+bx^{p^j}+t):x\in\mathbb F_Q\},
\qquad a,t\in\mathbb F_Q.
$$

In any linear family containing the retained old blocks, alternative blocks of size at least $\varepsilon Q$ have total resource $o(Q^3)$. The number of pairs $(b,j)$ and the extension degree remain fixed. [Proofs of finite-field anchor barriers](source:finite-field-anchor-barriers)

## Proof

### Norm layers and the diagonal resource bound

In cyclic coordinates on a general ordinary carrier, write $P=(t,1,0)$ and $u=t^p$. Then $\mu(P)$ has coefficients $(u^{p+1},1,-u)$. The admissible old norm labels are in $\mathbb F_p^\times\setminus\{-1\}$, each with $m_0=p^2+p+1$ points. The dual labels are defined by the conjugate coordinates in the same way.

In the retained general channel, two nonzero distinct roots $u,w$ of $X^{p+1}-vX+s$ satisfy

$$
s=uw(u-w)^{p-1}\ne0,
\qquad \operatorname{Nm}(s/u)=\operatorname{Nm}(w).
$$

Thus the old and dual labels swap. An intersection containing two points of unequal admissible norm has exactly two points. If two retained points have equal norm, the cross-ratio substitution gives exactly $p+1$ roots, all of that norm. For each fixed label these rich intersections form a projective plane of order $p$: every point pair is on exactly one rich intersection.

Each carrier has $m_0$ rich neighbours in a fixed layer, and each point lies on $p+1$ layer lines. There are only $O_\varepsilon(1)$ macroscopic masks on each carrier by its pair budget. Across a rich edge their combined retained size is at most $p+1+O_\varepsilon(1)$, by linearity. Sum over rich edges, then over the $p-2$ admissible labels. Repeated incidences and axial or nongeneral exceptions cost $O_\varepsilon(q^3/p)$. This proves the first resource bound.

### Mixing and the anchored conclusion

The rich-layer intersection graph is $m_0$-regular. Its normalized nontrivial singular value is $O(p^{-1/12})$, uniformly in the admissible label. The proof identifies its two carrier actions with Singer-torus cosets in $\operatorname{PGL}_3(p)$. An alternating product of thirteen tori has a full-rank differential. Bounded-degree fibre counts, using [Uniform finite-field point counts for singular varieties](source:ghorpade-lachaud-point-counts), Proposition 12.1, control the good product distribution; exceptional mass is $O(1/p)$. The representation dimension bound and positivity of the projection product give the stated singular-value estimate.

Mixing makes almost every opposite carrier have a positive fraction of anchored neighbours in each label layer. The exact projective-plane variance identity shows that a positively occupied layer meets almost all of its rich neighbours in many retained points. Compatibility therefore charges a positive deletion cost to each such layer. A removed anchored incidence is charged at most $p+1$ times. The deletion budget $o(q^3)$ pays for only $o(q^3)$ alternative resource; exceptional and lightly occupied layers contribute an arbitrarily small further fraction.

### Semilinear charging

Put $h=p^{\gcd(d,j)}$, and let $U$ be the kernel of the norm from $\mathbb F_Q^\times$ to $\mathbb F_h^\times$. The conflicting old directions form $a+bU$, and their linearized intersections have kernels of size $h$. Nontrivial additive Fourier coefficients of $1_U$ are $o(|U|)$: in relative degree two this follows from the norm-circle fourth moment, and in higher relative degree from the elementary Gauss bound.

Old-line variance and the deletion hypothesis make almost all point-direction flags good. A compatible alternative block has only $O(Q/h)=o(Q)$ good points, because each good point contributes many incidences to the bounded set of potentially conflicting old carriers. Bad flags pay for only $o(Q^3)$ resource. Sum over the bounded number of pairs $(b,j)$.

## Scope

The two-development bound excludes resource $33/32$. The anchored theorem also excludes a three-development package with $7/8$ of the near-full middle carriers and $3/16$ of half-blocks in each adjacent development: each adjacent family must instead have negligible resource. The total nominal resource $17/16$ is therefore unattainable by that package.

These are obstructions to specified constructions, not global bounds for $b(n)$. Arbitrary multi-development masks without a positive-density near-full anchor remain outside the conclusion.
