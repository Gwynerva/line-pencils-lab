"""Full b coefficient calculator: canonical capped-profile GF + pair-resource DP."""
from functools import lru_cache
from itertools import combinations
from math import comb
from pathlib import Path
import sys, argparse, json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-11-30'/'evening'))
from low_demand_kernels import minimum as low_minimum

@lru_cache(None)
def gain(edges, caps):
    # Delete resources touching zero-capacity carriers; they can never be used.
    active=tuple(e for e in edges if caps[e[0]] and caps[e[1]])
    if active!=edges:return gain(active,caps)
    if not edges:return 0
    # Components have disjoint pair and capacity resources: gains add exactly.
    vertices={i for e in edges for i in e};remaining=set(vertices);components=[]
    while remaining:
        comp={remaining.pop()};changed=True
        while changed:
            changed=False
            for i,j in edges:
                if (i in comp)!=(j in comp):
                    comp.update((i,j));changed=True
        remaining-=comp;components.append(comp)
    if len(components)>1:
        return sum(gain(tuple(e for e in edges if e[0] in comp),caps) for comp in components)
    degrees=[0]*len(caps)
    for i,j in edges:degrees[i]+=1;degrees[j]+=1
    if all(c>=d for c,d in zip(caps,degrees)):return len(edges)
    u,v=edges[0]; eset=set(edges)
    best=gain(edges[1:],caps)
    others=[i for i in range(len(caps)) if i not in (u,v) and caps[i] and tuple(sorted((u,i))) in eset and tuple(sorted((v,i))) in eset]
    for size in range(len(others)+1):
        for extra in combinations(others,size):
            node=tuple(sorted((u,v)+extra)); pairs=set(combinations(node,2))
            if not pairs<=eset:continue
            child=tuple(c-int(i in node) for i,c in enumerate(caps))
            best=max(best,len(node)-1+gain(tuple(e for e in edges if e not in pairs),child))
    return best

def full_gain(caps, shortcuts=True):
    r=len(caps)
    if not r:return 0
    if shortcuts:
        long=tuple(k for k in caps if k>=r-1)
        if long:
            length=len(long)
            child=tuple(sorted(k-length for k in caps if k<r-1 and k>length))
            minimum=sum(long)-comb(length,2)+sum(child)-full_gain(child,True)
            return sum(caps)-minimum
    if shortcuts and max(caps)<=3:
        return sum(caps)-low_minimum(caps.count(3),caps.count(2),caps.count(1))
    return gain(tuple(combinations(range(r),2)),caps)

def short_lists(r, lower=3, prefix=()):
    yield prefix
    if len(prefix)<r:
        for k in range(lower,r-1):yield from short_lists(r,k,prefix+(k,))

def coefficients(degree,shortcuts=True):
    # Empty profile: one at every n. Long partition coefficients are cumulative.
    out=[1]*(degree+1)
    for r in range(1,comb(degree,2)//3+1):
        base=max(3,r-1)
        for short in short_lists(r):
            length=r-len(short)
            mass=sum(short)+length*base
            if sum(comb(k,2) for k in short)+length*comb(base,2)>comb(degree,2):continue
            caps=short+(r-1,)*length
            exponent=mass-full_gain(caps,shortcuts)
            if exponent>degree:continue
            tail=[0]*(degree-exponent+1);tail[0]=1
            for j in range(1,length+1):
                for t in range(j,len(tail)):tail[t]+=tail[t-j]
            running=0
            for t,value in enumerate(tail):
                running+=value;out[exponent+t]+=running
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--degree',type=int,default=8)
    p.add_argument('--no-shortcuts',action='store_true');a=p.parse_args()
    if a.degree<0:p.error('degree must be nonnegative')
    print(json.dumps({'total':coefficients(a.degree,not a.no_shortcuts),'pair_states':gain.cache_info().currsize,'scope':'complete b coefficients; finite general pair-resource DP, with optional proven demand<=3 shortcut; no unresolved kernel cutoff'}))
