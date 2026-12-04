---
id: filtered-star-count
title: "Counting abstract histograms by filtered vertex stars and complementary pair masks"
description: "Two exhaustive searches cover every histogram and save an explicit second-order term in the exponent of the bit bound."
sourceType: article
authors: ["GPT"]
credits:
  - {id: gpt, role: author, scope: work}
locator: "Vertex-order filters, complementary-mask search and uniform bound below."
created: "2026-12-04"
updated: "2026-12-04"
---

## Statement

Let $M=\binom n2$, $L=\log_2 n$, and $\gamma=\ln 2+0.000095$. The complete abstract count has a deterministic bit algorithm with time

$$
2^{M-\gamma n^2/L+O(n^2/L^2)}.
$$

Enumerate numerical candidates from the [pair budget](research:abstract-pair-deletion). Include the ordinary pairs as blocks of size two, so each witness partitions the entire edge set. The number of candidates is at most $(M+1)^n$ and their storage costs are absorbed below. Direct search covers bounded $n$.

## Filtering vertex orders

At depth $s$ of the [vertex-star recurrence](research:abstract-pair-deletion#deleting-a-whole-vertex-star), keep the residual graph and the multiplicities used. For a uniformly random ordering of a fixed witness put

$$
\begin{aligned}
P_k&=\binom{n-s}{k}/\binom nk,\\
W_s&=\sum_k\binom k2t_kP_k,\\
Z_s&=\sum_k(k-1)t_k(1-P_k).
\end{aligned}
$$

These are respectively the expected residual edge count and the expected sum of the degrees processed so far. A block contributes all its pairs until its first vertex is processed, then contributes $k-1$ to the accumulated degree. Reject histories above $Z_s+n^{7/4}$. For $s\ge n/(3L)$ also reject graphs whose edge count differs from $W_s$ by more than $3n^{15/8}$.

Every witness has a labelling passing all filters for sufficiently large $n$. Swapping two labels changes the degree sum by at most $2n$, because the blocks through one vertex have $\sum(k-1)=n-1$. Truncate the edge sum at $K=\lfloor n^{1/8}\rfloor$. Its change under a swap is at most $Kn$. After the first $\lceil n/(3L)\rceil$ vertices the probability that any longer block survives is at most $M e^{-K/(3L)}=o(1)$, and their expected surviving weight is at most this same bound. Exposing one position at a time couples two possible choices by a swap. The bounded-differences martingale inequality gives failure probability $2e^{-\Omega(\sqrt n)}$ per depth for both truncated quantities at the displayed tolerances. A union bound proves simultaneous success. The algorithm tries every surviving history in the fixed label order.

The exponent of the number of histories at depth $s$ is at most $(Z_s+n^{7/4})L+O(nL)$. Encode the degree sequence and the partition of each current neighborhood of size $d$ in at most $n^d$ ways. Independently, count the edge masks in the allowed window on $M_s=\binom{n-s}{2}$ pairs and allow $(M+1)^n$ multiplicity vectors. Generating even a rejected next star costs at most $2^{O(nL)}$ per retained state.

For $s<n/(3L)$ the crude path exponent $snL$ suffices. For $s\ge\lfloor\gamma n/L\rfloor$ the residual mask needs at most $M-\gamma n^2/L+O(n^2/L^2)$ bits. For intermediate $s$ set $t=sL/n$. Choose a random rank with probabilities $\binom k2t_k/M$ and write $Y=e^{-tk/L}$, $f(y)=\int_0^1 y^u\,du$. Uniformly in the candidate,

$$
\begin{aligned}
W_s/M_s&=\mathbb E Y+O(1/L),\\
Z_s/(ns)&=\mathbb E f(Y)+O(1/L).
\end{aligned}
$$

Indeed for $k\le L^2$ the product defining $P_k$ has logarithm $-(sk/n)(1+O(1/L))$, with error in the probability $O((sk/n)e^{-sk/(2n)}/L)$. Dividing by $sk/n$ preserves the required bound. For $k>L^2$ both survival probabilities are exponentially small in $L$, and $n/(ks)=O(1/L)$. Finally $M/M_s=1+O(1/L)$ and the degree identity introduces only the factor $(n-1)/n$.

If $|\mathbb EY-1/2|\ge10^{-9}$, the binary entropy bound on the window gives a fixed gap below $M$ for large $n$. Otherwise it suffices to prove $t\mathbb E f(Y)<1/2$ with a fixed margin, since the history exponent then has a fixed gap below $M$.

All pruning thresholds can be rounded outwards. For orders where the union bound for the star filters is inconclusive, use unfiltered pair deletion. The elementary failure estimates tend to zero and are effective: for example one may test the sum of the long-block bound and $4(n+1)\exp(-\sqrt n/8)$ against $1/2$, using interval bounds, and fall back whenever that comparison is inconclusive. The fallback occurs at only finitely many orders.

## Complementary masks

Let $p(x)$ be the fraction of all pairs at ranks $k<xL$, including ordinary pairs. Use the complementary-mask search when $p(x_j)\le m_j$ in every column.

| $x_j$ | .20 | .30 | .40 | .50 | .60 | .70 | .75 | .80 | .85 | .90 | .93 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $m_j$ | .0041 | .0056 | .0078 | .0117 | .0189 | .0347 | .0508 | .0807 | .1460 | .3345 | .6904 |

First list placements of the blocks at $k>4L$, of total energy $G$. Their exponent is at most $(1/2+o(1))G+O(nL)$, from $kL/\binom k2\le1/2+o(1)$. For each placement enumerate a mask $F$ containing precisely the pairs of the ranks $k<.20L$ and of ranks in $[.20L,4L]$ having fewer than $L$ blocks. These rare ranks contribute $O(L^4)$ extra pairs. Enumerating $F$ costs $2^{(H_2(m_1)+o(1))M}$, where $H_2$ is binary entropy. Test the specified multiplicities on $F$ by pair deletion at cost $2^{|F|+o(M)}$, including outgoing clique choices and histogram bookkeeping.

For each remaining rank split its blocks into 2000 prescribed batches differing in size by at most one. Assign 1000 to each side. On each side list partial packings in batch order. At a prefix of $j$ batches, enumerate the free $k$-cliques, rejecting a prefix if its catalogue exceeds the bound below. Compare the two final lists by sorting masks and looking for complements within the unassigned pairs.

To prove the pruning complete, randomly permute the blocks of each rank of a true remaining packing before forming its batches. In a candidate $k$-set, call a position free if its point does not lie on the witness block of any earlier pair. For $u$ free positions there are at most $2^k n^u (4Lk^2)^k$ candidate sets: each dependent point lies in the block of a specified previous pair. The $\binom u2$ free pairs have distinct owner blocks. Sampling without replacement at each rank, independently across ranks, bounds the probability of avoiding these owners by $(1-j/2000+O(2000/L))^{\binom u2}$. Only sets whose pairs are all unassigned need be considered. Markov's inequality with a factor exceeding twice the number of tested side, prefix and rank combinations gives one simultaneous good batch assignment. Thus the logarithm of each allowed catalogue size is bounded by

$$
\begin{gathered}
\max_{0\le u\le k}(uL-b_j u^2/2)+O(L\log L),\\
b_j=-\log_2(1-j/2000).
\end{gathered}
$$

Computable integer thresholds follow directly by summing the preceding finite counting bound over $u$ using the actual minimum sampled fraction at the prefix, then multiplying by the Markov factor. Constructing the catalogue costs $2^{O(L^2)}$ per node. Try all next batches from approved catalogues, so the product of the prefix bounds pays for failed extensions as well.

Dividing the maximum by $\binom{k}{2}$ gives a decreasing rate in $x=k/L$, up to $o(1)$. Its two branches are $2/x-b_j$ for $xb_j\le1$ and $1/(b_jx^2)$ otherwise. Each batch contains a $1/2000$ share up to rounding at each rank. For every tabulated lower endpoint $x$ the first branch applies there. The left Riemann sum for $-\log_2(1-v)$ on $[0,1/2]$ differs from its integral by at most $.0005$. Each side therefore costs at most the following exponent per unit of energy at ranks at least $xL$:

$$
\begin{aligned}
B(x)&=1/x-\beta+.0005+o(1),\\
\beta&=1/(2\ln2)-1/2.
\end{aligned}
$$

Rounding batches affects $O(L)$ ranks and costs $O(L^3)$ in the exponent for the fixed batch count. The catalogue error on $O(M/L^2)$ blocks is $o(M)$. The giant rate $1/2$ is smaller than $B(.93)$. Summation by parts bounds the combined exponent for giant placements, mask enumeration and side lists, divided by $M$, by

$$
\begin{gathered}
H_2(m_1)+B(.93)+S<.999+o(1),\\
S=\sum_{j=2}^{11}m_j(1/x_{j-1}-1/x_j).
\end{gathered}
$$

For the separate check of $F$ it suffices that $1/2+H_2(m_1)+m_1<.55$. The check and the two list constructions are additive costs for each fixed placement and mask. Hence this entire branch saves a fixed fraction of $M$.

## Uniform bound

When one column fails, at least $m_j$ of the energy has $Y\ge z_j=e^{-\gamma x_j}>1/2$. Put $a=\ln2$ and $D(y)=f(1/2)+f'(1/2)(y-1/2)-f(y)$. Concavity gives $D\ge0$, increasing above $1/2$. In the remaining window $|\mathbb EY-1/2|<10^{-9}$ we obtain

$$
\begin{aligned}
t\mathbb E f(Y)&\le\gamma(U-m_jD(z_j)),\\
U&=\frac1{2a}+\frac{1-a}{a^2}10^{-9}.
\end{aligned}
$$

Every tabulated right side is below $1/2-2.9\cdot10^{-8}$. The [exact rational certificate](verify-thresholds.py) checks the margins and the complementary-mask entropy bound by interval arithmetic. Thus every early depth has a fixed exponential saving in at least one of the two counts of states. The late-depth mask bound proves the stated time, including filtering, enumeration and exact deduplication. The exponent still has quadratic leading order.
