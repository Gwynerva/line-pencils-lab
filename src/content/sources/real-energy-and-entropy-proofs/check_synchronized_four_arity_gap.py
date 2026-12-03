"""Explore and certify a two-mask synchronized module with private rank transport."""

import argparse
from collections import defaultdict
from decimal import Decimal
from fractions import Fraction
from math import gcd

import numpy as np
from mpmath import iv

import check_energy_transport_separation as transport
from check_mixed_cubic_bridge import gibbs_upper


F = Fraction
D = Decimal
mask = transport.mask
model = transport.model


def host(shape,aspect,height,frequency,energy_height):
    if shape=="sync-four-corners":
        parameters=(
            ("0","1"),(".08480438",".74799572"),(".16076845",".69067504"),
            (".76329087",".43620823"),(".78059567",".27250183"),("1","0")
        )
        vertices=[(F(x)/aspect,F(y)) for x,y in parameters]
    else:
        vertices=model.planar.shape_vertices(shape,aspect)
    pieces=[face for face in mask.geometry.triangles(vertices) if face[1]]
    rho=sum(area for _,area in pieces)/2
    scale=1/iv.sqrt(mask.interval(rho))
    ticks=[10**6]
    while ticks[-1]<7*model.UNIT:
        x=ticks[-1]
        ticks.append(x+(x+frequency-1)//frequency)
    cells=[iv.mpf(x)/model.UNIT for x in ticks]
    logs=[iv.ln(x) for x in cells]
    mesh=(
        mask.down(np.array([float(x.a) for x in cells])),mask.up(np.array([float(x.b) for x in cells])),
        mask.down(np.array([float(x.a) for x in logs])),mask.up(np.array([float(x.b) for x in logs])),
    )
    f=np.zeros(len(ticks))
    energy=F(0)
    roles=[(0,1,1,0),(1,0,1,0),*mask.roles(energy_height)]
    for a,b,h,l in roles:
        sections=mask.geometry.projection(pieces,a,b)
        chord_span=h if a>=0 else h+l
        energy+=mask.geometry.second_moment(sections)*F(1,3*chord_span)*((F(h)-F(l,3))/h**2)
        if h<=height:
            mask.add_density(
                f,mesh,sections,[0,chord_span*(h-l),chord_span*2*l],
                scale/(chord_span*h),scale,
            )
    zeta_lower=sum((iv.mpf(1)/k**3 for k in range(1,501)),iv.mpf(0))+iv.mpf(1)/(2*501**2)
    phis=sum((F(sum(gcd(k,h)==1 for k in range(1,h+1)),h**3) for h in range(1,energy_height+1)),F(0))
    harmonic_tail=iv.pi**2/(6*zeta_lower)-mask.interval(phis)
    x_span=max(x for x,_ in vertices)-min(x for x,_ in vertices)
    tail=mask.interval(4*rho*(1+x_span)/3)*harmonic_tail
    energy=(mask.interval(energy)+tail)*scale**3/2
    return energy,ticks,f


def propose(ticks,density,allow_births):
    edges=np.asarray(ticks,dtype=float)/model.UNIT
    f=np.asarray(density[1:],dtype=float)
    width=.001
    x=np.arange(width/2,7,width)
    source=f[np.minimum(np.searchsorted(edges[1:],x,side="right"),len(f)-1)]
    lost=0.
    result=[]
    for anchor in (.04,.08,.12,.17,.22,.33,.5):
        j=np.searchsorted(x,anchor)
        low=width*sum(np.log1p(source[:j])+source[:j]*np.log1p(1/np.maximum(source[:j],1e-200)))
        masses=np.rint(source[j:]*width*transport.UNITS).astype(np.int64)
        for price in (1.45,1.65,1.85,2.1,2.25,2.35,2.45):
            output=transport.pool_proposal(list(map(int,masses)),F(j,1000),F(1,1000),price,0.)
            if not allow_births:
                # Remove the cheapest surplus by filling bins in descending order.
                excess=sum(output)-sum(masses)
                for k,amount in enumerate(output):
                    if not excess:break
                    take=min(excess,amount)
                    output[k]-=take
                    excess-=take
            g=np.asarray(output)/(width*transport.UNITS)
            score=low+width*sum(np.log1p(g)+g*np.log1p(1/np.maximum(g,1e-200)))
            cost=width*np.dot(g-source[j:],x[j:])
            e=width*np.dot(g-source[j:],x[j:]**2)/2
            result.append((score/np.sqrt(1+cost),anchor,price,cost,e))
    return sorted(result,reverse=True)


def shared_columns(source,target,width,dilution):
    old=[(i,x) for i,x in enumerate(source) if x]
    new=[(i,x) for i,x in enumerate(target) if x]
    i,j=len(old)-1,len(new)-1
    r,s=old[i][1],new[j][1]
    shifts=defaultdict(int)
    while i>=0:
        used=min(r,s)
        gap=new[j][0]-old[i][0]-1
        assert gap>=0
        shifts[gap]+=used
        r-=used
        s-=used
        if not r:
            i-=1
            if i>=0:
                r=old[i][1]
        if not s:
            j-=1
            if j>=0:
                s=new[j][1]
    mass=sum(q for level,q in shifts.items() if level)
    previous=0
    for level in sorted(k for k in shifts if k):
        hi=F(mass,transport.UNITS)
        lo=hi*F(dilution-1,dilution)
        yield lo,hi,width*(level-previous)/(hi-lo)
        previous=level
        mass-=shifts[level]
    assert mass==0


def verify(shape,aspect,height,frequency,energy_height,anchor,width,price,columns):
    energy,ticks,density=host(shape,aspect,height,frequency,energy_height)
    count=int((7-anchor)/width)+1
    source,low,first,second=transport.bin_sources(ticks,density,anchor,width,count,F(1))
    target=transport.pool_proposal(source,anchor,width,price,0.)
    cost=-first
    pair=-second
    changes=defaultdict(F)
    if columns:
        for left,right,f in shared_columns(source,target,width,columns):
            pair+=f*(right**3-left**3)/6
            if right>anchor:
                changes[max(left,anchor)]+=f
                changes[right]-=f
    for i,added in enumerate(target):
        if added:
            mass=F(added,transport.UNITS)
            rank=anchor+(i+F(1,2))*width
            cost+=mass*rank
            pair+=mass*(rank**2+width**2/12)/2
            changes[rank-width/2]+=mass/width
            changes[rank+width/2]-=mass/width
    result=low
    left=f=F(0)
    for right,delta in sorted(changes.items()):
        if f:
            assert f>0
            step=right-left
            distance=model.FLOOR.divide(D(step.numerator),D(step.denominator))
            result=model.FLOOR.add(result,model.FLOOR.multiply(distance,transport.h_lower(f)))
        f+=delta
        left=right
    assert f==0
    score=iv.mpf(str(result))/iv.sqrt(1+mask.interval(cost))
    print("shape",shape,"aspect",aspect,"anchor",anchor,"price",price,"width",width)
    print("point cost",float(cost),"energy upper",(energy+mask.interval(pair)).b,
          "score lower",score.a,flush=True)
    return score


def upper_marked_four():
    lam=iv.mpf(".34852761424")
    mu=iv.mpf(".95691925684")
    a=iv.mpf(".96195457506")
    z=iv.exp(-lam*a)
    dilog=sum(z**k/k**2 for k in range(1,151))
    tail=(z**151/(151**2*(1-z))).b
    dilog+=iv.mpf([0,tail])
    pressure=(iv.pi**2/6-dilog)/lam+dilog/(lam+mu)
    value=4*lam+mu*(1-a*a/2)+pressure
    derivative=mu*(-iv.ln(1-z)/(lam+mu)-a)
    upper=value+derivative**2/(2*mu)
    assert upper.b<iv.mpf("4.70205943").a
    print("marked-four upper", upper.b,flush=True)


def lower_energy_range(shape,aspect,height,frequency,energy_height,tight=False):
    energy,ticks,density=host(shape,aspect,height,frequency,energy_height)
    score=iv.mpf(str(model.lower_entropy(ticks,density,F(1))))
    lo, middle, high=map(D,("1.35","1.646498124","1.691") if tight else ("1.38","1.655878","1.691"))
    assert energy.b<iv.mpf(str(middle)).a

    def upper(theta,alpha,beta):
        a,b=D(alpha),D(beta)
        return iv.mpf(str(model.CEIL.add(gibbs_upper(theta,a,b,2400),a)))

    upper_low=upper(lo,".150308204",".789001917") if tight else upper(lo,".156327",".76585")
    ratio=iv.power(iv.mpf(str(lo))/iv.mpf(str(middle)),iv.mpf(1)/3)
    upper_high=upper(high,".219984",".5651")
    assert (score*ratio).a>upper_low.b
    assert score.a>upper_high.b
    print("first interval",lo,middle,"lower at left",(score*ratio).a,"upper at left",upper_low.b)
    print("second interval",middle,high,"lower",score.a,"upper",upper_high.b,flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shape",default="stretched")
    parser.add_argument("--aspect",default="1.5")
    parser.add_argument("--height",type=int,default=16)
    parser.add_argument("--frequency",type=int,default=1300)
    parser.add_argument("--energy-height",type=int,default=48)
    parser.add_argument("--anchor",default=".12")
    parser.add_argument("--width",default=".001")
    parser.add_argument("--price",type=float,default=2.1)
    parser.add_argument("--target",default="4.70206")
    parser.add_argument("--columns",type=int,default=0)
    parser.add_argument("--explore",action="store_true")
    parser.add_argument("--pure",action="store_true")
    parser.add_argument("--marked-upper",action="store_true")
    parser.add_argument("--lower-energy-range",action="store_true")
    parser.add_argument("--tight-energy-range",action="store_true")
    args=parser.parse_args()
    if args.marked_upper:
        upper_marked_four()
        print("PASS",flush=True)
        return
    if args.lower_energy_range or args.tight_energy_range:
        lower_energy_range(args.shape,F(args.aspect),args.height,args.frequency,
                           args.energy_height,args.tight_energy_range)
        print("PASS",flush=True)
        return
    if args.explore:
        energy,ticks,density=host(args.shape,F(args.aspect),args.height,args.frequency,args.energy_height)
        print("initial energy upper",energy.b,flush=True)
        print("best proposals",propose(ticks,density,True)[:12],flush=True)
        return
    if args.pure:
        energy,ticks,density=host(args.shape,F(args.aspect),args.height,args.frequency,args.energy_height)
        score=model.lower_entropy(ticks,density,F(1))
        print("energy upper",energy.b,"score lower",score,flush=True)
        assert score>D(args.target)
        print("PASS",flush=True)
        return
    score=verify(args.shape,F(args.aspect),args.height,args.frequency,args.energy_height,
                 F(args.anchor),F(args.width),args.price,args.columns)
    assert score.a>iv.mpf(args.target).b
    print("PASS",flush=True)


if __name__=="__main__":
    main()
