"""Complete pure-triple spectrum on a real SPLIT nodal cubic.

Model group R* = R(additive log) x C2. Compact acnodal curves and smooth
elliptic curves are OUTSIDE this theorem. Every0..maximum(n) occurs.
Rational projective witnesses are returned with polynomial bit height.
"""
from fractions import Fraction
from math import gcd
from itertools import combinations
import argparse
from cuspidal_triple_spectrum import maximum as cusp_max,construct as cusp_construct

def maximum(n):return cusp_max(n)+int(n>=6 and n%8 in (0,6))

def construct_group(n,t):
    if not 0<=t<=maximum(n):raise ValueError('outside exact split-nodal spectrum')
    if t<=cusp_max(n):return [(x,0) for x in cusp_construct(n,t)]
    m=n//2;a=m if m%2 else m-1;b=n-a
    assert a%2==b%2==1
    return [(x,0) for x in range(-(a//2),a//2+1)]+[(x,1) for x in range(-(b//2),b//2+1)]

def projective_point(tag):
    exponent,parity=tag
    u=Fraction((-1)**parity)*(Fraction(2)**exponent)
    r,s=u.numerator,u.denominator
    p=(4*r*s*(s-r),4*r*s*(s+r),(s-r)**3)
    d=gcd(*p);p=tuple(x//d for x in p)
    return tuple(-x for x in p) if next(x for x in p if x)<0 else p

def group_triples(a):
    return sum(x[0]+y[0]+z[0]==0 and (x[1]+y[1]+z[1])%2==0 for x,y,z in combinations(a,3))

def pair_rank_bound(b,a):
    h=a//2
    if a%2:
        v=max(0,b-h-1)
        return b*(b-1)//2-v*v//2
    v=max(0,b-h)
    return b*(b-1)//2-v*(v-1)//2

def det(p,q,r):
    return p[0]*(q[1]*r[2]-q[2]*r[1])-p[1]*(q[0]*r[2]-q[2]*r[0])+p[2]*(q[0]*r[1]-q[1]*r[0])

def selftest(limit=22):
    checked=0;algebra=0
    for n in range(limit+1):
        assert maximum(n)==max(cusp_max(a)+pair_rank_bound(n-a,a) for a in range(n+1))
        for t in range(maximum(n)+1):
            a=construct_group(n,t)
            assert len(a)==len(set(a))==n
            assert group_triples(a)==t,(n,t,a)
            pts=[projective_point(x) for x in a]
            assert len(set(pts))==n
            for i,j,k in combinations(range(n),3):
                z=(a[i][0]+a[j][0]+a[k][0]==0 and (a[i][1]+a[j][1]+a[k][1])%2==0)
                assert (det(pts[i],pts[j],pts[k])==0)==z
                algebra+=1
            checked+=1
    return {'all-model-parameter-tests':checked,'exact_projective_triple_identities':algebra}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--n',type=int)
    p.add_argument('--t',type=int)
    p.add_argument('--selftest',action='store_true')
    a=p.parse_args()
    if a.selftest:print(selftest())
    if a.n is not None:
        print({'maximum':maximum(a.n),'profile_count':maximum(a.n)+1})
        if a.t is not None:print([projective_point(x) for x in construct_group(a.n,a.t)])
