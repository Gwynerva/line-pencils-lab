# SPDX-License-Identifier: MIT
"""Independent exact geometry, flow and scalar checks for the stated subclass."""
from collections import deque
from functools import lru_cache
from itertools import combinations
from math import comb
from random import Random
from count_c_three_net_profiles import maximum_b_matching, count_profiles


def flow(rows, cols):
    n=len(rows); m=len(cols); sink=n+m+1
    cap=[[0]*(sink+1) for _ in range(sink+1)]
    for i,x in enumerate(rows):
        cap[0][i+1]=x
        for j in range(m): cap[i+1][n+1+j]=1
    for j,x in enumerate(cols): cap[n+1+j][sink]=x
    answer=0
    while True:
        prev=[-1]*(sink+1); prev[0]=0; queue=deque([0])
        while queue and prev[sink]<0:
            u=queue.popleft()
            for v,c in enumerate(cap[u]):
                if c and prev[v]<0: prev[v]=u; queue.append(v)
        if prev[sink]<0:return answer
        v=sink
        while v:
            u=prev[v]; cap[u][v]-=1; cap[v][u]+=1; v=u
        answer+=1


def trim(p):
    while len(p)>1 and not p[-1]:p.pop()
    return p


def divide(a,b):
    a=a[:]; q=[0]*max(1,len(a)-len(b)+1)
    while len(a)>=len(b) and any(a):
        k=len(a)-len(b); c=a[-1]; q[k]=c
        for i,v in enumerate(b):a[k+i]-=c*v
        trim(a)
    assert not any(a)
    return trim(q)


@lru_cache(None)
def cyclotomic(n):
    p=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:p=divide(p,list(cyclotomic(d)))
    return tuple(p)


def geometry(t):
    n=29*t; modulus=cyclotomic(n)
    def reduce(p):
        p=p[:]
        while len(p)>=len(modulus):
            c=p[-1]; k=len(p)-len(modulus)
            if c:
                for i,v in enumerate(modulus):p[k+i]-=c*v
            trim(p)
        return tuple(p)
    def root_sum(exponents):
        p=[0]*n
        for a in exponents:p[a%n]+=1
        return reduce(p)
    def mul(a,b):
        p=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):p[i+j]+=x*y
        return reduce(p)
    labels=[(i,j,(-i-j)%t) for i in range(t) for j in range(t)]
    exps=[(t+29*i,5*t+29*j,-6*t-29*(i+j)) for i,j,_ in labels]
    pts=[root_sum(e) for e in exps]; bars=[root_sum([-a for a in e]) for e in exps]
    assert len(set(pts))==t*t
    hits=0
    for a,b,c in combinations(range(t*t),3):
        terms=[mul(pts[b],bars[c]),mul(bars[b],pts[c]),mul(pts[a],bars[c]),mul(bars[a],pts[c]),mul(pts[a],bars[b]),mul(bars[a],pts[b])]
        total=[0]*max(map(len,terms))
        for sign,p in zip([1,-1,-1,1,1,-1],terms):
            for i,v in enumerate(p):total[i]+=sign*v
        collinear=not any(reduce(total))
        expected=any(labels[a][k]==labels[b][k]==labels[c][k] for k in range(3))
        assert collinear==expected,(t,a,b,c)
        hits+=collinear
    assert hits==3*t*comb(t,3)
    return hits


rng=Random(3112026)
for _ in range(500):
    t=rng.randrange(1,8); rows=[rng.randrange(t+1) for _ in range(t)]; cols=[rng.randrange(t+1) for _ in range(t)]
    assert maximum_b_matching(rows,cols)==flow(rows,cols)
values={8:0,9:1,10:2,11:4,16:50,36:35872}
for n,v in values.items():assert count_profiles(n)==v,(n,v)
print('PASS 500 independent max-flow comparisons and 6 subclass count checks')
for t in range(3,7):print('PASS exact cyclotomic geometry t=',t,'collinear triples=',geometry(t))
