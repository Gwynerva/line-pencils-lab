"""Independent integer determinant verification; reads saved witnesses only."""
import json
from pathlib import Path
from itertools import combinations
from math import gcd
from functools import reduce

def det(a,b,c):
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def meet(a,b):
    p=(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
    g=reduce(gcd,p)
    assert g
    p=tuple(x//g for x in p)
    return p if next(x for x in p if x)>0 else tuple(-x for x in p)
def check(lines,high):
    assert len(set(tuple(a) for a in lines))==len(lines)
    points=set(meet(a,b) for a,b in combinations(lines,2))
    inc={p:set(i for i,a in enumerate(lines) if sum(x*y for x,y in zip(p,a))==0) for p in points}
    assert {frozenset(v) for v in inc.values() if len(v)>2}=={frozenset(e) for e in high}
    bad=[(a,b,c) for a,b,c in combinations(points,3) if det(a,b,c)==0 and not(inc[a]&inc[b]&inc[c])]
    return points,inc,bad

if __name__=='__main__':
    data=json.loads(Path(__file__).with_name('six-carriers-certificates.json').read_text())
    for name,row in data.items():
        pts,inc,bad=check(row['lines'],row['groups'])
        assert not bad,(name,bad)
    print('Independent saved-witness check PASS:',len(data),'types')
    # Non-Fano: dualize the seven real points of a complete quadrangle and its diagonals.
    lines=[(1,0,0),(0,1,0),(0,0,1),(1,1,1),(1,1,0),(1,0,1),(0,1,1)]
    points=set(meet(a,b) for a,b in combinations(lines,2))
    high=[tuple(i for i,a in enumerate(lines) if sum(x*y for x,y in zip(p,a))==0) for p in points]
    high=[e for e in high if len(e)>2]
    pts,inc,bad=check(lines,high)
    print('Non-Fano high groups:',high,'extra collinear triples:',bad)
