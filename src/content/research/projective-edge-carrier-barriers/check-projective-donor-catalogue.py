# SPDX-License-Identifier: MIT
from pathlib import Path
from itertools import combinations
from collections import defaultdict,Counter
import json
here=Path(__file__).resolve().parent
def chi(x,p):return 0 if x%p==0 else (1 if pow(x%p,(p-1)//2,p)==1 else -1)
def normal(t,p):
 c=next(x for x in t if x%p);return tuple(x*pow(c,-1,p)%p for x in t)
results=[]
for p in (5,7,11,13,17):
 mats={normal((a,b,c),p) for a in range(p) for b in range(p) for c in range(p) if (a*a+b*c)%p};points=range(p+1);edges=list(combinations(points,2));loads=Counter();types=Counter();mass=0
 for a,b,c in mats:
  def h(x):
   if x==p:return p if c==0 else a*pow(c,-1,p)%p
   den=(c*x-a)%p;return p if den==0 else (a*x+b)*pow(den,-1,p)%p
  assert all(h(h(x))==x for x in points)
  block={tuple(sorted((x,h(x)))) for x in points if h(x)!=x};s=chi(a*a+b*c,p);assert len(block)==(p-s)//2;types[s]+=1;mass+=len(block)
  for e,f in combinations(sorted(block),2):loads[tuple(sorted((e,f)))]+=1
 assert types[1]==p*(p+1)//2 and types[-1]==p*(p-1)//2
 for e,f in combinations(edges,2):
  assert loads[tuple(sorted((e,f)))]==(len(set(e+f))==4)
 # exact quadratic-sign type in finite chart
 tests=0
 for e,f in combinations(list(combinations(range(p),2)),2):
  if len(set(e+f))<4:continue
  z=1
  for x in e:
   for y in f:z=z*(x-y)%p
  es=set(e+f)
  for a,b,c in mats:
   def hh(x):
    den=(c*x-a)%p;return p if den==0 else (a*x+b)*pow(den,-1,p)%p
   if hh(e[0])==e[1] and hh(f[0])==f[1]:assert chi(a*a+b*c,p)==chi(z,p);tests+=1;break
  else:raise AssertionError('missing involution')
 results.append({'p':p,'involutions':len(mats),'split':types[1],'nonsplit':types[-1],'totalIncidences':mass,'physicalEdges':len(edges),'allEdgePairs':len(edges)*(len(edges)-1)//2,'finiteCrossratioTests':tests})
(here/'finite-involution-check.json').write_text(json.dumps({'status':'PASS','checks':results,'scope':'Every involution, full block, edge-pair uniqueness and finite-chart quadratic sign for five prime orders; no asymptotic spectral or random-thinning theorem checked.'},indent=2),encoding='utf8')
print(json.dumps(results))
