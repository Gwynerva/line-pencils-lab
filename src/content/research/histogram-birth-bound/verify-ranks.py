"""Check sharp support threshold on rational representatives for consecutive rich ranks."""
from collections import Counter
from itertools import combinations
from math import comb,gcd

from random import Random



def witness(J,join):
    rng=Random(6100+J)
    t=(J+3)//2
    for _ in range(20):
        carriers=[(i,-1,rng.randrange(1,10**10)) for i in range(1,J+1)]
        big=carriers[-t:]
        marked={join(l,p) for l,p in combinations(big,2)}
        for k,line in enumerate(carriers[:-t],3):
            marked.update(join(line,p) for p in big[-k:])
        for i,(a,b,c) in enumerate(big):
            desired=J-t+3+i
            on=sum(a*x+b*y+c*z==0 for x,y,z in marked)
            for _ in range(desired-on):
                x=rng.randrange(10**10,10**12)
                marked.add((x,a*x+c,1))
        assert len(marked)==(J+3)**2//4
        multiplicities=Counter(join(a,b) for a,b in combinations(marked,2))
        if Counter(m for m in multiplicities.values() if m>=3)==Counter(comb(k,2) for k in range(3,J+3)):
            return len(marked)
    raise AssertionError('no generic choice found')


def join(a,b):
    v = tuple(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3))
    d = gcd(*v)
    assert d
    if next(t for t in v if t) < 0:
        d = -d
    return tuple(t//d for t in v)


if __name__ == '__main__':
    print([witness(J, join) for J in range(2, 13)])
