---
id: quartic-saturation-constraints
title: "Bounded intersection multiplicity prevents quartic saturation"
description: "Real line arrangements with bounded crossing multiplicity stay a fixed proportion below the formal seven-pair bound for quadruple points."
created: "2026-12-02"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [c]
tags: [incidence-bounds, geometric-obstruction, asymptotics]

---

## Statement

For each fixed integer $K\ge4$, there is $\varepsilon_K>0$ such that every sufficiently large arrangement of $m$ distinct real projective lines with intersection multiplicities at most $K$ satisfies

$$
t_4\le\left(\frac17-\varepsilon_K\right)\binom m2.
$$

Here $t_r$ counts intersection points incident with exactly $r$ arrangement lines. The bound concerns arbitrary arrangements with the specified maximum multiplicity; it does not require a four-family grid.

## Why this matters

The formal Melchior bound permits $t_4$ to approach one seventh of the pair budget. Geometric rigidity prevents this when all multiplicities remain bounded. The proof identifies the obstruction: a large defect-free neighborhood forces many lines into one actual pencil.

## Proof

### The defect budget

For a nonpencil arrangement, Euler's formula and the pair identity give

$$
\Delta:=\binom m2-7t_4
=3+\sum_f(k_f-3)+3t_3
+\sum_{r\ge5}\left(\binom r2+r-3\right)t_r,
$$

where $k_f$ is the number of sides of the projective face $f$. In particular $t_2=t_4+O(\Delta+1)$.

Suppose for contradiction that $\Delta=o(m^2)$ along a sequence with fixed $K$. Only $O(\Delta)$ edges border nontriangular faces, since $k\le4(k-3)$ for $k\ge4$. An edge joining two ordinary vertices cannot border triangles on both sides when each of the two remaining lines has another vertex: both triangles would have to close at the same intersection, making both arcs between two vertices edges. Every line has more than two vertices once $m-1>2(K-1)$.

Thus only $O(\Delta)$ triangles have at least two ordinary vertices. Ordinary vertices contribute $4t_2$ face angles, and vertices of multiplicity other than two or four contribute $O_K(\Delta)$ angles. It follows that all but $O_K(\Delta+1)$ faces are triangles with one ordinary vertex and two quadruple vertices.

Merge the four triangles around each good ordinary vertex. This produces a quadrilateral grid whose original arrangement lines form its sides and diagonals. At each good quadruple vertex, side and diagonal directions alternate, and opposite rays of each type remain on the same straight line.

### A large clean grid

Fix a radius $R$. Delete edges whose projective angular length exceeds $1/(100R)$; there are $O_R(m)$ because each arrangement line has total angular length $\pi$. Delete bounded neighborhoods of these edges and of defective faces or vertices. The number of deleted vertices is $O_{K,R}(\Delta+m)=o(m^2)$.

A remaining vertex has a neighborhood in one affine chart. First develop an abstract square grid, allowing possible identifications in the actual arrangement. A frame at a vertex specifies two consecutive side directions $E,N$. Transport along $E$ continues along the opposite side ray at the next vertex; transport along $N$ is defined similarly. Around each good quadrilateral, $EN$ and $NE$ arrive at its opposite vertex with the same frame. The incoming sides determine the outgoing opposite rays, so these operations commute locally, including their inverse directions.

Define $(i,j)$ by the framed walk $E^iN^j$ for $-3N\le i,j\le3N$. Any adjacent interchange of steps needed to compare these walks remains inside the good neighborhood if $R$ is a sufficiently large absolute multiple of $N$. The local commutation therefore constructs a map of the abstract square grid into the quadrilateral complex without initially assuming injectivity or absence of holonomy.

Each developed row, column and diagonal follows one actual straight line. The angular cutoff keeps every relevant walk in the same affine chart. Opposite outgoing rays make each such straight walk strictly monotone in an affine coordinate, so it cannot revisit a point or reverse direction. Denote the carriers by

$$
A_i,\quad B_j,\quad C_{i+j},\quad D_{i-j}.
$$

The common transverse row $B_0$ meets the $A,C,D$ carriers at distinct monotone row positions; at each position their local rays are transverse to $B_0$. This distinguishes the labels within each of those families. The same argument with $A_0$ distinguishes the $B$ labels.

Different families are distinguished at a developed local intersection. For instance $A_i,C_s$ meet at $(i,s-i)$, and $B_j,D_d$ at $(d+j,j)$; all required auxiliary positions lie inside the enlarged square. If $s,d$ have the same parity, $C_s,D_d$ meet at the quadruple vertex $((s+d)/2,(s-d)/2)$. With opposite parity they are the two distinct diagonals at the ordinary center of one merged quadrilateral. This last case cannot be replaced by an integer-index vertex argument.

Only now prove point injectivity in the central square. Two different index pairs have at most one label in common among $i,j,i+j,i-j$, because any two of these integer expressions determine the pair. Coincident developed vertices would therefore put at least seven distinct original carriers through a vertex of multiplicity exactly four. This is impossible. The central $N$-by-$N$ grid is consequently embedded.
### Cubic rigidity in the dual plane

For each adjacent three-by-three index window, the nine dual labels

$$
A_a,A_{a+1},A_{a+2},\quad
B_b,B_{b+1},B_{b+2},\quad
C_{a+b+1},C_{a+b+2},C_{a+b+3}
$$

are a complete intersection of two triples of lines. Use the cyclic pairings $(1,2,0)$ and $(2,0,1)$ between the three $A$ and three $B$ indices. The two line triples have no common component, and their nine intersection labels are distinct. The cubic form of Cayley–Bacharach therefore propagates a cubic through successive windows.

Explicitly choose a cubic through the initial window labels except $C_3$, together with $A_3$. The missing ninth label follows. Windows $(1,0)$ and $(0,1)$ then add $C_4$ and $B_3$. If $A,B$ are known through index $n$ and $C$ through $n+1$, windows $(n-2,1)$, $(n-1,0)$ and $(0,n-1)$ add $C_{n+2},A_{n+1},B_{n+1}$. The remaining central $C$ labels follow by sliding the window along the opposite boundary. Reversing the $B$ order similarly gives a second cubic through the $A,B$ labels and the central $D$ labels.

If a cubic is reducible, every selected collinear triple meets one of its linear components: an irreducible conic contains no three collinear points. There are $\Theta(N^2)$ selected triples and each label occurs in only $O(N)$ of them. Some linear component therefore contains $\Omega(N)$ labels. In the original plane this is a pencil of $\Omega(N)$ arrangement lines, contradicting the fixed multiplicity bound when $N$ is large enough in terms of $K$.

If both cubics are irreducible, their more than nine common $A$ labels force equality by Bézout. A central original quadruple point then corresponds to four distinct collinear points of that irreducible cubic, again impossible.

Choose such a fixed $N$ and the corresponding $R$. The defect budget would leave a clean grid, while cubic rigidity forbids it. Hence no sequence with fixed $K$ can have $\Delta/m^2\to0$, proving the theorem.

## Scope and references

No numerical value of $\varepsilon_K$ or onset is extracted. The argument does not prove a uniform quadratic gap when the maximum multiplicity grows. It also does not determine the full growth constant of c(n).

The full local derivation and the cubic propagation are identified in [Local grid rigidity near the Melchior quadruple-point bound](source:quartic-saturation). The separately quantified four-net architecture in the [four-family defect bound](research:four-net-defect) is a different result: it bounds missing nodes inside a prescribed regular grid.
