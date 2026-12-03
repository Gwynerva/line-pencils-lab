---
id: "abstract-pair-deletion"
title: "A complete recurrence for abstract intersection histograms"
description: "Pair deletion gives an exact recurrence for b(n), counting distinct feasible histograms rather than labelled block systems."
created: "2026-12-02"
updated: "2026-12-03"
type: "algorithm"
level: "fundamental"
sequences: ["b"]
tags: ["recurrence", "exact-counting", "graphs"]

---

## Statement

Let $G$ be the graph of unused pairs on $n$ labels. Set $Z_G=1$ when $G$ has no edges. Otherwise choose a fixed edge $e$ and define

$$
Z_G=Z_{G-e}+\sum_{\substack{A\text{ clique in }G\\e\subseteq A,\ |A|\ge3}}y_{|A|}Z_{G-\binom A2},\qquad b(n)=|\operatorname{supp}Z_{K_n}|.
$$

## Correctness

The pair $e$ either belongs to no rich block, or belongs to one unique rich block $A$. Removing all pairs of $A$ gives the second branch. Every branch decreases the edge count, so the recurrence terminates and covers all systems. Taking support removes multiple witnesses for one histogram.

## Method

For implementation, replace polynomial addition by set union and multiplication by $y_k$ by a shift of the $k$th histogram coordinate. Components combine by Minkowski sum. Residual graph isomorphisms preserve the entire support; equal degree sequences alone do not justify merging states.

This is a complete algorithm, with a conservative $2^{O(n^2)}$ bound. Support sets still store histogram codes. The measured symmetry improvement does not prove a smaller worst-case exponent. [pair-deletion derivation](source:b-transfer); the [certified modular-rank count](research:modular-support-rank). A downloadable standard-library small-order check is available in [the downloadable exact checks](source:core-check).


![Canonical pair deletion partitions the possibilities into an ordinary pair or a rich block](pair-deletion.svg)

## A smaller candidate domain

Set $D=\lfloor\sqrt n\rfloor+1$ and $U_n$ to be the nonnegative integer histograms that satisfy $E(h)\le M$ and, for $1\le j\le n-D$,

$$
u_j=\sum_{k\ge D+j}t_k\le\lfloor n/j\rfloor.
$$

