---
id: kim-linear-space-types
title: "Mark Kim: exhaustive counts of abstract line-size types"
description: "A preprint proves a complete search for finite linear-space types and reports the exact counts 729, 1357 and 2558 on thirteen, fourteen and fifteen points."
created: "2026-12-02"
updated: "2026-12-02"
issued: "2026-11-26"
sourceType: article
url: "https://doi.org/10.5281/zenodo.24567131"
locator: "Theorem 1.1; Proposition 2.6; Theorems 4.2, 5.10 and 6.1; Table 1; Appendix A, pp. 1–18"
authors: ["Mark Kim"]
credits: [{"id":"mark-kim","role":"author","scope":"work"}]

---

Mark Kim, *Line-size types of finite linear spaces: an exhaustive computation up to fifteen points*. Preprint, Zenodo, DOI **10.5281/zenodo.24567131**, 18 pages. The [original PDF](Linear_Space_Types.pdf) is reproduced under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Kim's $\lambda(n)$ is the Lab's $b(n)$: it counts distinct rich histograms of abstract pair-linear systems. Two-point lines are determined by the unused pairs. It does not impose real realizability.

Theorem 1.1 and Table 1 give

$$
b(13)=729,\qquad b(14)=1357,\qquad b(15)=2558.
$$

Proposition 2.6 proves closure under deleting and shrinking blocks. Theorem 4.2 gives necessary conditions on vertex-type distributions, including graphical leave degrees, block-intersection bounds and the independence of each block in the leave. The complete search resolves one vertex at a time; twin reduction and canonical memoisation preserve completability. The proofs of completeness are Theorems 5.10 and 6.1.

These are complete finite classifications. The random constructive phase supplies positive witnesses and reduces work; unresolved candidates still undergo exact search. Different random seeds therefore change the route to an answer, rather than its mathematical definition. The paper reports matching complete runs at order fifteen, but no formal verification of the program.

The published implementation, data, and the Lab's independent checks are described in [Kim’s code and data](source:kim-linear-space-code). For asymptotic bounds beyond this finite classification, use the maintained b(n) summary.
