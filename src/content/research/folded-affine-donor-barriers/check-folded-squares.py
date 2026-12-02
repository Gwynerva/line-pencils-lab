# SPDX-License-Identifier: MIT
from fractions import Fraction
import json,random
from pathlib import Path
rng=random.Random(8261);out=[]
for q,mod in [(4,7),(8,11),(16,19)]:
 def mul(a,b):
  z=0
  while b:
   if b&1:z^=a
   b>>=1;a<<=1
   if a&q:a^=mod
  return z
 def inv(a):
  return next(b for b in range(1,q) if mul(a,b)==1)
 rows=[(a,b) for a in range(q) for b in range(q//2)];N=len(rows)
 rowid={r:i for i,r in enumerate(rows)}
 def point(r,x):return x*(q//2)+((mul(r[0],x)>>1)^r[1])
 # Quotient by additive span(1): erase bit zero.
 squares=set()
 for i,(a,b) in enumerate(rows):
  for x in range(q):
   for y in range(x+1,q):
    ai=a^inv(x^y);bi=b^(mul(inv(x^y),x)>>1);j=rowid[ai,bi]
    squares.add((min(i,j),max(i,j),x,y))
 assert len(squares)==N*q*(q-1)//4
 basis={}
 for i,j,x,y in squares:
  eq=(1<<(i*q+x))^(1<<(i*q+y))^(1<<(j*q+x))^(1<<(j*q+y))
  while eq:
   k=eq.bit_length()-1
   if k in basis:eq^=basis[k]
   else:basis[k]=eq;break
 # Canonical trace functional: low bit has ell(1)=1.
 B=[{} for _ in rows]
 for i,r in enumerate(rows):
  for x in range(q):B[i][point(r,x)]=(-1)**(mul(r[0],x)&1)
 for i in range(N):
  for j in range(N):assert sum(v*B[j].get(k,0) for k,v in B[i].items())==(q if i==j else 0)
 for _ in range(20):
  U=[rng.randrange(2) for _ in rows];V=[rng.randrange(2) for _ in rows]
  phi=[[U[i]^V[point(r,x)]^(mul(r[0],x)&1) for x in range(q)] for i,r in enumerate(rows)]
  assert all(phi[i][x]^phi[i][y]^phi[j][x]^phi[j][y]==1 for i,j,x,y in squares)
  assert sum(sum(1 if z==0 else -1 for z in row)**2 for row in phi)==N*q
 out.append(dict(q=q,rows=N,squares=len(squares),homogeneousNullity=N*q-len(basis),gaugeDimension=2*N-1,orthogonality=True,randomGaugeLabelings=20))
report={'status':'PASS','checks':out,'scope':'Exact finite square incidence, rank, orthogonality and gauge-label tests. Finite checks do not prove eventual classification or external character-sum inputs.'}
Path(__file__).with_name('check-results.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print(json.dumps(report,indent=2))
