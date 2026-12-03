# SPDX-License-Identifier: MIT
from functools import lru_cache
from itertools import combinations
from random import Random

def formula(old,new):
    new=sorted(new,reverse=True);t=len(new);a=[sum(min(d,j) for d in old) for j in range(t+1)];c=[sum(new[:j]) for j in range(t+1)]
    return sum(old)+(max(c[u]+c[v]-a[u]-a[v]-u*(v-1) for v in range(t+1) for u in range(v+1))+1)//2

def exact(old,new):
    m=len(old);t=len(new);edges=[(i,m+j) for i in range(m) for j in range(t)]+[(m+i,m+j) for i,j in combinations(range(t),2)]
    @lru_cache(None)
    def go(k,caps):
        if k==len(edges):return 0
        ans=go(k+1,caps);i,j=edges[k]
        if caps[i] and caps[j]:
            cc=list(caps);cc[i]-=1;cc[j]-=1;ans=max(ans,1+go(k+1,tuple(cc)))
        return ans
    return sum(old)+sum(new)-go(0,tuple(old)+tuple(new))

rng=Random(31129);cases=[]
for m in range(4):
 for t in range(5):
  for _ in range(30):cases.append(([rng.randrange(t+3) for i in range(m)],[rng.randrange(m+t+2) for j in range(t)]))
for old,new in cases:assert formula(old,new)==exact(old,new),(old,new,formula(old,new),exact(old,new))
print('PASS',len(cases),'independent exact graph-capacity searches, including zero/oversized capacities')
