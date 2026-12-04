---
id: explicit-obstruction-catalogues
title: "Explicit histogram obstruction catalogues require many entries"
description: "Bounded incidence trades, shrinking host configurations and minimal forbidden histograms impose separate lower bounds on explicit representations."
created: "2026-12-01"
updated: "2026-12-04"
type: obstruction
level: ordinary
sequences: [b, c]
tags: [representation-barrier, minimal-obstructions, designs]
credits:
  - {id: gpt, role: author, scope: work}
---

## Statement

Three natural explicit representations have different, substantial size obstructions.

1. For each fixed t, the quotient of abstract pair decompositions by relabelling and Steiner trades of volume at most t has $\exp(\Omega(n^2\log n))$ classes on all sufficiently large $n\equiv1,3\pmod6$. These classes can all have the same rich histogram.
2. A catalogue of individual feasible host histograms, covering every abstract histogram solely by deleting or shortening host blocks, needs $\exp(\Omega(\sqrt n))$ hosts at those orders n.
3. For both abstract and real profiles, there are $\exp(\Omega(\sqrt n))$ infeasible histograms on n points for which every proper carrier-deletion subprofile is feasible. The pair budget alone does not detect them.

The first assertion counts decompositions, the second hosts, and the third forbidden histograms. None is a lower bound for computing b(n) or c(n), or for compressed symbolic descriptions.

### Exact abstract boundary under block deletion

For a feasible vector $u=(t_4,\ldots,t_n)$, let $T(u)$ be its largest feasible number of triples at this order. Abstract deletion gives the entire interval $0,\ldots,T(u)$. Its top is coordinatewise maximal: any additional higher block could be shortened to one triple, contradicting maximality of $T(u)$. Conversely every maximal histogram is a column top. Adding one triple to the top gives a minimal forbidden vector in the full nonnegative lattice. Removing a higher block from this vector is feasible by replacing that block by a triple in a witness for the top. Every minimal forbidden vector having a positive triple coordinate arises this way, by deleting one triple.

Consequently $b(n)=\sum_u(1+T(u))$, and the number of maximal vectors lies between $b(n)/(1+\lfloor\binom n2/3\rfloor)$ and $b(n)$. The forbidden neighbor need not satisfy the pair budget. This argument uses abstract block shortening; it gives no deletion rule for arbitrary real incidences.

## Proof

### Bounded trades preserve too many classes

A Steiner trade replaces e triples by e different triples with identical pair multiplicities. Glue its positive and negative triangles along equally labelled edges. After splitting vertex links, each connected component is a closed triangulated surface with $2e'$ faces and $3e'$ edges. Its Euler characteristic is at most two, so its original vertex labels span at most $e'+2$ points. A nontrivial component therefore supplies a $(j,j-2)$ configuration with $j\le t+2$.

A Steiner triple system with girth greater than t+2 has no such trade. The high-girth counting theorem gives at least $(c_t n)^{n^2/6}$ labelled systems; dividing by n! retains $\exp(\Omega(n^2\log n))$ isomorphism classes. They are isolated under all the permitted trades. Every one has $t_3=n(n-1)/6$ and no other rich block. This is an abstract result: real noncollinear point sets necessarily have an ordinary line.

### Shrinking cannot cover distinct saturated targets

Let $L=\lfloor\sqrt n/3\rfloor$ and take pairwise disjoint blocks of any selected ranks among $6j+1$, $1\le j\le L$. Their total vertex requirement is at most $3L^2+4L<n$ for large n. Their used-pair graph has even degrees, triangle-divisible size, and maximum degree $6L=o(n)$. Its complement is a sufficiently typical dense triangle-divisible graph, so the dense triangle-decomposition theorem completes it.

This produces $2^L$ distinct feasible histograms saturating the pair budget. Deleting a block or shortening it strictly decreases pair energy. A feasible host generating a saturated target by these operations must consequently have exactly that target histogram. One host cannot cover two of them. The decomposition input and its typicality hypotheses are recorded in [Affine constructions and parity-controlled triangle completions](source:abstract-completion).

### Many minimal forbidden carrier lists

Choose the largest m satisfying $8m^2+20m\le n$, set $r=2m+1$ and $L=n-8m^2-12m$. For each $1\le i\le m$, independently choose rank offsets

$$
\{6i,6i+3\}\quad\text{or}\quad\{6i+1,6i+2\},
$$

and append the final offset L. Their sum is $6m^2+9m+L$. Give the r carriers ranks $k_j=r+\lambda_j$. For large m, L exceeds every other offset, and the disjoint four-integer ranges recover the m binary choices from the unordered rank multiset.

For any r carriers of these ranks, counting shared points gives the necessary minimum

$$
N_{\min}=\sum_jk_j-\binom r2=n+1.
$$

Every shared point saves at most one unit per pair of carriers meeting there, proving this lower bound. General-position real carriers with all pair intersections selected, plus private points, attain it. Removing carrier i reduces the minimum to

$$
n+1-(k_i-r+1)=n-\lambda_i\le n-1.
$$

The remaining carriers are therefore realizable on n points after adding free points; the same holds after further carrier deletions. The $2^m$ profiles are infeasible although their pair energy is only $O(n^{3/2})$. In the abstract setting feasibility is closed under block deletion, so the corresponding forbidden monomial ideal needs at least this many minimal generators. Real feasibility has no such general deletion closure: the explicit minimal forbidden family is valid, but that ideal interpretation is not asserted for c(n).

The project derivations and the external high-girth theorem are identified in [High-girth systems and explicit profile obstructions](source:explicit-obstruction-catalogues). Allowing global trades, splitting blocks, parametric hosts or implicit generators changes the representation and is outside these bounds.

## Maximal profiles inside the two-palette class

Here the two-palette class is the array class counted by $A_K(N)$ in the [two-anchor entropy reduction](research:two-anchor-entropy-reduction), with palette size $M=\lfloor K\sqrt N\rfloor$.

Fix $K\ge2$. For large primes $p$, choose $N=\lceil p^2/K^2\rceil$, $M=p$ and $m=N-2p-1$. Put $\ell=\lfloor m/p\rfloor$, $D=\ell-3$ and $w=\lceil4\sqrt{p\log p}\rceil$. First-row heights lie in $\ell\pm D$ and sum to $m$; independent affine permutations keep the other rows in $\ell\pm w$. Every resulting profile has weighted height mass $pm$, the universal upper bound inside $A_K$. It is therefore maximal in suffix order throughout $A_K$.

For tail coordinates $v_r=h_{\ell+r}$ with $|r|>w$, the exact projection conditions are $v=\sum_rv_r\le p$ and

$$
\left|s-\sum_r rv_r\right|\le w(p-v),\qquad s=m-p\ell.
$$

The Laurent product $\prod_r(1-UY^r)^{-1}$ gives a polynomial-time coefficient computation, and projection fibres have size $\exp(o(p))$. With $\alpha=2/K^2$, the logarithm of the number of maximal profiles is

$$
p\bigl((1+\alpha)\log(1+\alpha)-\alpha\log\alpha\bigr)+o(p).
$$

A union of principal shortening ideals covering this class consequently needs exponentially many generators. This is a barrier for that representation inside $A_K$, not a lower bound against scalar formulas or arbitrary circuits. Full-row affine permutation histograms still number only $\exp(O(p))$, and their free shortening does not recover the full leading coefficient. [Exact counts and obstructions in two-anchor affine models](source:two-anchor-affine-models)
