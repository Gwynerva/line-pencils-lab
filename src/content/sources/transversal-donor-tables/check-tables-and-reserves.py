# SPDX-License-Identifier: MIT
"""Finite exact table tests, reserve images and capacity arithmetic."""
from itertools import permutations,product,combinations
from math import comb
from fractions import Fraction as F
import json

q=3;perms=list(permutations(range(q)));models=0;valid=0
for choices in product(perms,repeat=6):
    P=[choices[:3],choices[3:]]
    seen=set();physical=True
    for row in P:
        for b in range(q):
            block=[u*q+row[u][b] for u in range(q)]
            for pair in combinations(block,2):
                if pair in seen:physical=False
                seen.add(pair)
    table=True
    for u,v in combinations(range(q),2):
        transitions=[]
        for row in P:
            inv=[row[u].index(x) for x in range(q)]
            transitions.append([row[v][inv[x]] for x in range(q)])
        if any(transitions[0][x]==transitions[1][x] for x in range(q)):table=False
    assert physical==table
    if table:
        # Every order-three permutation is affine; normalize by the first full class.
        normalized=[]
        for u in range(q):normalized.append([P[0][u].index(P[1][u][b]) for b in range(q)])
        slopes=[(row[1]-row[0])%q for row in normalized];assert len(set(slopes))==1
        valid+=1
    models+=1

capacity=[]
for q in range(7,51):
    C=[set(range(i,q,3)) for i in range(3)];X=[set(range(q))-c for c in C]
    assert all(len(s)>q/2 for s in X)
    assert all(len(u&v)>=2 for u,v in combinations(X,2))
    assert all(q-2+sum(u in s and v in s for s in X)<=q for u,v in combinations(range(q),2))
    assert not any(all(colors[i]!=colors[j] for i,j in combinations(range(3),2)) for colors in product(range(2),repeat=3))
    capacity.append(q)

reserve=0
for M in range(8):
    for ell in range(1,6):
        outputs=set()
        for assignment in product(range(ell+1),repeat=M):outputs.add(tuple(assignment.count(k) for k in range(1,ell+1)))
        assert len(outputs)==comb(M+ell,ell);reserve+=1
alpha,beta,s=F(325,512),F(195,256),F(11,16)
assert alpha+beta*s*s==F(65195,65536)<1
assert alpha/(1-s)==beta/(2*s-1)==F(65,32)
print(json.dumps(dict(status='PASS',exhaustiveOrder3PermutationTables=models,validPairLinearTables=valid,freeCapacityExamplesChecked=len(capacity),reserveImageEnumerations=reserve,flatTargetPairWeight=str(alpha+beta*s*s),scope='Exact table/pair equivalence and affine normalization at q3; capacity/direction-allocation arithmetic only for larger counterexamples, whose global nonexistence additionally uses Bruck. Reserve image counts are exact; no asymptotic mixed table construction is claimed.'),indent=2))
