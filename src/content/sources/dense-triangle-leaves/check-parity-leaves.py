# SPDX-License-Identifier: MIT
"""Independent finite parity-leave checks, not an effective asymptotic onset."""
from itertools import combinations
from functools import lru_cache
import json

def matching(edges,vertices):
    @lru_cache(None)
    def go(remaining):
        if not remaining:return 0
        v=remaining[0];rest=remaining[1:];best=go(rest)
        for w in rest:
            if tuple(sorted((v,w))) in edges:best=max(best,1+go(tuple(u for u in rest if u!=w)))
        return best
    return go(tuple(vertices))

graphs=0;subleaves=0
for n in range(2,6):
    universe=list(combinations(range(n),2));parities=[]
    for mask in range(1<<len(universe)):
        odd=0
        for i,(u,v) in enumerate(universe):
            if mask>>i&1:odd^=(1<<u)|(1<<v)
        parities.append(odd)
    for G in range(1<<len(universe)):
        odd=parities[G];O=[i for i in range(n) if odd>>i&1];edge_set={e for i,e in enumerate(universe) if G>>i&1};c=G.bit_count()%3
        base=len(O)-matching(edge_set,O) if O else (0 if c==0 else 4 if c==1 else 5)
        bound=base+(c-base)%3;best=100;L=G
        while True:
            if parities[L]==odd and L.bit_count()%3==c:best=min(best,L.bit_count());subleaves+=1
            if L==0:break
            L=(L-1)&G
        assert best>=bound
        graphs+=1
complete=[]
for n in range(3,8):
    edges=list(combinations(range(n),2));lookup={e:i for i,e in enumerate(edges)}
    triangles=[sum(1<<lookup[e] for e in combinations(t,2)) for t in combinations(range(n),3)]
    @lru_cache(None)
    def packing(mask):
        return max([0]+[1+packing(mask^t) for t in triangles if t&mask==t])
    M=len(edges);actual=M-3*packing((1<<M)-1);s=n if n%2==0 else 0;c=M%3
    predicted=(s//2+(c-s//2)%3) if s else (0 if c==0 else 4 if c==1 else 5)
    assert actual==predicted
    complete.append(dict(n=n,minimumTriangleLeave=actual))
print(json.dumps(dict(status='PASS',allGraphsThrough5=graphs,compatibleParitySubleaveChecks=subleaves,completeGraphs=complete,scope='Universal parity lower bound and finite complete-graph examples; not a numerical onset or a test of the external dense decomposition theorem.'),indent=2))
