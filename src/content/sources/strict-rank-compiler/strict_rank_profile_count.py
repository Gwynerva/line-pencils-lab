"""Exact all-n count of rich profiles with NO repeated rank, for BOTH b,c.

Whole-class compiler, not a full b/c calculator. Its constant-size
Barnes--Savage variant counts strict partitions, without profile listing.
See proofs/strict-rank-complete-compiler.md. No asymptotic cutoff.
"""
from functools import lru_cache
from math import comb
import argparse
import sys

@lru_cache(None)
def F(v,N,k,length,slack):
    if min(N,k,length,slack)<0:return 0
    if N==0:return 1
    if length==0 or k<v:return 0
    normalized_k=min(k,N)
    normalized=(v,N,normalized_k,min(length,N,max(0,normalized_k-v+1)),min(slack,N))
    if normalized!=(v,N,k,length,slack):return F(*normalized)
    childN=N-k-length+1
    childS=slack+length-k-1
    childK=max(0,k-2)
    if v>=2:
        child=F(v-1,childN,childK,length-1,childS)-F(v-1,childN,childK,length-2,childS)
    else:
        # At most ONE part1 disappears in a strict partition.
        child=F(1,childN,childK,length-1,childS)-F(1,childN,childK,length-3,childS)
    return F(v,N,k-1,length,slack)+F(v,N,k,length-1,slack)-F(v,N,k-1,length-1,slack)+child

def count(n):
    if n<0:return 0
    sys.setrecursionlimit(max(sys.getrecursionlimit(),40*n+200))
    return 1+sum(F(3,S,2*n,2*n,2*n-S) for S in range(1,2*n+1))

def nw_slack(q):
    q=sorted(q,reverse=True)
    if not q:return 0
    durfee=sum(x>=j+1 for j,x in enumerate(q))
    acc=0;ans=0
    for j in range(1,durfee+1):
        acc+=sum(x>=j for x in q)-q[j-1]
        ans=max(ans,j-acc)
    return ans

def pair_min_points(q):
    S=sum(q);d=nw_slack(q);d+=(S-d)%2
    return (S+d)//2

def distinct_peel_min(q):
    q=tuple(sorted(q))
    if len(set(q))!=len(q) or any(x<=0 for x in q):raise ValueError('positive strict lengths required')
    total=0
    while q:
        r=len(q);long=[x for x in q if x>=r-1];short=[x for x in q if x<r-1]
        assert long
        L=len(long);total+=sum(long)-comb(L,2)
        q=tuple(x-L for x in short if x>L)
    return total

def strict_parts(N,high=None):
    if N==0:yield ();return
    high=min(N,high if high is not None else N)
    for a in range(high,0,-1):
        for p in strict_parts(N-a,a-1):yield (a,)+p

def selftest(maxmass=15):
    checked=0;peels=0
    for N in range(maxmass+1):
        parts=list(strict_parts(N))
        for q in parts:
            if q:
                assert distinct_peel_min(q)==pair_min_points(q),(q,distinct_peel_min(q),pair_min_points(q))
                peels+=1
        for v in (1,2,3):
            stats=[(max(q,default=0),len(q),nw_slack(q)) for q in parts if all(x>=v for x in q)]
            for k in range(N+1):
                for length in range(N+1):
                    for slack in range(N+1):
                        expected=sum(a<=k and b<=length and c<=slack for a,b,c in stats)
                        actual=F(v,N,k,length,slack)
                        assert actual==expected,(v,N,k,length,slack,actual,expected)
                        checked+=1
    return {'strict_slack_states':checked,'independent_minimum_identities':peels,'cache_states':F.cache_info().currsize}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--n',type=int)
    parser.add_argument('--selftest',type=int)
    args=parser.parse_args()
    if args.selftest is not None:print(selftest(args.selftest))
    if args.n is not None:print(count(args.n))
