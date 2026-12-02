---
id: balanced-core-completion
title: "Balanced cores and the gap between abstract and real triangle completion"
description: "A binary-layer construction gives complete abstract spectra, while a bounded-rank cubic inverse forces a growing real deficit."
created: "2026-11-30"
updated: "2026-12-02"
sourceType: article
locator: "balanced-core-triple-completion-obstruction.md, sections 1–8; balanced-core-completion-independent-review.md; pure-triple-inverse-independent-review.md, bounded-rank extension."

---

The project manuscripts are in `2026-11-30/evening/`. The core has one fixed rank $h\ge4$, with $n=h(2^d-1)$ and $t_h=n/h$. The abstract construction uses binary triples of layer labels and the equation $x+y+z=0$ in $\mathbb Z/h\mathbb Z$. The real obstruction concerns every representative of the resulting numerical histogram.

The inverse step uses [On sets defining few ordinary lines](source:green-tao-ordinary-lines), Lemmas 5.2 and 7.2. With fixed maximum rank $R$, take a local cutoff larger than $R$: line components are excluded and conics cannot carry the local triple pieces. Cubic growth and counting then yield a closed cubic coset within $O_R(\kappa)$ edits in the required range $2\le\kappa\le\varepsilon_R\sqrt n$. The fixed-parameter global theorem alone would not justify this growing range.

For the external-secant step, [Gao, Ge and Kühne, *The Uniform Mordell–Lang Conjecture*](https://arxiv.org/abs/2105.15085), Theorem 1.1, bounds the torsion-coset cover of the residual projection curve on a smooth cubic. Its component degrees are bounded; conjugate intersections are bounded by Bézout. A real positive coset would require three nonzero real isogeny differentials of equal absolute value summing to zero, which is impossible. The acnodal case uses the bounded-support cyclotomic-curve argument of [Beukers and Smyth, *Cyclotomic points on curves*](https://webhomes.maths.ed.ac.uk/~chris/preprints/beukers_smyth.pdf), section 4.1. The project inverse application and its ranges are also identified in [Asymptotic real triple-count spectrum and its missing interval](source:pure-triple-spectrum).

The linked research gives a fresh deduction from these inputs. Individual attribution and redistribution terms of the archival manuscripts are not established; raw archival texts are not redistributed here.
