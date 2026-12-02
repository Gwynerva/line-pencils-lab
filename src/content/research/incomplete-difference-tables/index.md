---
id: incomplete-difference-tables
title: "Partial transversal tables need more than pair capacity"
description: "Exact permutation and difference tests describe compatible donor tables; explicit capacity-feasible supports cannot be filled, and independent random filling needs macroscopic repair."
created: "2026-12-02"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [b]
tags: [donors, finite-fields, constructions, obstructions]

---

## Statement

On $[q]\times[q]$, a partial parallel class h has support $X_h\subseteq[q]$ and a permutation $\pi_{h,u}$ of the alphabet at each supported column. It supplies q blocks

$$
B_{h,b}=\{(u,\pi_{h,u}(b)):u\in X_h\},\qquad b\in[q].
$$

The entire family is pair-linear exactly when, for every pair of columns u,v, the defined permutations $\pi_{h,v}\pi_{h,u}^{-1}$ disagree pointwise: no two may take the same value at the same argument. Consequently

$$
\#\{h:u,v\in X_h\}\le q\qquad(u\ne v)
$$

is necessary. It is not sufficient, even when the full classes and all permutations remain free to choose. For every integer $q\ge7$, take q−2 full supports and three supports each omitting one part of a balanced three-part partition of the columns. These supports satisfy pair capacity but admit no compatible permutation assignment. [Incomplete transversal tables, filling obstructions and endpoint reserves](source:transversal-donor-tables)

There is a separate obstruction to uncoordinated filling. If pair-capacity-feasible supports have $\Theta(q^3)$ total supported column-pair incidences, independent uniform choices of all the permutations need $\Omega(q^3)$ point–block incidence deletions to become pair-linear, with probability $1-o(1)$. Strict positive capacity slack does not prevent this.

## Proof

### Exact criteria

On two columns, each class supplies a perfect matching of alphabet symbols. Reusing an edge of two such matchings is exactly a repeated physical pair. This proves the pointwise test and capacity bound.

For an additive alphabet G, write $\pi_{h,u}(b)=b+L_h(u)$. The criterion becomes: for u≠v, all defined differences $L_h(v)-L_h(u)$ are distinct. Equivalently, for h≠j the function $u\mapsto L_h(u)-L_j(u)$ is injective on $X_h\cap X_j$. This is an incomplete difference packing, not merely a feasible binary support matrix.

If the alphabet is a prime field and every permutation is affine, the presence of one full affine class makes this exactly the additive model. Normalize its column permutations to the identity. Every transition in another class must disagree everywhere with the identity; its linear coefficient is therefore one. The affine coefficients of that class's column permutations are equal and can be absorbed into its row parameter b.

### Capacity without a filling

Let the partition be $C_1,C_2,C_3$, and put $X_i=[q]\setminus C_i$. Each pair of columns occurs in at most two short supports, so adding q−2 full supports respects capacity. Each short support has size greater than q/2, and any two share at least two columns.

Suppose a filling existed. The full classes and the vertical columns form an affine net of deficiency two. By [Finite nets II: uniqueness and embedding](source:bruck-net-embedding), it extends to an affine plane: the sufficient threshold is q>4. Only two parallel classes remain unused.

Every new block has all its pairs in those two classes, so it is collinear; a noncollinear triangle would need three directions. One short parallel class cannot mix the two unused directions. A used line in one direction forbids at least $|X_i|$ lines in the other, while all q of its blocks must remain disjoint on the support. Mixing would require both direction counts to be at most $q-|X_i|$, contradicting $|X_i|>q/2$.

Thus each of the three short classes uses all q lines of one unused direction, restricted to its support. Two short classes cannot use the same direction because their supports share two columns. Three classes require three directions, but only two remain.

### Independent random filling

For a column pair occurring in m supports, its transition matchings are independent and uniform. Their expected repeated edge excess is

$$
mq-q^2\bigl(1-(1-1/q)^m\bigr).
$$

If $m\ge\delta q$, this is $\Omega_\delta(q^2)$. Changing one matching changes the excess by at most q; bounded differences therefore gives failure probability $\exp(-\Omega_\delta(q))$ for retaining a fixed positive fraction of that excess.

The assumed total support-pair mass gives $\Omega(q^2)$ column pairs with m≥δq. A matching in their column graph selects $\Omega(q)$ disjoint pairs. With high probability their total excess is $\Omega(q^3)$. Deleting one point of one block affects at most one edge copy across these disjoint column pairs, so at least that many incidence deletions are necessary. This concerns independent filling, not the existence of a coordinated filling.

