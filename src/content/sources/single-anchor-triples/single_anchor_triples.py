"""Complete all-parameter b slice (one K-block, otherwise triples/pairs).

Bryant--Khodkar, Ars Combinatoria 55 (2000), 259--270, Figure 1.
"""
from math import comb
import argparse,json

def maximum_triples(n,k):
    if not 1<=k<=n:raise ValueError('require 1<=k<=n')
    m=n-k
    # First priority: every external edge can be used by an anchored triangle.
    if (m%2==0 and m<=k+1) or (m%2==1 and m<=k):
        return comb(m,2)
    a,b=k%6,n%6
    if k%2 and n%2:
        leave=(0 if b==5 else 5) if a==5 else (4 if b==5 else 0)
    elif not k%2 and not n%2:
        leave=m//2+((0 if a==4 else 1) if b==4 else (2 if a==4 else 0))
    elif k%2:
        leave=n//2+((0 if b==4 else 2) if a==5 else (1 if b==4 else 0))
    else:
        leave=k+((0 if b==5 else 2) if a==4 else (1 if b==5 else 0))
    available=comb(n,2)-comb(k,2)
    assert 0<=leave<=available and (available-leave)%3==0,(n,k,leave)
    return (available-leave)//3

LEAVE_TWICE=[
 [(1,-1,0),(0,2,0),(1,-1,0),(0,2,0),(1,-1,2),(0,2,2)],
 [(1,0,0),(0,0,0),(1,0,0),(0,0,0),(1,0,2),(0,0,8)],
 [(1,-1,0),(0,2,0),(1,-1,0),(0,2,0),(1,-1,2),(0,2,2)],
 [(1,0,0),(0,0,0),(1,0,0),(0,0,0),(1,0,2),(0,0,8)],
 [(1,-1,4),(0,2,4),(1,-1,4),(0,2,4),(1,-1,0),(0,2,0)],
 [(1,0,4),(0,0,10),(1,0,4),(0,0,10),(1,0,0),(0,0,0)],
]

def moments(residue,left,right):
    first=left+(residue-left)%6
    if first>right:return 0,0,0
    count=(right-first)//6+1
    return (count,count*first+3*count*(count-1),
            count*first*first+6*first*count*(count-1)+6*count*(count-1)*(2*count-1))

def layer_count(n):
    """Exact all-K count using at most twelve arithmetic progression sums."""
    total=0
    for residue in range(6):
        cut=n//2 if (n-residue)%2==0 else (n+1)//2
        s0,s1,s2=moments(residue,4,min(n,cut-1))
        a,b,c=LEAVE_TWICE[residue][n%6]
        numerator=-s2+(1-b)*s1+(n*n-(1+a)*n-c+6)*s0
        assert numerator%6==0
        total+=numerator//6
        s0,s1,s2=moments(residue,max(4,cut),n)
        numerator=s2+(1-2*n)*s1+(n*n-n+2)*s0
        assert numerator%2==0
        total+=numerator//2
    return total

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n',type=int)
    parser.add_argument('--anchor',type=int)
    args=parser.parse_args()
    if args.anchor is not None:
        top=maximum_triples(args.n,args.anchor)
        out={'n':args.n,'anchor':args.anchor,'triple_interval':[0,top],'profile_count':top+1}
    else:out={'n':args.n,'scope':'exactly one rich block of size>=4; all other rich blocks are triples',
              'profile_count':layer_count(args.n),'arithmetic_operations':'O(1), at most twelve progressions'}
    print(json.dumps(out,indent=2))
