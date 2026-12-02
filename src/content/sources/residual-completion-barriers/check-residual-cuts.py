# SPDX-License-Identifier: MIT
"""Exact finite certificates; the asymptotic realization is a separate proof."""
from fractions import Fraction as F
from itertools import combinations, product
import json

def verify():
 colors=range(7)
 def w(i,j):
  if {i,j}=={0,1}:return F(6)
  if 0 in (i,j):return F(1)
  if 1 in (i,j):return F(33,5)
  return F(2)
 edges={(i,j):w(i,j) for i,j in combinations(colors,2)}
 cuts=[sum(weight for (i,j),weight in edges.items() if mask>>i&1 != mask>>j&1) for mask in range(128)]
 assert sum(edges.values())==64 and max(cuts)==F(207,5)<F(128,3)
 def dual(i,j):
  if {i,j}=={0,1}:return -1
  if i==0 or j==0:return 1
  return 0
 for triple in combinations(colors,3):assert sum(dual(i,j) for i,j in combinations(triple,2))>=0
 assert sum(weight*dual(i,j) for (i,j),weight in edges.items())==-1
 # Independently derive residual masses directly from line-partition probabilities.
 masses=[F(1),F(3,5)]+[F(1)]*5;separate=[0,10]+[1]*5
 for (i,j),weight in edges.items():assert masses[i]*masses[j]*(separate[i]+separate[j])==weight
 # Five-color Gram model, exact pair products and all integral cuts.
 raw=[5,0,3,3,0];vs=[raw[k:]+raw[:k] for k in range(5)]
 R=[[1-F(3,137)*sum(a*b for a,b in zip(vs[i],vs[j])) for j in range(5)] for i in range(5)]
 d=F(8,137);b=F(110,137);c=F(47,137)
 assert {R[i][i] for i in range(5)}=={d}
 assert {R[i][j] for i,j in combinations(range(5),2)}=={b,c}
 E=sum(R[i][j] for i,j in combinations(range(5),2))+sum(R[i][i]/2 for i in range(5))
 integral=max(sum(R[i][j] for i,j in combinations(range(5),2) if mask>>i&1 != mask>>j&1) for mask in range(32))
 assert F(2,3)*E-integral==d/3
 assert F(2,3)*E-(integral+d/4)==d/12
 assert 2*F(90,137)>1+F(27,137)
 return dict(status='PASS',sevenColorCuts=len(cuts),sevenColorTriangles=35,totalMass='64',maximumCut=str(max(cuts)),cutMargin=str(F(128,3)-max(cuts)),dualDeficit='1',gramIntegralCuts=32,gramFractionalCutMargin=str(d/12),scope='Exact rational finite-color certificates only; probability and operator-norm realization arguments are not replaced by this check.')

if __name__=='__main__':print(json.dumps(verify(),indent=2))
