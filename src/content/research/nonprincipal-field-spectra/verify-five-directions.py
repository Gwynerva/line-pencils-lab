"""Exact small profile field obstruction."""
from collections import Counter
from itertools import combinations, permutations



def matchings():
    edges=list(combinations(range(5),2))
    pairs=[frozenset((u,v)) for u,v in combinations(edges,2) if not set(u)&set(v)]
    covers={frozenset(c) for c in combinations(pairs,5) if len(set.union(*(set(p) for p in c)))==10}
    standard=frozenset(frozenset(e for e in edges if sum(e)%5==s) for s in range(5))
    orbit={frozenset(frozenset(tuple(sorted((p[i],p[j]))) for i,j in part)
                     for part in standard) for p in permutations(range(5))}
    assert covers==orbit and len(orbit)==6


def plus(x,y):
    return (x[0]+y[0],x[1]+y[1])


def minus(x,y):
    return (x[0]-y[0],x[1]-y[1])


def times(x,y):  # a*a=1-a
    return (x[0]*y[0]+x[1]*y[1],x[0]*y[1]+x[1]*y[0]-x[1]*y[1])


def product(p,q):
    return tuple(minus(times(p[(j+1)%3],q[(j+2)%3]),times(p[(j+2)%3],q[(j+1)%3]))
                 for j in range(3))


def field_example():
    z,one,a,negative=(0,0),(1,0),(0,1),(0,-1)
    points=[(z,z,one),(one,z,one),(z,one,one),(a,negative,one),(a,one,one)]
    for s in range(5):
        i,j=next(e for e in combinations(range(5),2) if sum(e)%5==s)
        points.append((minus(points[i][0],points[j][0]),minus(points[i][1],points[j][1]),z))
    lines=set()
    for i,j in combinations(range(10),2):
        l=product(points[i],points[j])
        assert any(x!=z for x in l)
        lines.add(frozenset(s for s,p in enumerate(points) if
                  plus(plus(times(l[0],p[0]),times(l[1],p[1])),times(l[2],p[2]))==z))
    assert Counter(map(len,lines))=={2:5,3:10,5:1}


if __name__ == '__main__':
    matchings()
    field_example()
