# SPDX-License-Identifier: MIT
"""Independent complete visible-support enumeration and rounded-boundary tests."""
from itertools import product
from math import comb
import json

def C(n,k):return comb(n,k) if 0<=k<=n else 0

def direct(sizes,mults,mandatory=False):
 B=max(2*sum(mults)+1,2);support={0}
 for size,m in zip(sizes,mults):
  options=set()
  if not mandatory:options.update([0,B**(size-4)])
  for a in range(1,size//2+1):
   options.add(sum(B**(x-4) for x in (a,size-a) if x>=4))
  for _ in range(m):support={x+y for x in support for y in options}
 return len(support)

def formula(sizes,mults):
 S,T=1,0
 for size,m in zip(sizes,mults):
  d=size//2-1;F=[C(m+d,d+r) for r in range(3)];Q=C(m+d-1,d-1)
  S,T=(F[0]+F[1])*S+(2*F[0]-Q)*T,(F[1]+F[2])*S+(2*F[1]-F[0]+Q)*T
 return S+T

def verify():
 counts=0;mandatory=0
 for sizes in [(8,),(16,8),(32,16,8)]:
  for mults in product(range(3),repeat=len(sizes)):
   assert formula(sizes,mults)==direct(sizes,mults),(sizes,mults)
   counts+=1
   expected=1
   for size,m in zip(sizes,mults):expected*=C(m+size//2-1,size//2-1)
   assert expected==direct(sizes,mults,True);mandatory+=1
 boundary=0
 for A,u in product(range(5),repeat=2):
  top=2*A+u
  for v in product(range(top+1),repeat=3):
   best=-1
   for a in range(A+1):
    for b in range(A-a+1):
     rem=(v[0]-a,v[1]-2*b,v[2]-a)
     if min(rem)>=0 and sum(rem)<=u:best=max(best,u-sum(rem))
   g=min(A,min(v[0],v[2])+v[1]//2);claim=u-sum(v)+2*g
   assert best==(claim if claim>=0 else -1),(A,u,v,best,claim);boundary+=1
  for v in product(range(top+1),repeat=2):
   best=max((u-sum(v)+2*a for a in range(A+1) if min(v)>=a and 0<=sum(v)-2*a<=u),default=-1)
   claim=u-sum(v)+2*min(A,*v);assert best==(claim if claim>=0 else -1);boundary+=1
 return dict(status='PASS',dyadicOptionalSupportIdentities=counts,mandatorySupportIdentities=mandatory,roundedBoundaryExistentialChecks=boundary,scope='Exhaustive numerical support sets and independent local integer existential search. No canonical triangle completion or full b(n) benchmark is tested.')

if __name__=='__main__':print(json.dumps(verify(),indent=2))
