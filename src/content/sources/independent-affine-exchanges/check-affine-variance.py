# SPDX-License-Identifier: MIT
"""Exact affine degree-variance identities, not an asymptotic packet census."""
from itertools import product
from random import Random
import json

def check(p,selections):
    points=list(product(range(p),repeat=2))
    lines=[(direction,tuple(i for i,(x,y) in enumerate(points) if (x==b if direction==p else (y-direction*x-b)%p==0))) for direction in range(p+1) for b in range(p)]
    count=0
    for selected in selections:
        degrees=[0]*(p*p);directions=[0]*(p+1);r=len(selected)
        for i in selected:
            d,vertices=lines[i];directions[d]+=1
            for v in vertices:degrees[v]+=1
        lhs=sum((p*d-r)**2 for d in degrees)
        assert lhs==p*p*(p*r-sum(x*x for x in directions))
        assert lhs<=p**3*r
        count+=1
    return count

all3=[[i for i in range(12) if mask>>i&1] for mask in range(1<<12)]
rng=Random(17018);large={}
for p in [5,7,11]:
    total=p*(p+1)
    choices=[[],list(range(total))]+[list(range(d*p,(d+1)*p)) for d in range(p+1)]
    choices += [[i for i in range(total) if rng.randrange(2)] for _ in range(1000)]
    large[str(p)]=check(p,choices)
print(json.dumps(dict(status='PASS',allSubsetsOfOrder3Lines=check(3,all3),largerFieldChecks=large,scope='Every finite degree and exact variance identity checked by explicitly enumerated affine lines. No effective epsilon threshold or complete packet optimization is asserted.'),indent=2))
