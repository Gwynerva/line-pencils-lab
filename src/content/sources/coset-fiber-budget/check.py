# SPDX-License-Identifier: MIT
"""Finite subgroup identities; not an enumeration of all donor packings."""
from itertools import product
from math import comb
import json

def add(a,b,p):return tuple((x+y)%p for x,y in zip(a,b))
def scale(t,a,p):return tuple(t*x%p for x in a)
def mul(a,b,p):return ((a[0]*b[0]+a[1]*b[2])%p,(a[0]*b[1]+a[1]*b[3])%p,(a[2]*b[0]+a[3]*b[2])%p,(a[2]*b[1]+a[3]*b[3])%p)
def det(a,p):return (a[0]*a[3]-a[1]*a[2])%p
def inv(a,p):
 t=pow(det(a,p),-1,p)
 return scale(t,(a[3],-a[1],-a[2],a[0]),p)
def outer(u,p):return (u[0]*u[0]%p,u[0]*u[1]%p,u[0]*u[1]%p,u[1]*u[1]%p)

if __name__=='__main__':
 reports=[];identity=(1,0,0,1)
 for p in (3,5,7):
  vectors=list(product(range(p),repeat=2))
  directions=[(1,x) for x in range(p)]+[(0,1)]
  group=[a for a in product(range(p),repeat=4) if det(a,p)]
  matrices=group if p<7 else [identity,(1,1,0,1),(1,0,1,1)]
  operations=0
  for r in matrices:
   rinv=inv(r,p);fibers=[]
   for u in directions:
    a=mul(rinv,outer(u,p),p)
    assert mul(a,a,p)==scale((a[0]+a[3])%p,a,p)
    h={add(identity,scale(t,a,p),p) for t in range(p)}
    h={x for x in h if det(x,p)}
    assert len(h) in (p-1,p)
    assert all(inv(x,p) in h for x in h)
    for x in h:
     for y in h:assert mul(x,y,p) in h;operations+=1
    assert all(h&old=={identity} for old in fibers)
    fibers.append(h)
   prototype={mul(rinv,add(r,outer(u,p),p),p) for u in vectors if det(add(r,outer(u,p),p),p)}
   assert prototype<=set.union(*fibers)
  for u in vectors:
   for v in vectors:
    difference=add(outer(u,p),scale(-1,outer(v,p),p),p)
    assert det(difference,p)==-(u[0]*v[1]-u[1]*v[0])**2%p
  reports.append({'prime':p,'invertible_R_checked':str(len(matrices)),'subgroup_products_checked':str(operations),'status':'PASS'})
 print(json.dumps({'checks':reports,'scope':'Subgroup closure/inverses/fiber covers, rank-one identity and determinant sign. No exhaustive packing bound inferred from these finite instances.'},indent=2))
