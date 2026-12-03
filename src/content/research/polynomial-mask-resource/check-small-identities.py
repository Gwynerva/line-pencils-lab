# SPDX-License-Identifier: MIT
"""Finite diagnostics, not a proof of the asymptotic resource theorems."""
from pathlib import Path
from itertools import product,combinations
import json,time
start=time.monotonic();out=[]
for p in [3,5,7]:
    slopes=list(product(range(p),repeat=2));ids={a:i for i,a in enumerate(slopes)};cols=3*len(slopes);piv={}
    for a,b in combinations(slopes,2):
        dx=(a[1]-b[1])%p;dy=(b[0]-a[0])%p;ev=[dx*dx%p,dx*dy%p,dy*dy%p];row=[0]*cols
        for j,c in enumerate(ev):row[3*ids[a]+j]=c;row[3*ids[b]+j]=-c%p
        for k in range(cols):
            if not row[k]:continue
            if k in piv:
                c=row[k];row=[(x-c*y)%p for x,y in zip(row,piv[k])]
            else:
                c=pow(row[k],-1,p);piv[k]=[x*c%p for x in row];break
    assert cols-len(piv)==6
    out.append({'p':p,'fullQuadraticSlopeCatalogueVariables':cols,'constraintRank':len(piv),'kernelDimension':6,'status':'PASS'})
halves=0
for p in [5,7,11,13,17,19]:
    representatives=[];seen=set()
    for a in range(1,p):
        if a not in seen:representatives.append(a);seen.update([a,-a%p])
    for bits in product([0,1],repeat=len(representatives)):
        T={(-a if b else a)%p for a,b in zip(representatives,bits)};points=[(a,a**3%p) for a in T];diffs=[]
        for x,y in product(points,repeat=2):
            if x!=y:diffs.append(((x[0]-y[0])%p,(x[1]-y[1])%p))
        assert len(diffs)==len(set(diffs))
        zero=sum((a+b+c)%p==0 for a,b,c in product(T,repeat=3));assert zero==(p*p-1)//8
        directions={((a*a+a*b+b*b)%p) for a,b in combinations(T,2)}
        assert 8*len(directions)>=3*p-13
        halves+=1
    out.append({'p':p,'skewHalfChoices':2**len(representatives),'cubicSidonEveryChoice':True,'orderedZeroSumFormula':'(p*p-1)/8','directionLowerBound':'d >= (3*p-13)/8','status':'PASS'})
report={'status':'PASS','seconds':time.monotonic()-start,'checks':out,'skewHalfSetsChecked':halves,'scope':'Exact finite linear algebra for quadratic normal-form dimension and exhaustive skew-half cubic Sidon/ordered-zero-sum identities at listed primes. Does not verify nilpotent recurrence, uniform growing-dimension bounds, arbitrary group-coset theorems or all asymptotic error estimates.'}
Path(__file__).with_name('small-identity-results.json').write_text(json.dumps(report,indent=2),encoding='utf8');print(json.dumps(report,indent=2))
