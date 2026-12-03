# SPDX-License-Identifier: MIT
"""Exact finite matrix identities and twin-pair repair witnesses."""
from fractions import Fraction as F
from itertools import combinations
from random import Random
from collections import Counter
import json

rng=Random(17018);tests=0
for n in range(3,10):
    options=[tuple(B) for k in range(2,n+1) for B in combinations(range(n),k)]
    for _ in range(60):
        rng.shuffle(options);used=set();blocks=[]
        for B in options[:min(60,len(options))]:
            pairs=set(combinations(B,2))
            if not used.intersection(pairs):used.update(pairs);blocks.append(B)
        w=[rng.choice([-1,1]) for B in blocks]
        W=[[sum(t for B,t in zip(blocks,w) if i in B and j in B) for j in range(n)] for i in range(n)]
        rows=list(map(sum,W));total=sum(rows)
        PWP=[[F(W[i][j])-F(rows[i]+rows[j],n)+F(total,n*n) for j in range(n)] for i in range(n)]
        trace=sum(PWP[i][i] for i in range(n));norm=sum(x*x for row in PWP for x in row)
        assert trace==sum((F(len(B))-F(len(B)**2,n))*t for B,t in zip(blocks,w))
        diag=sum(W[i][i]**2 for i in range(n));off=sum(len(B)*(len(B)-1)*t*t for B,t in zip(blocks,w))
        assert norm==diag+off-F(2*sum(x*x for x in rows),n)+F(total*total,n*n)
        assert trace*trace<=min(n-1,len(blocks))*norm
        tests+=1

def mul(a,b,q,poly):
    z=0
    while b:
        if b&1:z^=a
        b>>=1;a<<=1
        if a&q:a^=poly
    return z
examples=[]
for q,poly in [(4,7),(8,11)]:
    X=list(range(q//2));points=[(x,y,s) for x in X for y in range(q) for s in range(2)];position={v:i for i,v in enumerate(points)}
    blocks=[[position[x,mul(a,x,q,poly)^b,s] for x in X for s in range(2)] for a in range(q) for b in range(q)]
    counts=Counter(pair for B in blocks for pair in combinations(sorted(B),2));E=sum(v-1 for v in counts.values());n=q*q
    assert len(set(map(tuple,blocks)))==n and E==n*(q-1)//2
    # Keep both twins only in the slope-zero copy; every other block loses its s=1 twins.
    repaired=[B if i//q==0 else [v for v in B if points[v][2]==0] for i,B in enumerate(blocks)]
    pairlist=[pair for B in repaired for pair in combinations(sorted(B),2)]
    assert len(pairlist)==len(set(pairlist));deleted=sum(len(B)-len(C) for B,C in zip(blocks,repaired));assert deleted==E
    examples.append(dict(q=q,points=n,blocks=n,exactExcessAndRepairCost=E,distinctRepeatedPairs=sum(v>1 for v in counts.values())))
print(json.dumps(dict(status='PASS',exactSignedMatrixTests=tests,twinRepairExamples=examples,scope='Finite exact matrix identities and explicit optimal repair examples. No proof of the conditional sparse four-cycle assertion is claimed.'),indent=2))
