---
id: "finite-template-palette-lift"
title: "Every finite real incidence template has an exactly countable lifted class"
description: "Common algebraic palettes preserve mixed high-arity nodes and give a Gaussian-coefficient histogram formula."
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["exact-counting", "constructions", "fields"]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

Fix finitely many real dual labels and a nonempty finite list of their genuine secants, with complete flags on each. There is a lifted family in which every selected secant has quadratically many descendants of the same marked arity, and the same expanded labels serve every secant type.

Private extensions of this lift form a class of full real histograms with exact finite coefficient formulas on every order, maximum rank $O(\sqrt n)$ and logarithmic size $\Omega(\sqrt n)$. Mixed nodes of any fixed arity are permitted. [Every finite real incidence template has an exactly countable lifted class](source:archive-finite-template-palette-lift).

## Exact counting formula

Let $T$ be the number of selected secants, $d$ the number of labels, and $h$ the degree of an algebraic witness field. Fix the integer $C$ required by the coefficient-box construction below. For $M\ge1$, put

$$
\begin{aligned}
L&=(2M+1)^h,\\
Q&=(2CM+1)^h,\\
N_0&=TL^2.
\end{aligned}
$$

If the marked arities are $r_1,\ldots,r_T$, put $S_0=L^2\sum_j r_j$. Choose distinct positive integers $b_i>T$ and an integer $b_*>1+\max_i b_i$. Each of the $Q$ descendants of label $i$ receives a final rank in $[b_iL,(b_i+1)L-1]$. A separate marker line has rank $b_*L$. Define

$$
B(M)=N_0-S_0+QL\sum_{i=1}^{d}b_i+b_*L.
$$

Writing the Gaussian binomial as $\left[\begin{smallmatrix}a\\b\end{smallmatrix}\right]_z$, the exact number of full histograms in this class is

$$
\sum_{M\ge1}[z^{\,n-B(M)}]\,
\frac{1}{1-z}
\left[\begin{matrix}Q+L-1\\L-1\end{matrix}\right]_z^{d}.
$$

A negative coefficient index contributes zero. Only finitely many scales contribute. The class may be empty at small orders; the exponential lower bound holds for every sufficiently large order.

## Proof

Real closed field transfer gives an algebraic witness of the finite template. Over its fixed number field, perturb each label vertically by a coefficient-box palette. Perturb each secant's slope and intercept by two box parameters. Every original flag is preserved; sufficiently small perturbations exclude every undeclared flag.

Choose coordinates with distinct label abscissae and write each selected secant as $y=u_jx+v_j$. A common denominator $D$ and a coefficient-box constant $C$ ensure $(Dx_i)B_M+B_M\subset B_{CM}$. Perturb a secant to slope $u_j+\delta Dr$ and intercept $v_j+\delta s$, for $r,s\in B_M$. Its incident label uses parameter $Dx_i r+s$. A sufficiently small $\delta=\epsilon/(M+1)$ preserves all declared flags and excludes all undeclared flags.

Each secant supplies an $L\times L$ point rectangle. Every physical line meets each rectangle in at most $L$ points, so all background ranks are at most $TL$. The chosen windows lie above that bound. Generic private points raise the marked ranks without changing any other rank of at least three. Their cost is the sum of the target ranks minus $S_0$. The marker recovers $M$ and the disjoint windows recover the palette multisets. Each multiset has $Q$ deviations in $\{0,\ldots,L-1\}$, giving the Gaussian coefficient above. Free points account for $(1-z)^{-1}$; double lines follow from the pair budget. Taking $M$ a sufficiently small fixed multiple of $n^{1/(2h)}$ leaves a fixed positive fraction of the resource for all deviations and yields $\exp(\Omega(\sqrt n))$ distinct profiles. [Every finite real incidence template has an exactly countable lifted class](source:archive-finite-template-palette-lift).

## Scope

The constants depend on the complete fixed template. Palette expansion and private lifting may consume a positive fraction of the resource. Even a symmetric triple palette has the sharp $3/4$ additive density loss. The construction is an exact subclass formula, not a transfer of arbitrary near-optimal entropy.

## Nearly equal descendant degrees

For a fixed algebraic template over a degree-$d$ number field, another common-vector lift supplies $(\rho+o(1))R^d$ children per label and $(\tau+o(1))R^{2d}$ children per selected node. Every node–label descendant degree has mean absolute deviation at most $(\eta+o(1))(\tau/\rho)R^d$ from the common target, for constants depending on the seed and $\eta$.

Sphere projection marginals, continuous density approximation and ideal-lattice fiber concentration produce the uniformity. However exact normalized-profile preservation would require $\tau=\rho^2$. A triple forces $\tau\le3\rho^2/4$; unbounded node arity forces $\tau/\rho^2=O(1/r)$, and constant masks of totally real Cartesian boxes have loss at least $(3/4)^d$. These restrict this additive construction, not cyclic or other geometric replication. The proof uses common linear parameter maps, sphere-projection marginals, lattice fiber counts and independent masks. The high-arity obstruction uses [Extremal problems in discrete geometry](source:szemeredi-trotter-incidences). [Finite algebraic templates can be replicated with nearly equal row degrees](source:archive-algebraic-seed-uniformization).

The attached [finite checker](verify-template-count.py) compares Gaussian-coefficient counts with direct multiset enumeration. It verifies the combinatorial counting identity, not a classification of all real configurations.
