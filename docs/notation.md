# Shared mathematical notation

This reference applies to all research and sequence summaries. Define additional symbols locally and keep their meanings consistent across dependencies.

| Symbol | Meaning |
| --- | --- |
| $n$ | Number of distinct real projective lines, or distinct points after projective duality. |
| $t_k$ | Number of intersection points of exact multiplicity k; dually, maximal determined lines containing exactly k points. |
| $h=(t_3,\ldots,t_n)$ | Rich histogram, rather than a labelled incidence structure. |
| $M=\binom n2$ | Full pair budget. |
| $E(h)=\sum_{k\ge3}\binom k2t_k$ | Rich pair energy; ordinary pairs are $t_2=M-E(h)$. |
| $S(h)=\sum_{k\ge3}kt_k$ | Rich incidence mass. |
| $w(h)=\sum_{k\ge3}(k-2)t_k$ | Constraint weight, distinct from S and E. |
| $r=\sum_{k\ge3}t_k$ | Rich carrier count in carrier formulas; define other local uses explicitly. |
| $b(n)$ | Number of abstractly feasible rich histograms. |
| $c(n)$ | Number of rich histograms realizable over the real numbers. |
| $d(n)$ | Number of distinct intersection totals among real histograms. |
| $N_b(h),N_c(h)$ | Minimum point count for the specified abstract or real rich histogram. |
| $p(a)$ | Ordinary integer partition function, with $p(0)=1$. |

A histogram and a witness are different objects. Introduce shared-point carrier skeletons, point-resource graphs and projective duality explicitly. Never silently extend a field condition at a histogram's minimum point count to free padding.

For generating functions, use $b(0)=c(0)=1$; for $n=1,2$, all three counts equal one. Projective configurations may be placed in an affine chart and dualized to arrangements without parallels.
