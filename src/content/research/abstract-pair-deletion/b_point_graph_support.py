"""Complete b support by point-pair deletion, optionally modulo graph isomorphism.

WL hashes are bucket keys ONLY; every identification uses exact isomorphism.
Histogram codes have base C(n,2)+1 and are added without carry on valid packings.
"""
import argparse,json,time,tracemalloc
from collections import defaultdict
from itertools import combinations
import networkx as nx

class ExactGraphRegistry:
    """Intern graphs up to exact isomorphism; a stable representative, not lex canon.

    Use a separate registry per fixed total point count when isolated vertices
    matter (e.g. insertion transfers); within it absent vertices are isolated.
    """
    def __init__(self):
        self.buckets=defaultdict(list);self.aliases={};self.tests=0

    def canonical(self,edges):
        edges=tuple(sorted(edges))
        if edges in self.aliases:return self.aliases[edges]
        graph=nx.Graph();graph.add_edges_from(edges)
        key=(graph.number_of_nodes(),len(edges),tuple(sorted(dict(graph.degree()).values())))
        for old,representative in self.buckets[key]:
            self.tests+=1
            if nx.is_isomorphic(graph,old):
                self.aliases[edges]=representative;return representative
        self.buckets[key].append((graph,edges));self.aliases[edges]=edges
        return edges

class Counter:
    def __init__(self,n,quotient=True):
        self.n=n;self.base=n*(n-1)//2+1;self.quotient=quotient
        self.memo={};self.buckets=defaultdict(list)
        self.states=0;self.isomorphism_tests=0;self.support_entries=0
        self.additions=0;self.max_code_bits=0

    def support(self,edges):
        edges=tuple(sorted(edges))
        if edges in self.memo:return self.memo[edges]
        graph=nx.Graph();graph.add_edges_from(edges)
        if self.quotient:
            key=(graph.number_of_nodes(),len(edges),tuple(sorted(dict(graph.degree()).values())))
            for old,result in self.buckets[key]:
                self.isomorphism_tests+=1
                if nx.is_isomorphic(graph,old):
                    self.memo[edges]=result
                    return result
        self.states+=1
        components=list(nx.connected_components(graph))
        if len(components)>1:
            result={0}
            for comp in components:
                child=self.support(tuple(e for e in edges if e[0] in comp))
                self.additions+=len(result)*len(child)
                result={a+b for a in result for b in child}
        else:
            # Canonical edge is chosen among edges that lie in some rich clique.
            # Edges outside all triangles can only be ordinary, and are irrelevant.
            rich=tuple(e for e in edges if set(graph[e[0]])&set(graph[e[1]]))
            if not rich:result={0}
            elif rich!=edges:result=self.support(rich)
            else:
                u,v=edges[0]
                result=set(self.support(edges[1:]))
                neighbors=sorted(set(graph[u])&set(graph[v]))
                eset=set(edges)
                for size in range(1,len(neighbors)+1):
                    for extra in combinations(neighbors,size):
                        node=(u,v)+extra;pairs={tuple(sorted(e)) for e in combinations(node,2)}
                        if not pairs<=eset:continue
                        child=self.support(tuple(e for e in edges if e not in pairs))
                        shift=self.base**(len(node)-3)
                        self.additions+=len(child)
                        result.update(code+shift for code in child)
        result=frozenset(result)
        self.memo[edges]=result
        if self.quotient:self.buckets[key].append((graph,result))
        self.support_entries+=len(result)
        self.max_code_bits=max(self.max_code_bits,max(result,default=0).bit_length())
        return result

    def run(self):
        start=time.perf_counter();tracemalloc.start()
        result=self.support(tuple(combinations(range(self.n),2)))
        _,peak=tracemalloc.get_traced_memory();tracemalloc.stop()
        return {'n':self.n,'b':len(result),'quotient':self.quotient,
                'computed_states':self.states,'labelled_cache_keys':len(self.memo),
                'isomorphism_tests':self.isomorphism_tests,'support_entries':self.support_entries,
                'code_additions':self.additions,'max_code_bits':self.max_code_bits,
                'wall_seconds':time.perf_counter()-start,'peak_traced_bytes':peak}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('n',type=int)
    p.add_argument('--labelled',action='store_true');a=p.parse_args()
    if a.n<0:p.error('n must be nonnegative')
    print(json.dumps(Counter(a.n,not a.labelled).run()))