Every feasible histogram, including the support of every residual graph on the same $n$ vertices, belongs to $U_n$. To see the large-rank bound, take $u$ blocks of size at least $k=D+j$ and shorten each to size $k$. Their point degrees have sum $uk$ and sum of squares at most $uk+u(u-1)$, since two blocks share at most one point. Cauchy–Schwarz gives $u(k^2-n)\le n(k-1)$ when $u>0$. Since $k^2-n\ge j(k-1)$, the required bound follows. This is the hyperbola constraint in [Kim's growth preprint](source:kim-histogram-growth).

### Size and exact enumeration

Write $A_n=|U_n|$. Its size satisfies

$$
\log A_n=\tfrac12\sqrt n\log n+O(\sqrt n).
$$

For ranks $3$ through $D$, apply the exponential bound on the pair budget using $\alpha=n^{-3/2}$ and weights $w_k=\binom k2$. The number of small parts is at most $e^{\alpha M}\prod_{k=3}^D(1-e^{-\alpha w_k})^{-1}$. Each logarithmic factor is at most $-\log(\alpha w_k)+\alpha w_k$. Summing and applying Stirling's estimate gives $\tfrac12\sqrt n\log n+O(\sqrt n)$.

For larger ranks, put $d_i=u_i-u_{i+1}$, extend all tails with zeros up to $n$, and set $\Lambda_i=\log(1+i^2/n)$ with $\Lambda_0=0$. Weight the inequalities $u_i\le\lfloor n/i\rfloor$ by $\Lambda_i-\Lambda_{i-1}$ in the exponential count. Summing the resulting geometric series over the $d_i$ gives a logarithmic bound of

$$
\begin{aligned}
&\sum_{i=1}^{n}(\Lambda_i-\Lambda_{i-1})\lfloor n/i\rfloor\\
&\qquad+\sum_{i=1}^{n}\log(1+n/i^2).
\end{aligned}
$$

In the first sum, write $\lfloor n/i\rfloor$ as the number of positive integers $a$ with $i\le\lfloor n/a\rfloor$ and telescope. Each sum is at most $\pi\sqrt n$ by comparison with the integral of $\log(1+n/x^2)$ on the positive half-line. Multiplying the small and large part bounds proves the upper estimate. The [established growth of b(n)](source:b-growth) supplies the matching lower estimate because $b(n)\le A_n$.

For an exact count of $U_n$, let $F_k(u,e)$ count large-rank suffixes at ranks $k$ through $n$ using $u$ blocks and pair energy $e$. Start with $F_{n+1}(0,0)=1$. For $k>D$, keep only cells with $u\le\lfloor n/(k-D)\rfloor$ and use

$$
\begin{aligned}
F_k(u,e)&=F_{k+1}(u,e)\\
&\quad+F_k(u-1,e-\tbinom k2).
\end{aligned}
$$

The first term chooses no blocks of rank $k$. The second appends one such block to a suffix within the same cap. Treat out-of-range cells as zero. After processing the large ranks, sum over $u$, incorporate the small ranks with the usual unrestricted weighted partition recurrence, and sum over energies through $M$. The large-rank step uses $O(n^4)$ additions and $O(n^3)$ integer cells across two layers. The small-rank step uses $O(DM)$ additions. Each count has polynomial bit length.

Alternatively, depth-first search assigns multiplicities in decreasing rank order, with the remaining energy and each current tail cap limiting the next coordinate. Every visited prefix extends by zeros and each full candidate has a unique path, giving $A_n\operatorname{poly}(n)$ work. Distinct prefixes of the same length define disjoint jobs. Exact feasibility decisions on their candidates can therefore be summed without cross-job deduplication. The [reference checker](verify-candidate-domain.py) tests the dynamic count, disjoint prefixes and triangle intervals by direct enumeration and exact block placement at small orders.

### Scope of the improvement

This domain counts candidates and supplies bounds for [modular support rank](research:modular-support-rank) and the [support-faithful algebra quotient](research:positive-support-quotient). Computing the feasible part can still use the graph recurrence and its $2^{O(n^2)}$ upper bound.

Even if every histogram with maximum rank at most $K$ were counted in aggregate, the feasible remainder would contain at least $b(n-K-1)$ distinct histograms for $3\le K<n$. Adjoin a disjoint block of size $K+1$ to any witness on $n-K-1$ points and recover its original histogram by subtracting one from $t_{K+1}$. For $K=O(\sqrt n)$ this leaves a remainder with logarithm $\tfrac12\sqrt n\log n+O(\sqrt n)$. The estimate applies to a procedure that visits each remaining histogram. Aggregate scalar counting remains open.

### Aggregating triangle extensions

Fix a non-triple core $h_{\ge4}$ and let $E_{\ge4}$ be its pair energy. If the core is feasible, the admissible triangle multiplicities form an initial interval $[0,T]$ of integers. Deleting any number of triangles preserves feasibility. One can find $T$ by binary search with an exact feasibility predicate and upper bound $\lfloor(M-E_{\ge4})/3\rfloor$. The contribution of the core is $T+1$, obtained with $O(\log(n+2))$ tests even when the interval has quadratic length. Cores are distinct jobs, with one result per core.

For the [affine tiers with a shared budget](research:abstract-completion-classes#a-shared-budget-for-affine-tiers), the triangle multiplicities admitted by the same core also form an initial interval, or the empty set. When rank three is covered, let $j$ be its tier, $T_j$ the number of core blocks in that tier, and $R$ the donor budget left after assigning all other tiers. The certificate amounts to $T_j+t_3\le jR$. Its contribution can be subtracted once per core, or counted in aggregate via the shared-budget formula. The remaining interval uses the same exact endpoint $T$. This aggregates triangle multiplicities within each core. The exponential-scale number of cores and the cost of their feasibility tests remain.

## Exact Boolean bitsets

Use the $A_n$ candidates of the smaller domain to prepare an additive encoding. For every pair of candidates, group their difference by its last nonzero coordinate. Choose integer rank weights $0\le a_k\le A_n^2$ successively, avoiding the at most one forbidden value from each such pair. The resulting additive code $f(h)=\sum a_kt_k$ is injective on the entire candidate set.

Store support as $B_G=\bigvee_h2^{f(h)}$. The same recurrence becomes bitwise OR and left shifts by $a_k$, and $b(n)=\operatorname{popcount}(B_{K_n})$. Every legal child-plus-clique histogram remains in the candidate domain, so shifts preserve injectivity. This avoids computing witness multiplicities while still storing the complete support as bits. The maximum bit position is at most $A_n^2M/3=\exp(O(\sqrt n\log n))$. Enumerating the domain and inspecting candidate pairs to prepare the hash also takes $\exp(O(\sqrt n\log n))$ time. The graph-state exponent remains. For the original pair-budget encoding and its downloadable implementation, see the [additive support-transfer derivation](source:b-hash-transfer).


## Branching diagram

Each branch below reduces the number of available pairs; the rich-block branches range over all cliques containing the chosen pair.

```mermaid
flowchart TD
    accTitle: Exact pair deletion
    accDescr: An available pair is ordinary or belongs to one unique rich block.
    G["$$Z_G$$"] -->|Ordinary pair| O["$$Z_{G-e}$$"]
    G -->|Rich block A containing e| R["$$y_{|A|}Z_{G-\binom{A}{2}}$$"]
```


## Independent recurrences and vertex-type search

Proposition 6.1 of [Kim's growth preprint](source:kim-histogram-growth) gives the same set-union recursion and independently reproduces the values through order nine.

Mark Kim’s complementary complete search first fixes admissible vertex-type distributions, then resolves the remaining pairs around one vertex at a time. Twin reduction and canonical memoisation preserve completability. His theorem and implementation provide an independent route to the finite abstract classifications: [Kim’s exhaustive abstract classifications](source:kim-linear-space-types) and [Kim’s code and data](source:kim-linear-space-code). This is a separate exact implementation, with no claimed polynomial bound for the full sequence.
