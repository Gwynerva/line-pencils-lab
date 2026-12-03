---
id: low-energy-core-completion
title: "Exact triangle completion and counting near maximal abstract mass"
description: "Every sufficiently low-energy core has an explicit triangle spectrum, yielding a polynomial count of an entire band of abstract histograms."
type: theorem
level: fundamental
sequences: [b]
tags: [triangle-completion, exact-counting, pair-energy, parity, subclasses]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

A core specifies all rich ranks except three. Write

$$
E=\sum_{k\ge4}\binom{k}{2}t_k,\qquad
M=\binom n2,\qquad e=M-E.
$$

For any sequence of cores, the following assertions hold for all sufficiently large orders along that sequence:

- if $n$ is odd, assume $E=o(n^{3/2})$;
- if $n$ is even, assume $E=o(n^{4/3})$.

Every such core is abstractly feasible. Its complete triangle spectrum is

$$
0\le t_3\le (e-\ell)/3.
$$

The minimum leave $\ell$ below is optimal among all representatives of the numerical core.

### Odd orders

Let $q=(q_1\ge\cdots\ge q_r)$ be the partition of even core ranks. If it is empty, put $\ell=0,4,5$ according as $e\bmod3=0,1,2$.

For nonempty $q$, let $d$ be its Durfee size, $q'$ its conjugate, and define

$$
\delta(q)=\max\left(0,\max_{1\le j\le d}
\left[j-\sum_{i=1}^{j}(q'_i-q_i)\right]\right).
$$

If $q$ is graphical, then $\ell=e\bmod3$. Otherwise put

$$
a=\max\left(\left\lceil\delta(q)/2\right\rceil,q_1-r+1\right),
\qquad \ell=a+((e-a)\bmod3).
$$

### Even orders

Let $S_e=\sum_{k\text{ even}}kt_k$. Then

$$
\ell=\begin{cases}
a+((e-a)\bmod3),&S_e<n,\quad a=(n-S_e)/2,\\
e\bmod3,&S_e\ge n.
\end{cases}
$$

## Why this matters

The hypotheses allow the ranks, number of carriers and incidence mass to grow. They constrain only core pair energy. More importantly, they cover every histogram in a global band defined by its total rich mass, enabling scalar counting without listing profiles.

## Proof

### The unavoidable leave

At odd orders, choose a maximum-cardinality simple graph on the even carrier labels, with degrees bounded by $q$. Its unused degree sum is $2\lceil\delta(q)/2\rceil$. Switching an edge from a saturated label to an unsaturated one balances residual degrees without changing the edge count. The residual points form a complete multipartite free-pair graph. Its minimum terminal-joining cost is exactly the displayed maximum $a$. A nonempty graphical partition also allows the zero-terminal and cost-one branches; together these give $e\bmod3$. With no even carriers the residual graph is Eulerian, whose smallest leaves have sizes $0,4,5$.

At even orders, at least $n-S_e$ vertices have odd residual degree when $S_e<n$, forcing at least $(n-S_e)/2$ leave edges. In the energy range stated, no stronger carrier obstruction survives. These lower bounds hold independently of the chosen representative.

### Representatives with small used-pair degree

Start with two-label atoms for the capacity graph, private even residual atoms and private odd atoms. Protect the even residual atoms that determine the leave. Their number is $O(E^{2/3})=o(n)$.

For both parities with $E=o(n^{4/3})$, reserve every atom touching a carrier of rank greater than $E^{1/4}$. There are $O(E^{3/4})=o(n)$ such atoms. Greedily place the remaining atoms in containers while forbidding repeated labels and repeated carrier pairs. A proposed atom excludes only

$$
O(1+\sqrt E+E^{3/2}/n)=o(n)
$$

containers. A bounded-load restriction leaves a positive fraction available. The resulting used-pair graph has maximum degree $o(n)$. At even orders, an initial placement with one even incidence per selected container realizes the required parity; two reserved incidences provide the residue-one alternative when needed.

For odd orders, the larger range $E=o(n^{3/2})$ uses a different alteration argument. Reserve carriers above rank $\sqrt n$ and the protected residual points. Assign remaining one- or two-label atoms independently to the bulk containers. The expected number of atoms involved in a repeated label or carrier pair is

$$
O(E/n+E/\sqrt n+E^2/n^2)=o(n).
$$

Move marked atoms to separate reserved containers. Exponential-moment load control ensures that the unmarked containers also have used degree $o(n)$. Moving whole atoms preserves even-membership parity and the protected multipartite graph.

Remove a minimum parity leave, then alter it by at most two edges to obtain the required residue modulo three. The remaining free-pair graph has minimum degree $(1-o(1))n$ and is triangle-divisible, so the dense triangle-decomposition theorem applies. Deleting any number of its triangles gives the entire interval. The decomposition input and its conditions are described in [abstract completion classes](research:abstract-completion-classes).

## Exact count of a full mass band

For a full histogram define

$$
D=M-\sum_{k\ge3}kt_k=t_2+W,\qquad
W=\sum_{k\ge4}\frac{k(k-3)}2t_k.
$$

Since $E\le3W$, every histogram with $0\le D\le B$ is covered when $B=o(n^{3/2})$ at odd orders or $B=o(n^{4/3})$ at even orders. For sufficiently large $n$, $M\ge4B$. The exact contribution of a core with $W\le B$ is

$$
\max\left(0,1+\left\lfloor\frac{B-W-\ell}{3}\right\rfloor\right).
$$

Sum this expression over cores by dynamic programming. At odd orders use an energy-refined Barnes--Savage recurrence for the even partition, tracking its mass, largest part, length, deficiency and exact energy. For odd ranks use an unbounded-coin recurrence tracking $W$ and energy modulo three. Prefix counts and first moments for each pair of residues evaluate the floor sum directly. At even orders only even mass and energy are required. The decomposition into an even partition, an odd partition and $t_2$ is unique, so witnesses are never counted.

A conservative bound is $O((B+1)^5)$ integer operations and $O((B+1)^6\operatorname{polylog}(n+B+2))$ bit operations with direct integer arithmetic. These bounds include the scalar combination step. They do not assert that a CRT implementation is present.

## Scope

These are eventual theorems; no numerical onset is supplied. They concern abstract pair-linear incidence structures. They do not establish real realizability, an exact formula for all of b(n), or a lower bound for scalar counting outside the band. At even orders the stated leave formula can fail at energy $\Theta(n^{4/3})$; this obstructs extending that formula, rather than other methods.

## References

The full compression, alteration and parity-preserving arguments and the executable aggregate recurrence are documented in [Energy-controlled triangle completion and aggregate histogram counting](source:low-energy-completion). The dense decomposition input is [Exact graph decompositions at high minimum degree](source:dense-edge-decompositions), Theorem 1.2. [The Barnes–Savage recurrence for graphical partitions](source:graphical-partition-recurrence) supplies the underlying partition bijection; the parity and exact-energy refinements are proved separately.

The explicit finite energy certificate and first-failure threshold are separate results in the [exact low-energy partition count](research:low-energy-euler-band). Other completion regions, which can allow much greater energy under additional structural hypotheses, are recorded in [abstract completion classes](research:abstract-completion-classes).
