# SPDX-License-Identifier: MIT
"""Finite exact checks of the array certificates; not a full b(n) counter."""
from fractions import Fraction
from itertools import combinations,permutations
from collections import Counter
import json

def verify():
 results=[]
 for p in (8,16,32,64):
  d=p//2;ell=p//4
  assert 4*d+1<=3*p and 4*d+p==3*p
  assert 4*d*d+p==p*(p+1)
  assert Fraction(ell,d*d)==Fraction(1,p)
  joint=Fraction(ell*(ell-1),d*d*(d-1)*(d-1))
  assert p*p*joint<=1
  assert p*(p+1)*(p*(p-1)//2)==p*p*(p*p-1)//2
  assert p*(p+1)**2>(3*p)**2
  results.append(dict(p=p,cells=p*(p+1),withinComponentJoint=str(joint)))
 # Independently enumerate every two-edge matching in K_4,4.
 matchings=[]
 for A in combinations(range(4),2):
  for B in combinations(range(4),2):
   for P in permutations(B):matchings.append(frozenset(zip(A,P)))
 assert len(matchings)==72
 edges=list((a,b) for a in range(4) for b in range(4))
 for e in edges:assert sum(e in M for M in matchings)==9
 for e,f in combinations(edges,2):
  actual=Fraction(sum(e in M and f in M for M in matchings),len(matchings))
  assert actual==(Fraction(1,72) if e[0]!=f[0] and e[1]!=f[1] else 0)
 # Exact prescribed-support conflict components over two prime fields.
 supportChecks=[]
 for p in (5,13):
  supports=[];colors=[];loads=Counter()
  for t in range(1,p):
   for u in range(p):
    c=(u+t*t)%p;P=frozenset([(x,(t*x+u)%p) for x in range(p)]+[(p,c)])
    assert len({x for x,y in P})==len({y if x<p else p+y for x,y in P})==p+1
    supports.append(P);colors.append(c);loads.update(P)
  assert set(loads.values())=={p-1}
  for i,j in combinations(range(len(supports)),2):assert (len(supports[i]&supports[j])>=2)==(colors[i]==colors[j])
  supportChecks.append(dict(p=p,supports=len(supports),conflictCliques=p,cliqueSize=p-1))
 assert Fraction(1,32)-Fraction(3,200)==Fraction(13,800)>0
 return dict(status='PASS',fractionalCertificates=results,enumeratedK44Matchings=len(matchings),prescribedSupportChecks=supportChecks,momentRelaxationGapLowerBound='13/800',scope='Bounded exact certificate checks; the general impossibility and entropy-rounding results use the accompanying mathematical proofs.')

if __name__=='__main__':print(json.dumps(verify(),indent=2))
