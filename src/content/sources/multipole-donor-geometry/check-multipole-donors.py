# SPDX-License-Identifier: MIT
"""Exact hyperbola catalogue and correlated-color triangle-kernel checks."""
from itertools import product,combinations
from fractions import Fraction as F
import json

def prime_factors(n):
 return [d for d in range(2,n+1) if n%d==0 and all(d%e for e in range(2,int(d**.5)+1))]

def check_geometry(p,menu):
 g=next(a for a in range(2,p) if all(pow(a,(p-1)//q,p)!=1 for q in prime_factors(p-1)))
 cosets=[{pow(g,e,p) for e in range(p-1) if e%r==c} for r,c,u in menu]
 assert sum(map(len,cosets))==len(set().union(*cosets));points=list(product(range(p),repeat=2));blocks=[];shortCounts=[]
 for (r,c,u),Ci in zip(menu,cosets):
  count=0
  for beta in range(r):
   T={pow(g,e,p) for e in range(p-1) if e%r==beta};t0=next(iter(T))
   As=[a for a in range(1,p) if -a*pow(t0,-2,p)%p in Ci];assert len(As)==(p-1)//r
   for a in As:
    for b in range(p):blocks.append(frozenset(((u+t)%p,(b+a*pow(t,-1,p))%p) for t in T));count+=1
  assert count==p*(p-1);shortCounts.append(count)
 reserved=set().union(*cosets)
 for slope in range(p):
  if slope in reserved:continue
  for b in range(p):blocks.append(frozenset((x,(slope*x+b)%p) for x in range(p)))
 for x in range(p):blocks.append(frozenset((x,y) for y in range(p)))
 assert len(set(blocks))==len(blocks);used=set()
 for B in blocks:
  for pair in combinations(sorted(B),2):assert pair not in used;used.add(pair)
 m0=p*(p+1-sum(map(len,cosets)));assert len(blocks)==m0+sum(shortCounts)
 assert sum(map(len,blocks))==m0*p+sum(p*(p-1)*((p-1)//r) for r,c,u in menu)
 return dict(p=p,menu=menu,fullDonors=m0,shortDonors=shortCounts,distinctPairs=len(used))

def verify():
 cases=[check_geometry(13,[(3,0,0),(3,1,4)]),check_geometry(19,[(3,0,0),(6,1,3)]),check_geometry(31,[(3,0,0),(6,1,7)])]
 rs=[3,6];gammas=[F(1,r) for r in rs];p0=F(3,5);ps=[F(0),F(1,3)];theta=F(1,10);U=(1-sum(gammas))*(p0-theta)+sum(g*p for g,p in zip(gammas,ps));ws=[g*(1-p) for g,p in zip(gammas,ps)];assert U>0
 # Strongly correlated vector colors, with the required uniform coordinate marginals.
 colors=[(b%3,b) for b in range(6)];identities=0
 for a,b in product(colors,repeat=2):
  P=U+sum(w for i,w in enumerate(ws) if a[i]!=b[i]);average=F(0)
  for c in colors:average+=(U+sum(w/(1-F(2,r)) for i,(r,w) in enumerate(zip(rs,ws)) if len({a[i],b[i],c[i]})==3))/6
  assert average==P;identities+=1
 return dict(status='PASS',catalogues=cases,correlatedColorKernelIdentities=identities,scope='Finite exact donor geometry and exact limiting kernel identities. The general concentration, prime-interval and decomposition theorems are separate proof inputs.')

if __name__=='__main__':print(json.dumps(verify(),indent=2))
