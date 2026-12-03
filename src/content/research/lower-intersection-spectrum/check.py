"""Exact finite checks for the lower intersection spectrum (standard library)."""
from fractions import Fraction as F
from math import comb, ceil
import json

def spoke(n, m):
    r=n-m
    options=[]
    for groups in range(1,r+1):
        if groups*(m-1)<r:continue
        q,a=divmod(r,groups)
        options.append((groups,a*comb(q+1,2)+(groups-a)*comb(q,2)))
    states={0:0};budget=comb(r,2)
    for _ in range(m):
        following={}
        for used,total in states.items():
            for groups,cost in options:
                if used+cost<=budget:
                    key=used+cost
                    following[key]=min(following.get(key,10**9),total+groups)
        states=following
    return 1+min(states.values())

def check():
    certificates={(13,5):(F(5,24),F(7,24),F(1,2)),
                  (14,5):(F(5,24),F(7,24),F(1,2)),
                  (14,6):(F(4,21),F(5,21),F(4,7)),
                  (15,6):(F(4,21),F(5,21),F(4,7)),
                  (16,6):(F(4,21),F(5,21),F(4,7))}
    exceptions=[];cases=0
    for n in range(13,36):
        for m in range(3,n-2):
            cases+=1
            mel=ceil(F(n*(n-1)+3*m+3,m+3))
            if max(spoke(n,m),mel)>=2*n-2:continue
            exceptions.append((n,m));a,b,c=certificates[n,m]
            assert b>=0 and c>=0
            for k in range(2,m+1):
                mel_k=1 if k==2 else 3-k
                hir_k=F(1) if k==2 else F(3,4) if k==3 else F(0) if k==4 else F(4-k)
                assert a*comb(k,2)+b*mel_k+c*hir_k<=1
            value=a*comb(n,2)+3*b+n*c
            assert ceil(value)>=2*n-2
    assert set(exceptions)==set(certificates)
    # The m=2 case is general position. The infinite-order portion is proved
    # algebraically in the article, not inferred from a finite numerical check.
    for n in range(13,36):assert comb(n,2)>=2*n-2
    print(json.dumps({"status":"PASS","finite_cases":cases,"range":[13,35],"LP_exceptions":exceptions}))
if __name__=="__main__":check()
