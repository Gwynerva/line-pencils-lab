---
id: "clean-skeleton-deletion"
title: "Deleting lines can destroy exact incidence realizability"
description: "A Pappus configuration shows that deleting carrier lines can introduce unwanted incidences among the remaining selected points."
created: "2026-11-30"
updated: "2026-12-02"
type: "obstruction"
level: "ordinary"
sequences: ["c"]
tags: ["pappus", "clean-skeleton", "geometry"]

---

## Statement


A carrier skeleton records selected intersection nodes and their exact incident carriers. It is **clean** when every collinear triple of selected nodes lies on a listed carrier. Clean real realizability is not preserved by deleting a carrier while retaining the selected nodes.

## Proof

Take $A,B,C$ on one line and $a,b,c$ on another. Put

$$
X=Ab\cap aB,\quad Y=Ac\cap aC,\quad Z=Bc\cap bC.
$$

The two base lines, six crossing lines, and the Pappus line $XYZ$ form a clean nine-carrier skeleton for a suitable rational choice of the six base points. The source supplies an exact certificate. Delete only the $XYZ$ carrier. Its three nodes still have two incident carriers each, so all remain selected. Pappus forces them to be collinear in every realization, yet no remaining carrier contains all three. The resulting eight-carrier skeleton is never clean.

## Consequences and scope

Any characterization by forbidden sub-skeletons under this deletion operation would define a hereditary class. Therefore no such forbidden catalog, finite or infinite, characterizes clean realizability. This is a restriction on this skeleton language, not on all obstructions for real profiles. It explains the need to retain helper-line information in geometric recursion.

Proof and scope: [Deleting lines can destroy exact incidence realizability](source:clean-skeleton-deletion).
