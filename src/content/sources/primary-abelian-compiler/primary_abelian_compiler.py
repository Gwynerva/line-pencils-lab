"""All-representation exact audits: direct phases vs p-adic quadratics vs circles."""
from itertools import product
from collections import Counter
from pathlib import Path
import json,time,math

def rank(rows,p,r):
    piv={}
    for row in rows:
        v=[x%p for x in row]
        for i in range(r):
            if not v[i]:continue
            if i in piv:
                t=v[i];v=[(x-t*y)%p for x,y in zip(v,piv[i])]
            else:
                t=pow(v[i],-1,p);piv[i]=[x*t%p for x in v];break
    return len(piv)

def run(p,lambdas,z=None):
    mods=[p**l for l in lambdas];e=max(lambdas);M=p**e
    elements=list(product(*(range(m) for m in mods)));N=len(elements);n=N if p!=2 else N//2
    index={x:i for i,x in enumerate(elements)}
    def ev(c,g):return sum(a*b*(M//m) for a,b,m in zip(c,g,mods))%M
    chars=[]
    for c in elements:
        if z is not None and ev(c,z)!=M//2:continue
        neg=tuple(-a%m for a,m in zip(c,mods))
        if c<=neg:chars.append(c)
    vals=[[ev(c,g) for g in elements] for c in chars]
    order=[]
    for g in elements:
        a=0
        for x,m in zip(g,mods):
            o=m//math.gcd(x,m);v=0
            while o>1:o//=p;v+=1
            a=max(a,v)
        order.append(a)
    order_masks={a:sum(1<<j for j,b in enumerate(order) if a==b) for a in range(1,e+1)}
    full=(1<<N)-1;direct={};quad={}
    for i in range(len(chars)):
        for j in range(len(chars)):
            envelope={}
            for u in range(len(mods)):
                for v in range(u,len(mods)):
                    precision=min(lambdas[u],lambdas[v])+(p==2 and u==v)
                    envelope[u,v]=(chars[i][u]*chars[i][v]-chars[j][u]*chars[j][v])%(p**precision)
            md=mq=0
            for h,a in enumerate(order):
                x,y=vals[i][h],vals[j][h]
                if x==y or (x+y)%M==0:md|=1<<h
                if a==0:mq|=1<<h;continue
                div=p**(e-a);assert x%div==y%div==0
                u,v=x//div,y//div;mod=p**(a+(p==2))
                small=[g//(p**max(l-a,0)) for g,l in zip(elements[h],lambdas)]
                compiled=0
                for (ii,jj),c in envelope.items():
                    scale=p**(2*a-min(lambdas[ii],a)-min(lambdas[jj],a))
                    compiled+=c*scale*small[ii]*small[jj]*(1 if ii==jj else 2)
                assert (compiled-u*u+v*v)%mod==0,('compact quadratic envelope',p,lambdas,i,j,h)
                if (u*u-v*v)%mod==0:mq|=1<<h
            # Equality can fail for nonunits; only complete faithful intersections matter.
            direct[i,j]=md;quad[i,j]=mq
    profiles=set();masks=set();representations=0
    for subset in range(1,1<<len(chars)):
        used=[j for j in range(len(chars)) if subset>>j&1]
        if rank([chars[j] for j in used],p,len(mods))<len(mods):continue
        representations+=1;i=used[0];md=mq=full
        for j in used:md&=direct[i,j];mq&=quad[i,j]
        assert md==mq,(p,lambdas,used,md,mq)
        masks.add(md)
    for mask in masks:
        C={a:(mask&order_masks[a]).bit_count()//((p-1)*p**(a-1)) for a in range(1,e+1)}
        C[e+1]=0
        hist=Counter()
        for a in range(1,e+1):
            k=p**a if p!=2 else 2**(a-1)
            if k>=3:
                num=n*(C[a]-C[a+1]);assert num%k==0
                if num:hist[k]=num//k
        # Independent maximal cyclic-subgroup enumeration.
        circles=set()
        for j,g in enumerate(elements):
            if not(mask>>j&1) or order[j]==0:continue
            if p==2 and order[j]<=1:continue
            H=frozenset(index[tuple(t*x%m for x,m in zip(g,mods))] for t in range(p**order[j]))
            circles.add(H)
        maximal=[H for H in circles if not any(H<K for K in circles)]
        alt=Counter()
        for H in maximal:
            k=len(H) if p!=2 else len(H)//2
            if k>=3:alt[k]+=1
        alt={k:n*v//k for k,v in alt.items()}
        assert dict(hist)==alt,(p,lambdas,hist,alt)
        profiles.add(tuple(sorted(hist.items())))
    return {'p':p,'invariant_exponents':lambdas,'z':z,'n':n,'characters_up_to_sign':len(chars),
            'faithful_representations_checked':representations,'different_isoclinic_masks':len(masks),
            'profile_count':len(profiles),'profiles':sorted(profiles)}

if __name__=='__main__':
    start=time.perf_counter();out=[]
    jobs=[(3,(2,),None),(3,(1,1),None),(3,(2,1),None),(3,(3,),None),(3,(1,1,1),None),
          (2,(4,),(8,)),(2,(3,1),(4,0)),(2,(3,1),(0,1)),(2,(2,2),(2,0)),
          (2,(2,1,1),(2,0,0)),(2,(1,1,1,1),(1,0,0,0))]
    for p,l,z in jobs:
        r=run(p,l,z);out.append(r);print(json.dumps(r),flush=True)
    result={'status':'all faithful representations, direct phases, quadratic tests, maximal circles PASS',
            'results':out,'seconds':time.perf_counter()-start}
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2),encoding='utf8')
