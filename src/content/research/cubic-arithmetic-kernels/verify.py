"""Exact finite checks of cubic numerical identities; Python standard library only.
New verification code; checks do not prove the unbounded structural theorems.
"""
from itertools import combinations, combinations_with_replacement, product


def check_group(moduli):
    g = list(product(*(range(q) for q in moduli)))
    pos = {x:i for i,x in enumerate(g)}
    n = len(g)
    def negsum(x,y):
        return tuple((-a-b)%q for a,b,q in zip(x,y,moduli))
    doubles = [pos[negsum(x,x)] for x in g]
    flex = sum(doubles[i] == i for i in range(n))
    pre = [doubles.count(i) for i in range(n)]
    triples = [sum(1<<i for i in c) for c in combinations(range(n),3)
               if negsum(g[c[0]],g[c[1]]) == g[c[2]]]
    states = []
    for mask in range(1<<n):
        d = mask.bit_count()
        t = sum(mask & x == x for x in triples)
        h = sum(bool(mask>>i&1 and mask>>doubles[i]&1) for i in range(n))
        e = sum(pre[i] for i in range(n) if mask>>i&1)
        w = t+h
        defect = sum(not (mask>>pos[negsum(g[i],g[j])]&1)
                     for i in range(n) if mask>>i&1
                     for j in range(n) if mask>>j&1)
        assert defect == 0 or defect >= d-1
        states.append((d,t,w,e))
    for mask,(d,t,w,e) in enumerate(states):
        expected = (n-d, (n*n-3*n+2*flex)//6-d*(n-1-d)/2+e/2-w,
                    (n*n+3*n+2*flex)//6-d*(n+1-d)/2-e/2-t, n-e)
        assert states[((1<<n)-1)^mask] == expected
    return len(states)


def check_top_strip(n):
    for d in range(14,n+1):
        vals=set()
        for a in combinations(range(n),d):
            w=sum(sum(c)%n==0 for c in combinations_with_replacement(a,3))
            vals.add(w)
        u=d*(d+3)//6+1
        low=(d*d+2*d+7)//6
        expected=({u} if n%d==0 else set())|({u-1} if d%3==0 and n%(3*d)==0 else set())
        assert {w for w in vals if w>low} == expected

if __name__ == '__main__':
    count=sum(check_group(q) for q in ((3,), (4,), (5,), (6,), (8,), (10,), (12,), (2,2), (2,4), (3,3)))
    for n in (14,15,16,17):
        check_top_strip(n)
    print(f'PASS: {count} subset states; complement, closure gap, and cyclic top strips.')
