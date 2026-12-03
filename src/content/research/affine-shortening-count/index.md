---
id: affine-shortening-count
title: "A determinant counts an affine histogram class exactly"
description: "Shortening a compatible affine donor family gives a polynomial-time exact count with the leading abstract entropy and a second asymptotic coefficient of two."
type: theorem
level: ordinary
sequences: [b]
tags: [affine-packages, exact-counting, subclasses, determinants, asymptotics]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

For $n\ge4$, let $q$ be the largest prime not exceeding $\sqrt n$, and set

$$
L=q(q+1),\qquad r=\lfloor q^{1/4}\rfloor,\qquad
 g_k=\left\lfloor\frac{L(r-4)_+}{rk}\right\rfloor
 \quad(3\le k\le q).
$$

There is a pair-linear donor system on $q^2$ points with exactly $g_k$ blocks of each rank $k$. Delete any donors and shorten each retained donor to one block of rank at least three. Padding to $n$ points adds only ordinary blocks. The resulting numerical histogram class is independent of the chosen donor witness.

Put $d=q-2$ and $B_i=\sum_{k=q-i+1}^{q}g_k$. Its exact count is

$$
A(n)=\det_{1\le i,j\le d}\binom{B_i+1}{j-i+1}.
$$

Binomial coefficients outside their usual range are zero, and an empty determinant is one. Set $A(n)=1$ for $n<4$. Preparing binomial coefficients and evaluating the determinant requires $O(q^2)$ arithmetic operations. Moreover,

$$
\log A(n)=\sqrt n\log\sqrt n+2\sqrt n+o(\sqrt n).
$$

This explicit subclass attains the full leading entropy of b(n), with a specified second coefficient. It does not count the complement of the class.

## Proof

### Compatible donors

On each line of the affine plane of order q, choose an independent uniform permutation and use its cycles as disjoint blocks. The expected number of k-cycles is $1/k$. After division by $q/k$, each line contributes a variable in $[0,1]$, and the total mean is $q+1$. For $r>4$, the multiplicative Chernoff bound makes the probability of falling below $g_k$ at most $\exp(-8(q+1)/r^2)$. The union bound is less than $q\exp(-8\sqrt q)<1$. When $r\le4$, all capacities vanish. Delete surplus cycles. Different affine lines share at most one point, proving pair-linearity.

### Counting distinct shortened histograms

For a proposed histogram, write $s_i=\sum_{k=q-i+1}^{q}t_k$. Donor assignment in decreasing requested rank proves that membership is equivalent to

$$
0\le s_1\le\cdots\le s_d,\qquad s_i\le B_i.
$$

These inequalities characterize numerical outputs, so they remove witness multiplicities.

Use lattice paths with steps $(1,0),(1,1)$, starting at $(-B_i-1,i)$ and ending at $(0,j+1)$. Their individual counts are the displayed binomial coefficients. The path-switching cancellation in [Determinants count families of nonintersecting lattice paths](source:gessel-viennot-paths) removes intersecting path families. The ordered endpoints permit only the identity matching in a disjoint family. Every remaining path has exactly one upward step; putting its endpoint at horizontal coordinate $-s_i$ identifies nonintersection with the inequalities above. This proves the determinant formula.

If $D_i$ is the leading i-row determinant, expansion gives

$$
D_0=1,\qquad
D_i=\sum_{j=1}^{i}(-1)^{i-j}
 \binom{B_j+1}{i-j+1}D_{j-1}.
$$

The recurrence and successive exact binomial updates use $O(q^2)$ arithmetic operations. Integer sizes are polynomially bounded in q; arithmetic-operation and bit-operation counts should not be conflated.

### A constant-capacity example

A simpler donor family has $2q$ blocks of every rank $3,\ldots,q$. Number q parallel classes by $a=0,\ldots,q-1$ and split every line of class a into parts of sizes a and q−a; leave the last parallel class whole. The resulting rich capacities are exactly $2q$ at each rank. On $q^2$ points its shortening class has count

$$
C(q)=\frac{1}{2q(q-1)+1}
 \binom{(2q+1)(q-1)}{q-1}.
$$

The suffix constraints become $s_i\le2qi$. Adding a final slack coordinate identifies them with nonnegative paths having steps $+2q$ and $-1$; the cycle lemma gives the displayed Fuss–Catalan number. Its logarithm is $q\log q+(1+\log2)q+o(q)$, below the variable-capacity construction's second coefficient of two. Both constructions and the general suffix criterion belong in the same counting framework. [Affine donor capacities and exact shortening counts](source:affine-shortening)

### Entropy

Every admitted profile has total rich incidence mass at most $qL$. Exponential weighting with $z=e^{-1/q^2}$ gives

$$
A(q^2)\le e^{L/q}
 \prod_{k=3}^{q}(1-e^{-k/q^2})^{-1}.
$$

Stirling's formula bounds its logarithm by $q\log q+2q+O(\log q)$.

For the lower bound, group ranks into windows of width $\lfloor\sqrt q\rfloor$. Assign the donors in each window to ranks of the next lower window. Uniformly $g_k=(1+o(1))q^2/k$. Stars and bars counts independent allocations inside each target window. Their logarithms sum to $q\log q+2q-o(q)$; omitted endpoint windows and replacing each target rank by its neighboring donor rank cost only $o(q)$. The prime-gap theorem in [A prime exists in every sufficiently large short interval](source:bhp-prime-gap) gives $\sqrt n-q=O(n^{0.2625})=o(\sqrt n/\log n)$, transferring both terms to every n.

## Scope and dependencies

The donor system is abstract, not asserted to be realizable by real lines. Recognizing the much larger class of arbitrary affine-line partitions is a different problem. Hardness of that recognition problem does not lower-bound scalar computation of b(n).

The project derivation and precise dependencies are identified in [Affine donor capacities and exact shortening counts](source:affine-shortening). The downloadable `check-shortening-count.py` compares the determinant and its recurrence with an independent prefix-sum dynamic program for all 5,005 nondecreasing boundaries of length at most six and height at most eight. It also checks the Fuss–Catalan specialization for integer parameters 2 through 16. Run it with Python 3; `check-results.json` records its finite scope. It checks the counting identities, not the asymptotic donor-existence proof.

Compare the different stars-and-bars subclass in [abstract completion classes](research:abstract-completion-classes) and the complete recurrence in the [pair-deletion recurrence](research:abstract-pair-deletion).

The adjacent-rank region in the [adjacent-rank affine-plane criterion](research:adjacent-rank-plane-boundary) has a different exact description: any witness reconstructs an affine plane. Its existence condition is retained explicitly and is not supplied by the donor-shortening formula.

Allowing at most two parts per donor yields a different exact image count in the [two-capacity donor count](research:donor-capacity-count). Parts of rank two are local data and become invisible after ordinary-pair completion; the rich-histogram application requires donor ranks at least three.

Independent changes of the donor catalogue can also be counted without multiplying witnesses. The [donor-switching count](research:switching-donor-networks) gives neighboring determinant sums, difference-parameter formulas and a bounded-treewidth cut-table algorithm.

Restrictions on specified changes to these donor models are in the [affine modification bounds](research:affine-donor-modification-limits). Quotient-table constructions have the separate restrictions in the [folded-affine donor bounds](research:folded-affine-donor-barriers).
