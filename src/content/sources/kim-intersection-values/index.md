---
id: kim-intersection-values
title: "Mark Kim's formula for intersection totals"
description: "A preprint derives the exact number of attainable intersection totals for n at least 40, using Langer's and Melchior's inequalities."
created: "2026-12-02"
updated: "2026-12-02"
issued: "2026-12-01"
sourceType: article
url: "https://doi.org/10.5281/zenodo.24716348"
locator: "Theorem 1.1, Lemmas 2.2–3.2, Proposition 4.3 and Corollary 5.1, pp. 1–6"
authors: ["Mark Kim"]
credits: [{"id":"mark-kim","role":"author","scope":"work"}]

---

Mark Kim, *Counting the possible numbers of intersection points of n lines*. Preprint, Zenodo, 1 December 2026, 6 pages. DOI: [10.5281/zenodo.24716348](https://doi.org/10.5281/zenodo.24716348). The [published article](https://zenodo.org/records/24716348) is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The manuscript denotes the Lab's $d(n)$ by $a(n)$. Theorem 1.1 states that, for $n\ge40$,

$$
\begin{aligned}
q&=\lceil\sqrt n\rceil,\qquad e=q^2-n,\\
d(n)&=\binom n2-q(n-q)+\frac{(q-1)q(2q-1)}6\\
&\quad-q+2-e+\mathbf1_{e\ge1}+\mathbf1_{e\ge3}.
\end{aligned}
$$

The proof constructs the attainable bands relative to a largest collinear set, excludes other values using Langer's and Melchior's inequalities, and counts the overlap at the square-root boundary. Lemma 3.2 supplies the stated threshold forty. It does not establish the formula at smaller orders.

Corollary 5.1 is algebraically equivalent to the [closed intersection-count formula](research:intersection-count-formula) on the common range. The Lab's existing threshold thirty-nine is retained. The [integer-arithmetic checker](verify-intersection-formula.py) compares both expressions, the Lab formula, the manuscript's table, and direct enumeration of its finite band union. It also checks large integers near perfect squares; these checks do not replace the geometric proof.
