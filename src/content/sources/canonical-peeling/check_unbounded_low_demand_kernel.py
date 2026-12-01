"""Structural low-demand kernel check on exact rational point subsets."""
from itertools import combinations
from math import comb
from pathlib import Path
import json


def rho(w):
    q=0
    while comb(q,2)<w:
        q+=1
    return q


def rich_lines(points):
    found=set()
    for i,j in combinations(range(len(points)),2):
        x,y=points[i]
        a,b=points[j]
        line=frozenset(k for k,(u,v) in enumerate(points)
                       if (u-x)*(b-y)==(v-y)*(a-x))
        if len(line)>=3:
            found.add(line)
    return found


def check():
    # Two high actives, both exact demand/upper 3. The point (1,1)
    # creates an intentional SIDE triple in a six-point witness.
    pool=[(0,0),(1,0),(2,0),(3,0),(0,1),(0,2),(0,3),
          (1,1),(3,5),(7,11),(13,17)]
    data=[]
    witnessed_side=False
    for mask in range(1<<len(pool)):
        chosen=[p for i,p in enumerate(pool) if mask>>i&1]
        horizontal=frozenset(i for i,p in enumerate(chosen) if p[1]==0)
        vertical=frozenset(i for i,p in enumerate(chosen) if p[0]==0)
        if len(horizontal)!=3 or len(vertical)!=3:
            continue
        side=[len(line) for line in rich_lines(chosen)
              if line not in (horizontal,vertical)]
        witnessed_side|=bool(side)
        ordinary=comb(len(chosen),2)-6-sum(comb(x,2) for x in side)
        data.append((len(chosen),side,ordinary))
    identities=0
    for helper_count in (0,1):
        for upper2 in (2,3):
            for pairs in range(11):
                best=10**9
                for q,side,ordinary in data:
                    vmax=-1
                    for assignment in range(1<<len(side)):
                        assigned=[side[i] for i in range(len(side)) if assignment>>i&1]
                        leftover=[side[i] for i in range(len(side)) if not assignment>>i&1]
                        if (len(assigned)<=pairs and all(x<=upper2 for x in assigned)
                                and len(leftover)<=helper_count and all(x<=4 for x in leftover)):
                            vmax=max(vmax,len(assigned))
                    if vmax>=0 and pairs-vmax<=ordinary:
                        best=min(best,q)
                expected=max(5,rho(6+pairs))
                assert best==expected,(helper_count,upper2,pairs,best,expected)
                identities+=1
    assert witnessed_side
    # Three points on an undesignated side line reduce ordinary capacity;
    # assigning that line to one demand-2 slot cannot compensate for all
    # the ordinary pairs it consumed.
    intentional=[(0,0),(1,0),(2,0),(0,1),(0,2),(1,1)]
    assert sorted(map(len,rich_lines(intentional)))==[3,3,3]
    return dict(status='PASS',point_subsets=len(data),kernel_identities=identities,
                includes_noncarrier_rich_lines=True,
                scope='actual finite configurations, exact side matching and ordinary-line supply; not scalar prefix')


if __name__=='__main__':
    result=check()
    Path(__file__).with_name('unbounded-low-demand-kernel-verification.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))
