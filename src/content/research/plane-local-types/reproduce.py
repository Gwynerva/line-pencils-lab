"""Reproduce the finite plane-type classification. Requires networkx and sympy.
Adapted from Petra Radko's Line Pencils code; see UPSTREAM-LICENSE.txt.
"""
import itertools
import json
from pathlib import Path
import networkx as nx
import matroids as pm
import algebra
import verify
pc = pm.popcount
combinations = itertools.combinations

def restriction_fano(flats):
    """Rank-3 flat P (a point) whose rank-2 subflats form the Fano plane."""
    for P in flats.get(3, ()):
        if pc(P) != 7:
            continue
        blocks = [L for L in flats[2] if L & P == L]
        if len(blocks) == 7 and all(pc(b) == 3 for b in blocks):
            return f"the 7 planes {bits(P)} pass through one point and form the Fano configuration"
    return None

def contraction_fano(n, flats):
    r = max(flats)
    if r < 4:
        return None
    for e in range(n):
        b = 1 << e
        pts = [L for L in flats[2] if L & b]          # points of the section (lines in plane e)
        lines = [P for P in flats[3] if P & b]        # lines of the section (points in plane e)
        blocks = [[i for i, L in enumerate(pts) if L & P == L] for P in lines]
        if len(pts) == 7 and all(len(x) == 3 for x in blocks) and len(blocks) == 7:
            return f"the other planes cut plane {e} in a Fano configuration"
    return None

def restriction_dual_fano(n, flats):
    """Seven planes whose induced matroid is F7*: rank 4, no line on 3 of them, 7 points on 4 of them."""
    if max(flats) < 4:
        return None
    for S in combinations(range(n), 7):
        m = sum(1 << i for i in S)
        if any(pc(L & m) >= 3 for L in flats[2]):
            continue
        if any(pc(P & m) >= 5 for P in flats[3]):
            continue
        quads = [P & m for P in flats[3] if pc(P & m) == 4]
        if len(set(quads)) == 7:
            # rank 4 on S: S is not inside a point
            if not any(P & m == m for P in flats[3]):
                return f"the planes {list(S)} form the dual Fano configuration F7*"
    return None

def bits(x):
    return [i for i in range(x.bit_length()) if x >> i & 1]

def local_type(f):
    lines=f.get(2,()); points=f.get(3,())
    return (tuple(sorted((pc(x) for x in lines if pc(x)>=3),reverse=True)),
            tuple(sorted(((pc(p),tuple(sorted((pc(x) for x in lines if x&p==x and pc(x)>=3),reverse=True))) for p in points if pc(p)>=4),reverse=True)))
def quad_graph(quads,n):
    g=nx.Graph();g.add_nodes_from((i,{"part":0}) for i in range(n))
    for j,q in enumerate(quads):
        g.add_node(n+j,part=1);g.add_edges_from((i,n+j) for i in q)
    return g
def exclusion(n,f):
    why=restriction_fano(f) or contraction_fano(n,f) or restriction_dual_fano(n,f)
    if why:return why
    if n==8 and max(f)==3 and local_type(f)==((3,)*8,((8,(3,)*8),)):
        return "planar Moebius-Kantor obstruction"
    if n==8 and max(f)==4 and all(pc(x)<=4 for x in f[3]):
        g=quad_graph([bits(x) for x in f[3] if pc(x)==4],n)
        for name,(size,quads) in algebra.CASES.items():
            if size==n and nx.is_isomorphic(g,quad_graph(quads,n),node_match=nx.algorithms.isomorphism.categorical_node_match("part",None)):
                return name
    raise AssertionError(("unexcluded matroid",n,f))
def main():
    certs=json.loads(Path(__file__).with_name("coordinates.json").read_text(encoding="utf-8"));real={};totals={}
    for key,entries in certs.items():
        n=int(key);real[n]=set();totals[n]=set()
        for e in entries:
            assert len(e["planes"])==n
            got=verify.recompute(e["planes"]);assert got["lines"]==e["type"]["lines"] and got["points"]==e["type"]["points"]
            real[n].add(json.dumps([got["lines"],got["points"]]));totals[n].add(got["f0"])
    levels=pm.enumerate_up_to(7)
    eight=[]
    for f in levels[7]:
        if max(f)<4:eight.append(pm.coloop_extension(7,f))
        eight.extend(pm.extension(7,f,L) for L in pm.linear_subclasses(7,f))
    assert len(eight)==31545;levels[8]=eight
    table=[];negative=0
    for n,fs in levels.items():
        abstract=set()
        for f in fs:
            assert pm.is_matroid(n,f);key=json.dumps(local_type(f));abstract.add(key)
            if key not in real[n]:exclusion(n,f);negative+=1
        assert real[n]<=abstract
        table.append([n,len(abstract),len(real[n]),len(totals[n])])
    assert table==[[1,1,1,1],[2,1,1,1],[3,2,2,2],[4,4,4,3],[5,8,8,5],[6,20,20,11],[7,57,55,22],[8,207,198,41]]
    for name,(n,quads) in algebra.CASES.items():
        result=algebra.certificate(n,quads);assert result;print(name,result)
    for bad in ([[0,0,0,0]],[[1.0,0,0,0]],[[True,0,0,0]]):
        try:verify.recompute(bad)
        except ValueError:pass
        else:raise AssertionError("invalid vector accepted")
    print(json.dumps({"status":"PASS","table":table,"negative_matroids_checked":negative}))
if __name__=="__main__":main()
