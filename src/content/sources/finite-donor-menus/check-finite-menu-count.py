# SPDX-License-Identifier: MIT
"""Exact aggregate count versus complete distinct shortened-template unions."""
from itertools import product
from math import comb
import json

def vectors(d,left):
 if not d:yield ();return
 for v in range(left+1):
  for tail in vectors(d-1,left-v):yield (v,)+tail

def verify_case(types,mults):
 ranks=sorted({r for templates in types for pattern in templates for r in pattern if r>=3},reverse=True);J=len(ranks);limit=sum(m*max(map(len,T)) for T,m in zip(types,mults));B=max(2,limit+1);support={0};capacities={(0,)*J}
 for templates,m in zip(types,mults):
  options=set();caps=[]
  for pattern in templates:
   local={0}
   for r in pattern:
    local={v+x for v in local for x in [0]+[B**(k-3) for k in range(3,r+1)]}
   options|=local;caps.append(tuple(sum(r>=s for r in pattern) for s in ranks))
  for _ in range(m):
   support={a+b for a in support for b in options};capacities={tuple(a+b for a,b in zip(u,v)) for u in capacities for v in caps}
 total=0;ends=ranks[1:]+[2]
 for h in vectors(J,limit):
  pref=[];s=0
  for v in h:s+=v;pref.append(s)
  if any(all(a<=b for a,b in zip(pref,cap)) for cap in capacities):
   ways=1
   for v,r,end in zip(h,ranks,ends):ways*=comb(v+r-end-1,r-end-1)
   total+=ways
 assert total==len(support),(types,mults,total,len(support))
 return dict(multiplicities=mults,count=total)

def reserve_case(templates,m,reserve):
 # Brute construction enumerates individual piece shortenings, not inequalities.
 top=max([2]+reserve+[r for pattern in templates for r in pattern]);limit=m*max(map(len,templates))+len(reserve);base=limit+1
 def piece_union(pattern):
  out={0}
  for r in pattern:out={v+x for v in out for x in [0]+[base**(k-3) for k in range(3,r+1)]}
  return out
 support=piece_union(reserve);options=set().union(*(piece_union(t) for t in templates))
 for _ in range(m):support={a+b for a in support for b in options}
 boundaries=sorted({r for t in templates for r in t},reverse=True)
 if top>boundaries[0]:boundaries=[top]+boundaries
 ends=boundaries[1:]+[2];bands=[list(range(r,e,-1)) for r,e in zip(boundaries,ends)]
 caps={(0,)*len(bands)}
 for _ in range(m):caps={tuple(a+sum(r>=boundary for r in t) for a,boundary in zip(c,boundaries)) for c in caps for t in templates}
 B0=lambda k:sum(r>=k for r in reserve)
 comparisons=0;negative=False
 def band_dp(ks,S,h,d):
  prev=[1]+[0]*h
  for k in ks:
   acc=0;cur=[]
   for z in range(h+1):
    acc+=prev[z];cur.append(acc if S+z<=B0(k)+d else 0)
   prev=cur
  return prev[h]
 total=0
 for hs in vectors(len(bands),limit):
  choices=[];S=0
  for ks,h in zip(bands,hs):
   brute={}
   # All band weak compositions, independently calculate their exact deficit.
   def fixed_parts(n,total):
    if n==1:yield (total,);return
    for a in range(total+1):
     for rest in fixed_parts(n-1,total-a):yield (a,)+rest
   for ts in fixed_parts(len(ks),h):
    prefix=S;ds=[]
    for k,t in zip(ks,ts):prefix+=t;ds.append(prefix-B0(k))
    d=max(ds);brute[d]=brute.get(d,0)+1
   values=[]
   for d in range(-len(reserve),limit+1):
    exact=band_dp(ks,S,h,d)-band_dp(ks,S,h,d-1)
    assert exact==brute.get(d,0),(templates,reserve,ks,S,h,d,exact,brute)
    comparisons+=1
    if exact:values.append((d,exact));negative|=d<0
   choices.append(values);S+=h
  for ds in product(*choices):
   if any(all(d<=c for (d,_),c in zip(ds,cap)) for cap in caps):
    ways=1
    for _,count in ds:ways*=count
    total+=ways
 assert total==len(support),(templates,m,reserve,total,len(support))
 return dict(multiplicity=m,reserve=reserve,count=total,bandDPComparisons=comparisons,negativeDeficitObserved=negative,reserveAboveMenu=top>max(r for t in templates for r in t))

def verify():
 menus=[[[[8],[4,4],[5,3]]],[[[9],[6,3],[5,4]],[[7],[4,3]]],[[[10],[6,4],[4,3,3]],[[8],[5,3]]]];rows=[]
 for T in menus:
  for m in product(range(3),repeat=len(T)):rows.append(verify_case(T,m))
 reserve_rows=[reserve_case(T,m,R) for T in [[[6],[4,3]],[[5],[4,4]]] for m in range(3) for R in [[],[3],[5,3],[8,4]]]
 return dict(status='PASS',completeUnionComparisons=len(rows),results=rows,reserveComparisons=reserve_rows,scope='Every finite rich-histogram monomial enumerated independently. No assumed donor geometry, asymptotic formula or full sequence value is tested.')

if __name__=='__main__':print(json.dumps(verify(),indent=2))
