from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb, factorial, gcd, prod


def cross(a,b):
    v=tuple(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3))
    g=gcd(*v)
    return tuple(x//g for x in v)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


left=[(x,0,1) for x in (2,11,39)]
right=[(x,1,1) for x in (3,17,101)]
links={(i,j):cross(left[i],right[j]) for i in range(3) for j in range(3) if i!=j}
carriers=[(0,1,0),(0,1,-1),*links.values()]
pappus=[cross(links[i,j],links[j,i]) for i,j in combinations(range(3),2)]
assert all(sum(dot(p,l)==0 for l in carriers)==2 for p in pappus)
assert dot(cross(*pappus[:2]),pappus[2])==0
assert not any(all(dot(p,l)==0 for p in pappus) for l in carriers)


def weight(n):
    r=5
    D=n-3*r+comb(r,2)
    edges=list(combinations(range(r),2))
    records=[]
    for s in range(2,r+1):
        price=1 if s==2 else comb(s-1,2)
        if price>D:
            continue
        for a in combinations(range(r),s):
            mask=sum(1<<edges.index(e) for e in combinations(a,2))
            records.append((mask,price,tuple((s-2 or 1)*(i in a) for i in range(r))))
    states=Counter({(0,0,(0,)*r):1})
    for mask,price,correction in records:
        step=Counter()
        for (used,cost,b),ways in states.items():
            if not used&mask and price+cost<=D:
                new_b=tuple(x+y for x,y in zip(b,correction))
                step[used|mask,cost+price,new_b]+=ways
        states.update(step)
    answer=Fraction()
    for (_,d,b),ways in states.items():
        if min(b)>=1:
            answer+=Fraction(ways*factorial(n),factorial(r)*factorial(D-d)*prod(factorial(x-1) for x in b))
    return answer


def brute(n):
    pairs=list(combinations(range(n),2))
    masks=[sum(1<<pairs.index(e) for e in combinations(c,2)) for c in combinations(range(n),3)]
    def extend(start,used,left):
        if not left:
            return 1
        return sum(extend(i+1,used|masks[i],left-1)
                   for i in range(start,len(masks)-left+1) if not used&masks[i])
    return extend(0,0,5)


for n in (7,8):
    assert weight(n)==brute(n)
    print("five triples on",n,"vertices:",weight(n))
print("Pappus collinearity detected between three unprescribed ordinary intersection points")