## A fixed affine anchor obstruction with positive slack

Over a prime field, retain every line whose direction lies in a fixed set $A\subseteq\mathbb P^1(\mathbb F_q)$. A noncollinear set of $k\le q$ points determines at least $(k+3)/2$ directions, by Szőnyi's direction bound. Thus an added block with

$$
k+3>2(q+1-|A|)
$$

must lie on one unused line. On every fixed rank window above $2(1-|A|/q)q$, its total added incidence mass is at most $(1-|A|/q+o(1))q^3$. [A new proof of Rédei's theorem on the number of directions](source:prime-plane-directions)

For example, $0.8q+O(1)$ fixed full affine classes and $0.7q+O(1)$ random half-sized supports satisfy pair capacity with asymptotic load 0.975. A filling would demand short incidence mass $0.35q^3$, exceeding the permitted $0.2q^3$. This excludes filling with these specified affine full classes; it does not exclude arbitrary free full tables at that fixed slack.

## Small support catalogues have an incidence ceiling

Suppose t distinct supports $X_i$ have size at least εq and multiplicity $d_i$. Put $w_i=d_i/q$. In a column membership class with at least two columns, pair capacity forces total weight at most one. Since $\sum_iw_i=O_\varepsilon(1)$, if only o(q) columns have unique membership patterns, then

$$
\sum_i d_i|X_i|\le q^2+o(q^2).
$$

Multiplying by the q blocks per class gives incidence mass at most $q^3+o(q^3)$. In particular $2^t=o(q)$ suffices. More generally the same bound follows when the average nearest-neighbor distance tends to zero for

$$
d(u,v)=\sum_iw_i
\left|\mathbf1_{u\in X_i}-\mathbf1_{v\in X_i}\right|.
$$

Indeed, pair capacity gives the weight at u at most $1+d(u,v)$. These are restrictions on support families, not general upper bounds for b(n).

## Constructive significance

A genuine filling with multiple macroscopic support lengths gives a joint donor catalogue for the [finite donor-menu entropy formula](research:finite-donor-menu-entropy). Separate designs of every individual length and a feasible support matrix do not provide this joint object. Independent random permutations do not repair cheaply enough by the [four-cycle incidence-repair criterion](research:incidence-repair-four-cycles).

Endpoint reserves must also be jointly compatible, as quantified in the [compatible donor-reserve criterion](research:right-edge-donor-reserves). The manuscript's positive entropy targets are conditional filling problems; no such universal mixed table is asserted to exist here.

## Completing almost orthogonal long classes

Let $q\ge3$ be a prime power. There is a related exact test on $q(q-1)$ points. Suppose $r$ parallel classes each partition the points into $q$ blocks of size $q-1$, with intersections at most one between different classes. Their intersection matrix is all ones except one missing permutation $P_{ij}$ for each class pair. They extend by $q$ new points to fully orthogonal classes of block size $q$ exactly when

$$
P_{ij}P_{0i}=P_{0j}\qquad\text{for all }i,j.
$$

Indeed, a new point with label a in class zero must have labels $P_{0i}(a)$ in every other class. The displayed cocycle condition is necessary and makes these q points fill every missing intersection. This tests preservation of the specified old class labels.

Even $q$ such classes need not pass the test. On $\mathbb F_q^\times\times\mathbb F_q$ retain the $q-1$ classes $y+tx=b$ with $t\ne-1$. Add a class whose nonzero-labelled block $c$ is the vertical $x=c$ with $(c,c)$ removed, and whose zero block is the diagonal. Ordinary class pairs have identity missing permutations; the exceptional class has missing label $(t+1)c$ in class $t$. Different $t$ give inconsistent compositions, so the extension fails.

In contrast, for classes with a common additive development on $\mathbb F_q\times T$, $|T|=q-1$, and labels $x+f_i(t)$, the missing differences are

$$
\mu_{ij}=-\sum_{t\in T}(f_j(t)-f_i(t)).
$$

The field sum is zero for $q>2$: multiplication by any $\lambda\notin\{0,1\}$ fixes the sum and multiplies it by $\lambda$. Thus the displayed missing-difference formula holds in every such field, including characteristic two. The differences satisfy the cocycle condition. Add the common orbit with $f_i(*)=-\sum_{t\in T}f_i(t)$. Arbitrary functions are allowed, but the common additive action is essential. The proof and explicit nonextendible family are preserved in [Incomplete transversal tables, filling obstructions and endpoint reserves](source:transversal-donor-tables).
