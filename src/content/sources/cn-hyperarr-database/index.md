---
id: "cn-hyperarr-database"
title: "The cn_hyperarr normals database"
description: "Selected entries of the CEL normals dictionary underlie seventeen explicitly traced coordinate witnesses in the order-fifteen proof bundle."
created: "2026-12-02"
updated: "2026-12-02"
issued: "2021-01-22"
sourceType: "other"
url: "https://pypi.org/project/cn-hyperarr/0.0.1/"
locator: "cn_hyperarr 0.0.1 egg: cn_hyperarr/database.py, db_normals_CEL; selected keys (15, 132, 1), (16, 144, 5), (16, 148, 1), (17, 168, 1), (21, 248, 1), (21, 252, 1), (22, 264, 3), (25, 320, 1), (25, 336, 4), (27, 392, 1), (30, 460, 1), (31, 480, 1)."
authors: ["Michael Cuntz","Sophia Elia","Jean-Philippe Labbé"]

---

The normals database accompanies [Normals for known simplicial hyperplane arrangements](source:cuntz-elia-labbe-simplicial-catalogue). Its source header credits Michael Cuntz, Sophia Elia and Jean-Philippe Labbé. The paper cites the software as Sophia Elia and Jean-Philippe Labbé; package metadata names Sophia Elia. These statements describe different contributions.

[Official repository](https://github.com/sophiasage/cn_hyperarr), [database documentation](https://sophiasage.github.io/cn_hyperarr/doc/html/database.html). A dictionary key gives the number of hyperplanes, number of regions and identifying index; its value is a tuple of normal vectors.

The archived egg matches the published 0.0.1 release, SHA-256 `cd5de77f3ebb0cbecac306542d319cdf9151eaf7dbe46479297ef7881bee9d7c`. In [real histogram certificates](source:c-exact-archive), twelve witness recipes name CEL directly and five more trace to explicitly CEL-derived parents. Subsets, intersections and extensions are rechecked as positive witnesses; the catalogue does not certify the full census.

Licensing differs by file: egg metadata states GPLv3; the repository LICENSE states GPLv3-or-later; `database.py` states GPLv2-or-later with the three copyright holders above. The package is not bundled. These notices do not assign a new licence to mathematical facts, fresh census outputs or unrelated imported helpers.
