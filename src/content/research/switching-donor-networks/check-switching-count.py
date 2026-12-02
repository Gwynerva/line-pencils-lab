# SPDX-License-Identifier: MIT
"""Independent finite checks; no design existence or treewidth runtime claim."""
from itertools import product,combinations_with_replacement
from fractions import Fraction
from random import Random
from pathlib import Path
import json
rng=Random(20261202)
def demands(n,U):
    for v in combinations_with_replacement(range(U+1),n):yield tuple(reversed(v))
cut_cases=0
for _ in range(120):
    n=rng.randrange(2,5);E=[(u,v,rng.randrange(1,3)) for u in range(n) for v in range(n) if u!=v and rng.random()<.25]
    c=[rng.randrange(4) for _ in range(n)]
    images=[]
    for t in product(*(range(m+1) for u,v,m in E)):
        F=c.copy()
        for (u,v,m),x in zip(E,t):F[u]-=x;F[v]+=x
        images.append(F)
    for H in demands(n,4):
        feasible=any(all(f>=h for f,h in zip(F,H)) for F in images)
        cut=max(sum(H[i]-c[i] for i in range(n) if mask>>i&1)-sum(m for u,v,m in E if not(mask>>u&1) and mask>>v&1) for mask in range(1<<n))
        assert feasible==(cut==0)
        cut_cases+=1

def choose(n,k):
    import math
    return math.comb(n,k) if 0<=k<=n else 0
def determinant(A):
    A=[list(map(Fraction,r)) for r in A];out=Fraction(1)
    for i in range(len(A)):
        j=next((j for j in range(i,len(A)) if A[j][i]),None)
        if j is None:return 0
        if j!=i:A[i],A[j]=A[j],A[i];out=-out
        p=A[i][i];out*=p
        for j in range(i+1,len(A)):
            q=A[j][i]/p
            for k in range(i+1,len(A)):A[j][k]-=q*A[i][k]
    assert out.denominator==1
    return out.numerator
def D(F):
    n=len(F);B=list(reversed(F))
    return determinant([[choose(B[i]+1,j-i+1) for j in range(n)] for i in range(n)])
neighbor_cases=0
for _ in range(100):
    n=rng.randrange(1,5);m=rng.randrange(1,5)
    A=sorted((rng.randrange(4) for _ in range(n)),reverse=True)
    B=sorted((rng.randrange(4) for _ in range(n)),reverse=True)
    C=sorted((rng.randrange(2) for _ in range(n)),reverse=True)
    F=[[C[k]+(m-t)*A[k]+t*B[k] for k in range(n)] for t in range(m+1)]
    actual=sum(any(all(h<=f for h,f in zip(H,v)) for v in F) for H in demands(n,max(v[0] for v in F)))
    formula=sum(D(v) for v in F)-sum(D([min(x,y) for x,y in zip(a,b)]) for a,b in zip(F,F[1:]))
    assert actual==formula,(F,actual,formula)
    neighbor_cases+=1

weighted_pairs=0
for n in range(5,11):
    for _ in range(8):
        p={(x,y):Fraction(rng.randrange(2,8),10) for x in range(n) for y in range(x+1,n)}
        def edge(x,y):return p[tuple(sorted((x,y)))]
        s=[sum(edge(x,y) for y in range(n) if y!=x) for x in range(n)];total=sum(p.values())
        def f(x,y,z):return (edge(x,y)+edge(x,z)+edge(y,z))/(n-4)-(s[x]+s[y]+s[z])/((n-4)*(n-3))+2*total/((n-4)*(n-3)*(n-2))
        for x,y in p:
            assert sum(f(x,y,z) for z in range(n) if z not in [x,y])==p[x,y]
            weighted_pairs+=1
result=dict(status='PASS',cut_vs_exhaustive_integral_flow_cases=cut_cases,neighbor_union_vs_exhaustive_histograms=neighbor_cases,weighted_triangle_identity_pairs=weighted_pairs,scope='Finite exact counting identities only. Does not verify asymptotic donor existence, primary triangle-decomposition inputs, or an implementation of the treewidth aggregate counter.')
Path(__file__).with_name('check-results.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
