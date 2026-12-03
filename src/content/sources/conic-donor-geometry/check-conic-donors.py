# SPDX-License-Identifier: MIT
"""Exact finite-field checks of the conic mixed donor and residual formulas."""
from itertools import product,combinations
from collections import Counter
import json

def verify():
 results=[]
 for p in (5,7,13,17,19):
  split=p%4==3;nu=next((x for x in range(2,p) if pow(x,(p-1)//2,p)==p-1),None)
  points=list(product(range(p),repeat=2))
  def add(x,y):return ((x[0]+y[0])%p,(x[1]+y[1])%p)
  def sub(x,y):return ((x[0]-y[0])%p,(x[1]-y[1])%p)
  def mul(x,y):return (x[0]*y[0]%p,x[1]*y[1]%p) if split else ((x[0]*y[0]+nu*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
  def norm(x):return x[0]*x[1]%p if split else (x[0]*x[0]-nu*x[1]*x[1])%p
  U={x for x in points if norm(x)==1};H={mul(x,x) for x in U};h=len(H)
  assert h==((p-1)//2 if split else (p+1)//2) and h%2==1
  differences=[sub(a,b) for a,b in product(H,repeat=2) if a!=b];assert len(differences)==len(set(differences))
  def direction(d):
   a,b=d
   return (1,b*pow(a,-1,p)%p) if a else (0,1)
  secants={direction(d) for d in differences};assert len(secants)==h
  directions={(1,b) for b in range(p)}|{(0,1)};nonsecants=sorted(directions-secants);omitted=nonsecants[0]
  blocks=[frozenset(add(z,a) for z in H) for a in points]
  assert len(set(blocks))==p*p
  for d in nonsecants[1:]:
   a,b=d
   blocks.extend(frozenset(x for x in points if (-b*x[0]+a*x[1])%p==c) for c in range(p))
  used={}
  for B in blocks:
   for e in combinations(sorted(B),2):assert e not in used;used[e]=True
  assert len(blocks)==p*p+p*(p-h) and sum(map(len,blocks))==p**3
  residualChecks=0
  if not split:
   a,b=omitted
   for c in range(p):
    B=frozenset(x for x in points if (-b*x[0]+a*x[1])%p==c)
    for e in combinations(sorted(B),2):assert e not in used;used[e]=True
   for a,b in combinations(points,2):
    d=sub(a,b);n=norm(d);condition=pow(n,(p-1)//2,p)==p-1 and pow((4-n)%p,(p-1)//2,p)==p-1
    assert ((a,b) not in used)==condition,(p,a,b,n);residualChecks+=1
  results.append(dict(p=p,algebra='split' if split else 'quadratic field',halfConic=h,blocksBeforeExtraClass=len(blocks),totalIncidence=p**3,allResidualPairsChecked=residualChecks))
 return dict(status='PASS',cases=results,scope='Finite exact constructions and residual tests only; the general rational-curve obstruction uses the stated Weil-based proof.')

if __name__=='__main__':print(json.dumps(verify(),indent=2))
