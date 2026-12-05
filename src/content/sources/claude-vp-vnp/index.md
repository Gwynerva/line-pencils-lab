---
id: claude-vp-vnp
title: "VP ≠ VNP over every field"
description: "Arithmetic circuit size for the directed Hamiltonian-cycle polynomial, including formal Laurent approximation."
created: "2026-12-05"
updated: "2026-12-05"
authors: ["Claude (Anthropic)"]
sourceType: article
url: "https://github.com/anthropics/formal-math/tree/main/vp-vnp"
locator: "Statement.lean, MainTheorem and MainTheoremApprox; paper appendix Q compares the formal and mathematical statements."
---

For each characteristic, circuits for the directed Hamiltonian-cycle polynomial require more than $m^{c(\log_2 m)^{1/3}}$ gates at all sufficiently large orders. The result includes Laurent approximation. For the permanent the corresponding lower bound requires characteristic different from two. The [formal statement](https://github.com/anthropics/formal-math/blob/main/vp-vnp/Statement.lean) specifies the circuit and approximation models. The [occupied-pair projection](research:ordinary-source-preparation#the-occupied-pair-polynomial-over-every-field) uses the Hamiltonian-cycle bound.
