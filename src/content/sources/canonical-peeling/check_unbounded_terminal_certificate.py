"""Verify the polynomial certificate-terminal coin aggregate and transfer."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path
import json


def rho(w):
    q=0
    while comb(q,2)<w:q+=1
    return q


def seed(k):
    mass=sum(x for x in k if x>=3)
    energy=sum(comb(x,2) for x in k if x>=3)
    return max(mass,rho(energy+k.count(2)),int(bool(k)))


def certificate(k):
    cost=0;k=tuple(k)
    while k:
        r=len(k);length=sum(x>=r-1 for x in k)
        if not length:break
        cost+=sum(x for x in k if x>=r-1)-comb(length,2)
        k=tuple(x-length for x in k if length<x<r-1)
    return cost+seed(k)


def check():
    n=12
    @lru_cache(None)
    def high(lower,last):
        rows=[Counter() for _ in range(n//3+1)]
        rows[0][(0,0)]=1
        for value in range(max(3,lower),last+1):
            for h in range(1,len(rows)):
                for (s,e),ways in list(rows[h-1].items()):
                    s1=s+value;e1=e+comb(value,2)
                    if s1<=n and e1<=comb(n,2):rows[h][s1,e1]+=ways
        return rows
    def terminal(r,lower,last):
        out=[0]*(n+1)
        for h,row in enumerate(high(lower,last)):
            if h>r:continue
            for p2 in range(r-h+1):
                p1=r-h-p2
                if p1 and not lower<=1<=last:continue
                if p2 and not lower<=2<=last:continue
                for (s,e),ways in row.items():
                    q=max(s,rho(e+p2),int(r>0))
                    if q<=n:out[q]+=ways
        return out
    @lru_cache(None)
    def rec(r,lower,upper):
        if not r:return (1,)+(0,)*n
        if upper<lower:return (0,)*(n+1)
        last=min(upper,r-2)
        out=terminal(r,lower,last)
        first=max(lower,r-1)
        if first>upper:return tuple(out)
        for length in range(1,r+1):
            shift=length*first-comb(length,2)
            if shift>n:continue
            factor=[0]*(n-shift+1);factor[0]=1
            for j in range(1,length+1):
                for t in range(j,len(factor)):factor[t]+=factor[t-j]
                power=upper-first+j
                for t in range(len(factor)-1,power-1,-1):factor[t]-=factor[t-power]
            kinds=max(0,min(length,last)-lower+1)
            for dying in range(r-length+1):
                ways=comb(dying+kinds-1,dying) if kinds else int(dying==0)
                if not ways:continue
                child=rec(r-length-dying,max(1,lower-length),last-length)
                for i,x in enumerate(factor):
                    if not x:continue
                    for j in range(n-shift-i+1):
                        out[shift+i+j]+=ways*x*child[j]
        return tuple(out)
    identities=lists=0
    for r in range(8):
        for lower in range(1,5):
            for upper in range(9):
                direct=[0]*(n+1)
                for k in combinations_with_replacement(range(lower,upper+1),r):
                    lists+=1;q=certificate(k)
                    if q<=n:direct[q]+=1
                assert rec(r,lower,upper)==tuple(direct),(r,lower,upper)
                identities+=1
    return dict(status='PASS',interval_identities=identities,enumerated_lists=lists,
                scope='all-terminal certificate mass/energy coin DP and canonical transfer; not scalar prefix')


if __name__=='__main__':
    result=check()
    Path(__file__).with_name('unbounded-terminal-certificate-verification.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))
