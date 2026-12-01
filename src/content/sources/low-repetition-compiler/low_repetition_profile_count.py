"""ALL-n exact b/c count of ALL rich profiles with repetition excess<=3.

Repetition excess is #carriers minus #distinct positive lengths. Uses a
finite-dimensional aggregate recurrence, never enumerates growing-n
partitions or incidence types. See proofs/low-repetition-complete-compiler.md.
"""
from functools import lru_cache
from collections import Counter
from math import isqrt
import argparse
import sys

def repeat_excess(q):return len(q)-len(set(q))

def one_big_min(q):
    a=sum(x==2 for x in q)
    big=[x for x in q if x>=3]
    assert len(big)<=1
    K=big[0] if big else 0
    if not K and not a:return int(bool(q))
    # K*t+C(t,2)>=a, with exact integer correction after a square root.
    t=max(0,(isqrt((2*K-1)**2+8*a)-(2*K-1))//2)
    while K*t+t*(t-1)//2<a:t+=1
    while t and K*(t-1)+(t-1)*(t-2)//2>=a:t-=1
    return K+t

@lru_cache(None)
def minimum(q):
    """Proved exact BOTH b,c minimum; positive tuple, excess at most3."""
    q=tuple(sorted(q,reverse=True))
    assert all(x>0 for x in q) and repeat_excess(q)<=3
    if not q:return 0
    r=len(q);k=q[0]
    if k>=r-1:
        return k+minimum(tuple(x-1 for x in q[1:] if x>1))
    if q[-1]==1:return minimum(q[:-1])
    big=sum(x>=3 for x in q)
    if big<=1:return one_big_min(q)
    assert q[-1]==2 and k==r-2 and r>=5
    # Existing uncovered pair makes this carrier free to add in BOTH models.
    return minimum(q[:-1])

def finite_parts(k,length,minpart):
    if length==0:
        yield ()
        return
    for a in range(minpart,k+1):
        for p in finite_parts(a,length-1,minpart):yield (a,)+p

@lru_cache(None)
def short_base(v,k,length,e,budget):
    assert length<=6 and k<length-1
    # Here k<=4. This is an absolute finite preparation, not a growing input.
    return sum(bool(q) and max(q)==k and repeat_excess(q)==e and minimum(q)<=budget
               for q in finite_parts(k,length,v))

@lru_cache(None)
def T(v,k,length,e,budget):
    """Exact max k, exact length, exact excess, min>=v, minpoints<=budget."""
    if min(k,length,e,budget)<0 or e>3:return 0
    if length==0:return int(k==0 and e==0)
    if k<v or k>budget or e>=length or length-e>k-v+1:return 0
    if k==1:return int(v==1 and e==length-1 and budget>=1)
    if k>=length-1:
        total=0
        a_values=(0,) if v>=2 else range(min(length-1,e+1)+1)
        for a in a_values:
            child_length=length-1-a
            child_e=e-max(a-1,0)
            child_v=max(1,v-1)
            total+=P(child_v,max(0,k-2),child_length,child_e,budget-k)
            if k-1>=1:
                total+=T(child_v,k-1,child_length,child_e-1,budget-k)
        return total
    if length<=6:return short_base(v,k,length,e,budget)
    if v>=3:return 0  # min>=3 would force max>=length-1.
    total=T(v+1,k,length,e,budget)
    for a in range(1,min(length-1,e+1)+1):
        total+=T(v+1,k,length-a,e-a+1,budget)
    return total

@lru_cache(None)
def P(v,k,length,e,budget):
    """Cumulative maximum bound, other parameters exact."""
    if min(k,length,e,budget)<0 or e>3:return 0
    if length==0:return int(e==0)
    if k==0:return 0
    if k>budget:return P(v,budget,length,e,budget)
    return P(v,k-1,length,e,budget)+T(v,k,length,e,budget)

def count(n,excess=3):
    if n<0:return 0
    if not 0<=excess<=3:raise ValueError('proved only for excess0..3')
    sys.setrecursionlimit(max(sys.getrecursionlimit(),50*n+500))
    return 1+sum(P(3,n,l,e,n) for e in range(excess+1) for l in range(1,n+e+1))

def selftest(maxrank=7,maxlength=9,maxbudget=12):
    by={}
    types=0
    for l in range(1,maxlength+1):
        for q in finite_parts(maxrank,l,1):
            e=repeat_excess(q)
            if e>3:continue
            types+=1;n=minimum(q);k=max(q);mn=min(q)
            for v in range(1,min(3,mn)+1):
                by[(v,k,l,e,n)]=by.get((v,k,l,e,n),0)+1
    states=0
    for v in (1,2,3):
        for k in range(1,maxrank+1):
            for l in range(1,maxlength+1):
                for e in range(4):
                    expected=0
                    for n in range(maxbudget+1):
                        expected+=by.get((v,k,l,e,n),0)
                        actual=T(v,k,l,e,n)
                        assert actual==expected,(v,k,l,e,n,actual,expected)
                        states+=1
    return {'kernel_types':types,'aggregate_states':states,'Tstates':T.cache_info().currsize,'Pstates':P.cache_info().currsize}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--n',type=int)
    p.add_argument('--excess',type=int,default=3)
    p.add_argument('--selftest',action='store_true')
    a=p.parse_args()
    if a.selftest:print(selftest())
    if a.n is not None:print(count(a.n,a.excess))
