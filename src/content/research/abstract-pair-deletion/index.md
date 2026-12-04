---
id: "abstract-pair-deletion"
title: "A complete recurrence for abstract intersection histograms"
description: "Pair and vertex deletion compute all abstract histograms, with an explicit improvement in the graph-state exponent for vertex deletion."
created: "2026-12-02"
updated: "2026-12-04"
type: "algorithm"
level: "fundamental"
sequences: ["b"]
tags: ["recurrence", "exact-counting", "graphs"]
credits:
  - {id: gpt, role: author, scope: work}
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

Arbitrary pair order gives the direct $2^{O(n^2)}$ graph-state bound. The vertex order below sharpens it. Support sets still store histogram codes. [Pair-deletion derivation](source:b-transfer) · [Independent modular-rank count](research:modular-support-rank) · [Small-order checker](source:core-check).

## Deleting a whole vertex star

[GPT](contributor:gpt) derived the vertex-deletion recurrence and its state bounds.

Let $\mathcal H(G)=\operatorname{supp}Z_G$. Choose the first vertex $v$ in a fixed order and partition its neighborhood into nonempty cliques. For a partition $P$, write $G_P$ for the graph left after deleting $v$ and every edge internal to a part. Write $h(P)_k$ for the number of parts of size $k-1$ when $k\ge3$. Then

$$
\mathcal H(G)=\bigcup_P\bigl(h(P)+\mathcal H(G_P)\bigr).
$$

For an edgeless graph, $\mathcal H(G)=\{0\}$.

A witness groups each neighbor according to its block through $v$. Singletons give ordinary pairs. Conversely, adding $v$ to each part gives valid blocks, and deleting the pairs they use leaves any witness of $G_P$ available for extension. The union counts distinct histograms.

### Uniform time bound for the complete count

For $M=\binom n2$, $L=\log_2 n$ and $\gamma=\ln 2+0.000095$, the complete scalar has deterministic bit complexity at most

$$
2^{M-\gamma n^2/L+O(n^2/L^2)}.
$$

For each candidate include the ordinary pairs. Every witness has a labelling in which both the remaining pair count and the total processed degree stay near their expectations under random labelling. Filtering stars by these two statistics bounds the number of early search histories. For the complementary range of rank distributions, build two lists of partial packings and match complementary pair masks. The [proof and rational threshold certificate](source:filtered-star-count) account for the cost of rejected states as well. The simpler unfiltered algorithm below also has an explicit memory bound.

### Time and memory

After deleting $s$ vertices the number of possible labeled states is at most

$$
\min\!\left\{2^{\binom{n-s}{2}},\ \operatorname{Bell}(n)^s\right\}.
$$

The first bound counts edge sets on the fixed surviving labels. The second counts all paths of length $s$, since a neighborhood has at most $\operatorname{Bell}(n)\le n^n$ partitions. Split the depths at $s_0=\lfloor n/[2(\log_2 n+2)]\rfloor$. For $s<s_0$ the path bound has binary logarithm at most $M-n^2/(\log_2 n+2)+n/2$. For $s\ge s_0$ the graph bound has binary logarithm at most $M-s_0(2n-s_0-1)/2$. The sum over depths, including the cost of each state, gives deterministic bit time and memory at most

$$
2^{M-(1/2-o(1))n^2/\log_2 n}.
$$

For the state cost, there are $2^{O(n\log n)}$ clique partitions to test, including their generation costs. A histogram in any residual support encodes a partition of incidence mass at most $M$, since $k\le\binom k2$ for $k\ge3$. Thus each support has at most $2^{O(n)}$ entries, each of polynomial bit length. Deterministic dictionary work and support unions are absorbed by the same state overhead. The bound also applies to pair deletion ordered to finish every pair through the current vertex before proceeding. A partially processed star is specified by one full clique partition and its stopping position, with at most $n$ such positions.

### A matching scale for the explicit state table

On $m=n-s$ fixed surviving labels, a graph is reachable after deleting the first $s$ labels exactly when its complement has an edge partition into cliques colorable with $s$ colors, with disjoint cliques in each color. Restrict each deleted star to the surviving labels to obtain that partition. Conversely, give each color one deleted vertex and attach it to every clique of its color. Other pairs require only ordinary blocks.

For almost every graph on $m$ labels the requisite clique partition has chromatic index $O(m/\log_2 m)$. Taking $s=\lceil C n/\log_2 n\rceil$ for a sufficiently large constant $C$ therefore yields $2^{M-O(n^2/\log_2 n)}$ distinct labeled states. To see the same lower scale when removing edges outside triangles, reserve two universal surviving vertices and apply the partition theorem to the complement on the other $m-2$ vertices. Those two vertices protect all retained edges from stripping. The future deleted vertices are also universal at their corresponding steps. A maximum-degree pivot may choose any universal vertex, since interchanging two universal vertices preserves the graph. Quotienting by isomorphism loses at most a factor of $n!$. This lower bound concerns explicit graph-state enumeration. [Random-graph clique partitions, Theorem 7](source:guo-patton-warnke-prague).

### Exact checks

The replay compares the full supports of pair and vertex deletion with the archived catalogues through order ten. It also checks the residual-layer characterization independently on three to five surviving labels and up to three deletions. The canonicalized run at order ten uses $461$ vertex-deletion states and $73\,668$ pair-deletion states, each with the same $106$ histograms. These are state counts for the supplied implementation. [Algorithm and replay](source:b-vertex-transfer).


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

This domain counts candidates and supplies bounds for [modular support rank](research:modular-support-rank) and the [support-faithful algebra quotient](research:positive-support-quotient). The [vertex-star recurrence](#deleting-a-whole-vertex-star) computes the feasible part with the graph-state bound above.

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
