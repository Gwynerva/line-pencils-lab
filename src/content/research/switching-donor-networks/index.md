---
id: switching-donor-networks
title: "A cut criterion counts histograms from independent donor switches"
description: "Deterministic cut tables count numerical outputs in polynomial time when the exchange network and rank chain have bounded treewidth."
type: algorithm
level: ordinary
sequences: [b]
tags: [donors, exact-counting, flow, subclasses]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

Work on $N$ labels. Fix ranks $a,\ldots,b$, with $a\ge3$, and a directed multigraph on these ranks. Edge $e$ permits $t_e\in\{0,\ldots,m_e\}$ independent switches. Assume a compatible donor construction realizes **every** switch combination and then permits independent deletion or shortening of its donors. Its suffix capacities are

$$
F_k(t)=c_k+\sum_{e\in\delta^-(k)}t_e-\sum_{e\in\delta^+(k)}t_e.
$$

Thus each actual $F(t)$ is a nonnegative, nonincreasing capacity vector. A numerical rich histogram $h=(h_a,\ldots,h_b)$ is admitted if some combination supplies its suffix demands $H_k=\sum_{j\ge k}h_j$. Put $d_k=H_k-c_k$. Then admission is equivalent to

$$
\max_{X\subseteq\{a,\ldots,b\}}
\left(\sum_{k\in X}d_k-\sum_{e\in\delta^-(X)}m_e\right)=0.
$$

Add the undirected chain of consecutive ranks to the exchange graph. Given a tree decomposition of this union of width $w$, the number of admitted histograms can be computed in $N^{O(w+2^w)}$ arithmetic operations, provided the number of ranks, a supplied bound $U\ge H_a$, all $|c_k|$ and $\sum_e m_e$ are polynomially bounded in $N$. The integer counts have polynomial bit length under these assumptions. This is a count of the stated donor class, not all of $b(N)$. [Independent donor switches and exact histogram counts](source:switching-donor-networks).

## Method

At a bag $B$, store the boundary values $(H_k)_{k\in B}$ and an integer table $f:\{0,1\}^B\to\mathbb Z$. The table is the maximum processed cut contribution for each boundary cut assignment. Each vertex factor $(H_k-c_k)x_k$ and edge factor $-m_e(1-x_u)x_v$ is assigned once to a bag containing its variables. Consecutive-rank factors also enforce $H_k\ge H_{k+1}$.

Introducing a factor adds its values. Forgetting a cut bit maximizes over that bit; different forgotten demand values contribute their multiplicities. At a join, equal boundary demands are identified, cut tables are added and multiplicities multiplied. The empty root accepts exactly the table value zero.

### A two-choice specialization

Suppose $m$ interchangeable units choose between compatible suffix catalogues $A$ and $B$, alongside a fixed catalogue $C$. Write $F(t)=C+mA+t(B-A)$. Let

$$
\mathcal D(D)=\det_{1\le i,j\le b-a+1}
\binom{D_{b-i+1}+1}{j-i+1}.
$$

Then the whole union, without counting assignments, has size

$$
\sum_{t=0}^{m}\mathcal D(F(t))
-\sum_{t=1}^{m}\mathcal D(\min(F(t-1),F(t))).
$$

The minimum is coordinatewise. The static determinant and donor assignment criterion are established in the [affine shortening determinant](research:affine-shortening-count).

### A fixed number of difference parameters

More generally, let $t\in\prod_{i=1}^{d}\{0,\ldots,m_i\}$ and $F_k(t)=c_k+a_k\cdot t$, where each normal $a_k$ belongs to $\{0,\pm e_i,e_i-e_j\}$. Assume every parameter combination is realized by compatible donors. Divide the parameter box into unit cubes and triangulate each cube by ordering the fractional parts of its coordinates. Let $\mathcal T$ contain every nonempty simplex and all its faces, each once; remove coordinates with $m_i=0$. Then

$$
\#\bigcup_t\{h:H_k\le F_k(t)\}
=\sum_{\sigma\in\mathcal T}(-1)^{\dim\sigma}
\mathcal D\!\left(\left[
\min_{v\in\operatorname{vert}\sigma}F_k(v)
\right]_k\right).
$$

For fixed d and polynomially bounded $m_i$, this has polynomially many determinant terms. The restriction on normals is essential: a general rational polytope need not be a subcomplex of this triangulation.

## Correctness

Summing the capacity inequalities over a cut gives necessity. For sufficiency, supply vertices with $d_k<0$ from a new source with capacity $-d_k$ and connect vertices with $d_k>0$ to a sink with capacity $d_k$. The displayed cuts are exactly the conditions allowing all sink demand to be met. Integral augmenting paths produce integral edge switches.

For a fixed demand vector, its processed cut table is determined uniquely. Forgetting and joining therefore count that vector once, even when it has many feasible flows. Each table entry has polynomial magnitude, and there are at most $2^{w+1}$ entries. Boundary demands and tables give the stated state bound. The rank chain must be included: otherwise the monotonicity constraints could connect distant bags.

In the two-choice case, the feasible integer values of $t$ form an interval, because every condition is a linear inequality in one variable. A profile occurring in $\ell$ branches occurs in exactly $\ell-1$ neighboring intersections. Their subtraction leaves one copy.

For the difference-parameter formula, the witness region of one histogram is convex and is a union of whole simplices: integral levels of $t_i$ and $t_i-t_j$ lie on faces of the chosen triangulation. A nonempty region therefore has an integral vertex and Euler characteristic one; an empty region contributes zero. A simplex belongs to the region exactly when all its vertices satisfy the capacity inequalities. Summing this indicator over histograms gives the displayed alternating determinant formula.

## Scope and applications

On a directed chain with special ranks $k_1<\cdots<k_{d+1}$ and $F_{k_i}=c_{k_i}+t_i-t_{i-1}$, set $t_0=t_{d+1}=0$. Its coordinatewise smallest witness is

$$
t_i^*=\max(0,t_{i-1}^*+H_{k_i}-c_{k_i})
\quad(1\le i\le d).
$$

Check $t_i^*\le m_i$, $t_d^*+H_{k_{d+1}}\le c_{k_{d+1}}$ and $H_k\le c_k$ at ordinary ranks. Sweeping the ranks with state $(H_k,t_i^*)$ and suffix sums counts the class in $O((b-a+1)(U+1)(1+\max_i m_i))$ arithmetic operations. A general network need not have such a smallest flow: two alternative paths through a diamond can both satisfy one unit of demand, while their coordinatewise minimum satisfies none. The cut-table algorithm avoids this ambiguity.

Compatible affine switches realize growing networks of fixed treewidth, including nested long-range edges. Their classes can have exponentially many maximal suffix vectors while remaining polynomially countable. The canonical completion construction in [canonical triangle completion](research:canonical-donor-completion) also supplies versions whose final ordinary-pair count is one of $N+10,N+11,N+12$.

Independent switch realizability is a hypothesis. A pure visible transfer network preserves the sum of its suffix capacities; a general two-anchor array need not have that invariant. Hidden-reservoir cut models likewise impose submodular subset bounds that do not characterize every partial array. These are limitations of those representations, not lower bounds for computing the scalar sequence.
