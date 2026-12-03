# SPDX-License-Identifier: MIT
"""Finite arithmetic checks; no small-order decomposition onset is assumed."""
from fractions import Fraction as F
from itertools import product
from math import comb,factorial,gcd
from functools import reduce
import json
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

def volume(rs,kappa):
 d=len(rs);a=[F(0)]+[F(r,r-2) for r in rs];tau=1+2*kappa;out=F(0)
 for j,b in enumerate(a):
  den=F(1)
  for i,c in enumerate(a):
   if i!=j:den*=c-b
  out+=max(F(0),tau-b)**d/den
 return out/F(factorial(d)*reduce(lambda a,r:a*2*comb(r-1,2),rs,1))

def clipped_area(rs,kappa):
 poly=[(F(0),F(0)),(F(3),F(0)),(F(3),F(3)),(F(0),F(3))]
 for cs,cap in [([F(comb(r,2)) for r in rs],F(1,2)+kappa),([F(comb(r-1,2)) for r in rs],F(1,2))]:
  out=[]
  for A,B in zip(poly,poly[1:]+poly[:1]):
   fa=sum(c*x for c,x in zip(cs,A))-cap;fb=sum(c*x for c,x in zip(cs,B))-cap
   if fa<=0:out.append(A)
   if (fa<0<fb) or (fb<0<fa):
    t=fa/(fa-fb);out.append(tuple(a+t*(b-a) for a,b in zip(A,B)))
  poly=out
 return abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(poly,poly[1:]+poly[:1])))/2

def verify():
 volumes=0
 for r in range(3,10):
  for j in range(1,21):
   k=F(j,20);assert volume([r],k)==min((F(1,2)+k)/comb(r,2),F(1,2)/comb(r-1,2));volumes+=1
 for rs in [(3,4),(3,7),(4,6),(5,8)]:
  for j in range(1,31):assert volume(rs,F(j,20))==clipped_area(rs,F(j,20));volumes+=1
 coeff=0
 for rs in [(3,4),(3,5),(3,4,5)]:
  for m in range(3,11):
   for k in range(2,8):
    A=F(comb(m,2)+k*m)-F(m*m,20);B=F(comb(m,2))-F(m*m,20);A=A.numerator//A.denominator;B=B.numerator//B.denominator
    support={(0,0):1}
    for r in rs:
     nxt={}
     for (x,y),v in support.items():
      t=0
      while x+t*comb(r,2)<=A and y+t*comb(r-1,2)<=B:
       z=(x+t*comb(r,2),y+t*comb(r-1,2));nxt[z]=nxt.get(z,0)+v;t+=1
     support=nxt
    brute=sum(1 for ts in product(range(A//min(comb(r,2) for r in rs)+1),repeat=len(rs)) if sum(comb(r,2)*t for r,t in zip(rs,ts))<=A and sum(comb(r-1,2)*t for r,t in zip(rs,ts))<=B)
    assert sum(support.values())==brute;coeff+=1
 # A three-rank coefficient must preserve multiplicity at identical budgets.
 exact={}
 for ts in product(range(17),repeat=3):
  x=sum(comb(r,2)*t for r,t in zip((3,4,5),ts));y=sum(comb(r-1,2)*t for r,t in zip((3,4,5),ts))
  if x<=48 and y<=24:exact.setdefault((x,y),[]).append(ts)
 assert exact[48,24]==[(0,8,0),(6,0,3)]
 dp={(0,0):1}
 for r in (3,4,5):
  nxt={}
  for (x,y),v in dp.items():
   t=0
   while x+t*comb(r,2)<=48 and y+t*comb(r-1,2)<=24:
    z=(x+t*comb(r,2),y+t*comb(r-1,2));nxt[z]=nxt.get(z,0)+v;t+=1
  dp=nxt
 assert dp[48,24]==2
 assert all(dp.get(z,0)==len(ts) for z,ts in exact.items())
 lattices=0
 for rs in [(3,4),(3,5),(4,6),(4,7,9)]:
  aa=[r-2 for r in rs];gD=reduce(gcd,(a-aa[0] for a in aa));H=hermite_normal_form(sp.Matrix([[1]*len(aa),aa]));inv=H.inv()
  for x,y in product(range(-10,11),range(-20,21)):
   criterion=(y-aa[0]*x)%gD==0
   assert criterion==all(v.q==1 for v in inv*sp.Matrix([x,y]));lattices+=1
 supports=set()
 for mask in range(512):
  rows=tuple(sum(mask>>(3*i+j)&1 for j in range(3)) for i in range(3));cols=tuple(sum(mask>>(3*i+j)&1 for i in range(3)) for j in range(3));supports.add((rows,cols))
 gale=0
 for rows,cols in product(product(range(4),repeat=3),repeat=2):
  ordered=sorted(rows,reverse=True);criterion=sum(rows)==sum(cols) and all(sum(ordered[:t])<=sum(min(t,c) for c in cols) for t in range(1,4))
  assert criterion==((rows,cols) in supports);gale+=1
 return dict(status='PASS',exactVolumeComparisons=volumes,bivariateCoefficientComparisons=coeff,threeRankExactCoefficient=dict(budgets=[48,24],coefficient=dp[48,24],profiles=exact[48,24],completeCoefficientComparisons=len(exact)),integerLatticeComparisons=lattices,bipartiteDegreeSequenceComparisons=gale,scope='Finite rational formula, local-lattice and Gale checks. No asserted finite decomposition threshold or complete realization algorithm is tested.')

if __name__=='__main__':print(json.dumps(verify(),indent=2))
