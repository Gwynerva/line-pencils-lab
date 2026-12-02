# SPDX-License-Identifier: MIT
"""Exact finite intersection, cocycle and additive-completion checks.

Run with Python 3; only the standard library is needed. The output covers
the listed small fields, not an asymptotic onset or a missing mixed catalogue.
"""

# SPDX-License-Identifier: MIT
from itertools import combinations, permutations, product
from random import Random
import json
from pathlib import Path
r=Random(882173); counterexamples=[]; additive=[]
for p in (3,5,7,11,13):
 points=[(x,y) for x in range(1,p) for y in range(p)]
 ordinary=[[[v for v in points if (v[1]+t*v[0])%p==b] for b in range(p)] for t in range(p-1)]
 exceptional=[[(x,x) for x in range(1,p)]]+ [[(c,y) for y in range(p) if y!=c] for c in range(1,p)]
 classes=ordinary+[exceptional]
 assert all(len(B)==p-1 for cls in classes for B in cls)
 assert all(set(v for B in cls for v in B)==set(points) and sum(map(len,cls))==len(points) for cls in classes)
 miss={}
 for i,j in combinations(range(p),2):
  P=[]
  for B in classes[i]:
   sizes=[len(set(B)&set(D)) for D in classes[j]]
   assert all(x<=1 for x in sizes) and sizes.count(0)==1
   P.append(sizes.index(0))
  assert len(set(P))==p
  miss[i,j]=P;miss[j,i]=[P.index(x) for x in range(p)]
 for i in range(p):miss[i,i]=list(range(p))
 bad=sum(miss[i,j][miss[0,i][a]]!=miss[0,j][a] for i,j in product(range(p),repeat=2) for a in range(p))
 assert bad>0
 counterexamples.append({'p':p,'cocycleFailures':bad})
 for trial in range(12):
  sigma=list(range(p));r.shuffle(sigma); g=[r.randrange(p) for _ in range(p-1)]
  fs=[[(a*sigma[t]+g[t])%p for t in range(p-1)] for a in range(p)]
  star=[-sum(f)%p for f in fs]
  for i,j in combinations(range(p),2):
   ds={(fs[j][t]-fs[i][t])%p for t in range(p-1)}
   assert len(ds)==p-1
   missing=(set(range(p))-ds).pop()
   assert missing==(-sum(fs[j][t]-fs[i][t] for t in range(p-1)))%p
   assert (star[j]-star[i])%p==missing
  additive.append([p,trial])
out={'status':'PASS','nonextendibleFamilies':counterexamples,'commonAdditiveCompletions':len(additive),'scope':'Exact finite intersection and missing-permutation checks, not a proof of Bruck or existence of a conditional mixed catalogue.'}
Path(__file__).with_name('long-class-completion-results.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8');print(json.dumps(out))

# SPDX-License-Identifier: MIT
from itertools import combinations,product
import json
from pathlib import Path
out=[]
for q,poly in [(4,7),(8,11)]:
 def mul(a,b):
  z=0
  while b:
   if b&1:z^=a
   b>>=1;a<<=1
   if a&q:a^=poly
  return z
 points=[(x,y) for x in range(1,q) for y in range(q)]
 ordinary=[[[v for v in points if v[1]^mul(t,v[0])==b] for b in range(q)] for t in range(q) if t!=1]
 exceptional=[[(x,x) for x in range(1,q)]]+[[(c,y) for y in range(q) if y!=c] for c in range(1,q)]
 classes=ordinary+[exceptional];miss={}
 for i,j in combinations(range(q),2):
  P=[]
  for B in classes[i]:
   sizes=[len(set(B)&set(D)) for D in classes[j]]
   assert all(x<=1 for x in sizes) and sizes.count(0)==1;P.append(sizes.index(0))
  assert len(set(P))==q;miss[i,j]=P;miss[j,i]=[P.index(x) for x in range(q)]
 for i in range(q):miss[i,i]=list(range(q))
 bad=sum(miss[i,j][miss[0,i][a]]!=miss[0,j][a] for i,j in product(range(q),repeat=2) for a in range(q));assert bad
 fs=[[mul(a,t)^mul(t,t)^1 for t in range(q-1)] for a in range(q)]
 star=[]
 for f in fs:
  z=0
  for x in f:z^=x
  star.append(z)
 for i,j in combinations(range(q),2):
  ds={fs[j][t]^fs[i][t] for t in range(q-1)};assert len(ds)==q-1
  assert (set(range(q))-ds).pop()==star[i]^star[j]
 out.append({'q':q,'nonextensionCocycleFailures':bad,'commonAdditiveCompletion':'PASS'})
p=Path(__file__).with_name('long-class-completion-results.json');data=json.loads(p.read_text(encoding='utf-8'));data['binaryFieldChecks']=out;p.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8');print(json.dumps(out))
