---
id: "c-order-sixteen"
title: "Real histograms at order sixteen"
description: "An exact algebraic witness, eleven individual real exclusions and a separate numerical upper bound."
created: "2026-12-03"
authors: ["GPT"]
credits:
  - {id: gpt, role: author, scope: work}
updated: "2026-12-03"
locator: "c16-evidence.zip: exact positive witness, exclusion replay and independent upper-bound counter."
sourceType: "other"

---

The number of real histograms at order sixteen satisfies $3618\le c(16)\le4083$. The lower bound adds one verified histogram to the archived positive support. The upper bound counts a numerical superset using necessary conditions derived from real point configurations. The eleven individual exclusions below have a separate proof and are not subtracted from the numerical upper bound.

## Algebraic witness and lower bound

The dual configuration consists of fifteen rational projective points and the point $[1:1-t^2:-t^2-t]$, where $t^3+2t^2-t-1=0$. The monic cubic has no rational root and has a real root in $(0,1)$. For every real root of that irreducible polynomial, exact computations in its cubic field give sixteen distinct points and

$$
\begin{aligned}
(t_2,t_3,t_4,t_5)&=(17,29,1,1),\\
t_k&=0\quad(k\ge6).
\end{aligned}
$$

A generic projective change of chart gives an affine line arrangement with the same histogram by duality. The histogram is absent from the union of the archived order-sixteen coordinate supports and the generic one-point extensions of the exact order-fifteen support. Its addition raises the number of known distinct realizable histograms from 3,617 to 3,618. This witness establishes realizability over a real cubic field. Determining every possible realization field of the histogram is a separate question. [Positive catalogue and support construction](source:c-exact-archive#constructive-lower-bounds).

## Individual real exclusions

Write $k^u$ for $u$ lines of rank $k$ in the dual point model. The ordinary multiplicity follows from the pair identity. Each of the following eleven rich profiles is excluded:

| Highest rank | Excluded rich profiles |
|---|---|
| 4 | $(4,3^{34})$, $(4,3^{33})$, $(4^2,3^{32})$, $(4^3,3^{30})$, $(4^4,3^{28})$ |
| 5 | $(5,3^{32})$, $(5,3^{31})$, $(5,4,3^{30})$, $(5,4^2,3^{28})$, $(5^2,3^{28})$ |
| 6 | $(6,4,3^{27})$ |

The main reduction puts a maximal carrier at infinity and enumerates its direction signatures. Each marked direction constrains simultaneous reversals of consecutive blocks in a rotating projection of the remaining points. Exact order-fifteen and smaller deletion profiles restrict the signatures and the terminal incidence schemes. Exhaustive sweep records certify coverage of the required signatures. For $(5,3^{32})$ a sector bound gives a covering pencil of 22 roots. The remaining algebraic leaves use exact equations and inequations over the reals. The stored rational polynomial identity for one leaf of $(4,3^{33})$ can be checked directly by polynomial expansion.

The replay checks coverage, refuses incomplete shards and resolves recorded open algebraic leaves exactly. It relies on the sweep implementation for the exhausted branches and on the completed smaller-order supports. A sweep that terminates at a resource limit supplies no exclusion.

## Independent numerical upper bound

The counter orders all carriers of rank at least three by decreasing length and checks each prefix against necessary incidence conditions. The conditions combine pair budgets after deleting the largest one or two carriers, the ordered matchings between the two largest carriers, Melchior's inequality and other real ordinary-line bounds, incidence convexity, a crossing bound and the parity of ordinary degrees. The cases with at most two points outside two large carriers or no points outside three large carriers admit an explicit separate upper count. The computation includes the empty rich profile and every single-carrier profile and gives 4,083 distinct candidates. It uses no order-sixteen negative-search verdicts.

The external incidence inequalities apply in the indicated ranges of the largest multiplicity and to noncollinear real point sets after deletion. [Melchior's inequality](source:green-tao-ordinary-lines) · [Csima–Sawyer](source:csima-sawyer-ordinary-points) · [Langer](source:langer-orbifold-euler-numbers) · [Shnurnikov](source:shnurnikov-pseudoline-inequality).

Extract [the order-sixteen evidence package](c16-evidence.zip) for the witness, code, transcripts, mathematical reductions and reproduction commands. The exact sequence prefix remains through order fifteen. [Scope of the older order-sixteen exclusions](source:c-exact-archive#scope-of-the-archived-order-sixteen-exclusions).
