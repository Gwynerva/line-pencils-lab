# SPDX-License-Identifier: MIT
"""Finite arithmetic checks; this does not prove the eventual feasibility theorem."""
from math import isqrt, comb
import json

def balanced_energy(m, total):
 q,r=divmod(total,m)
 return m*comb(q,2)+r*q

def candidate(n,m):
 total=max(n+1+comb(m,2),m*max(3,m-1))
 return balanced_energy(m,total) if total<=m*n else None

def full(n):
 vals=[(candidate(n,m),m) for m in range(2,n+2)]
 vals=[x for x in vals if x[0] is not None]
 best=min(x[0] for x in vals)
 return best,[m for v,m in vals if v==best]

def two(n):
 lo=(isqrt(6*(n+1))+1)//3
 vals=[(candidate(n,m),m) for m in {lo,lo+1} if 2<=m<=n+1]
 vals=[x for x in vals if x[0] is not None]
 best=min(x[0] for x in vals)
 return best,[m for v,m in vals if v==best]

def exhaustive_balanced_check():
 count=0
 def compositions(total,m,lower=0):
  if m==1:
   if total>=lower: yield (total,)
   return
  for k in range(lower,total//m+1):
   for rest in compositions(total-k,m-1,k): yield (k,)+rest
 for m in range(1,7):
  for total in range(0,25):
   assert balanced_energy(m,total)==min(sum(comb(k,2) for k in p) for p in compositions(total,m))
   count+=1
 return count

if __name__=='__main__':
 checked=exhaustive_balanced_check()
 ns=list(range(100,1001))+list(range(1100,10001,100))+[12345,20000,32768,50000,65536,100000]
 failures=[]
 for n in ns:
  a,b=full(n),two(n)
  if a[0]!=b[0] or set(a[1])!=set(b[1]): failures.append([n,a,b])
 assert not failures,failures
 print(json.dumps({'status':'PASS','balanced_energy_instances':checked,'global_vs_two_candidate_instances':len(ns),'point_count_min':str(min(ns)),'point_count_max':str(max(ns)),'scope':'Finite arithmetic identities only; eventual feasibility and threshold need the stated proofs.'}))
