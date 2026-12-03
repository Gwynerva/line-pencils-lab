"""Verify the critical synchronized module and the marked-six upper bound."""

import argparse
from decimal import Decimal
from fractions import Fraction

import numpy as np
from mpmath import iv

import check_energy_range_separation as model


F = Fraction
mask = model.mask


def data(shape, aspect, height, frequency):
    vertices=model.planar.shape_vertices(shape,aspect)
    pieces=[face for face in mask.geometry.triangles(vertices) if face[1]]
    area=sum(mass for _,mass in pieces)
    scale=1/iv.sqrt(mask.interval(area/2))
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
    density=np.zeros(len(ticks))
    for a,b,h,l in [(0,1,1,0),(1,0,1,0),*mask.roles(height)]:
        sections=mask.geometry.projection(pieces,a,b)
        chord_span=h if a>=0 else h+l
        mask.add_density(density,mesh,sections,[0,chord_span],scale/chord_span,scale)
    return model.lower_entropy(ticks,density,F(1)),area,pieces


def critical_energy(area,pieces,aspect,steps):
    # Parametrize the four faces of the half unit square after reflection.
    # All arguments here are exact rationals.
    total=F(0)
    for j in range(steps):
        x=F(2*j+1,2*steps)
        for a,b in ((x,F(1)),(-x,F(1)),(F(1),x),(F(-1),x)):
            projection=mask.geometry.projection(pieces,a,b)
            chord_span=1 if a>=0 else 1+x
            total+=mask.geometry.second_moment(projection)/(12*chord_span)
    total/=steps
    lipschitz=(1+1/aspect+area)/12
    lower=mask.interval(total-lipschitz/steps)
    upper=mask.interval(total+lipschitz/steps)
    rho=mask.interval(area/2)
    denominator=(iv.pi**2/3)*rho*iv.sqrt(rho)
    return (lower/denominator).a,(upper/denominator).b


def upper_marked_six():
    lam=iv.mpf(".22032296806234")
    mu=iv.mpf("1.30343489199291")
    a=iv.mpf("1.04046788210701")
    z=iv.exp(-lam*a)
    dilog=sum(z**k/k**2 for k in range(1,181))
    tail=(z**181/(181**2*(1-z))).b
    dilog+=iv.mpf([0,tail])
    value=6*lam+mu*(1-a*a/2)+(iv.pi**2/6-dilog)/lam+dilog/(lam+mu)
    derivative=mu*(-iv.ln(1-z)/(lam+mu)-a)
    upper=value+derivative**2/(2*mu)
    assert upper.b<iv.mpf("5.25074541").a
    return upper.b


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--height",type=int,default=22)
    parser.add_argument("--frequency",type=int,default=2300)
    parser.add_argument("--steps",type=int,default=6000)
    parser.add_argument("--shape",default="stretched")
    parser.add_argument("--aspect",type=F,default=F("1.5"))
    parser.add_argument("--target",type=Decimal,default=Decimal("5.2903"))
    parser.add_argument("--energy-cap",default=".190")
    parser.add_argument("--threshold",default=".186")
    args=parser.parse_args()
    score,area,pieces=data(args.shape,args.aspect,args.height,args.frequency)
    lo,hi=critical_energy(area,pieces,args.aspect,args.steps)
    upper=upper_marked_six()
    print("full critical energy",lo,hi,"entropy lower",score,"marked-six upper",upper,flush=True)
    assert score>args.target
    assert hi<iv.mpf(args.energy_cap).a
    ratio=iv.power(iv.mpf(args.threshold)/iv.mpf(args.energy_cap),iv.mpf(1)/3)
    scaled=iv.mpf(str(score))*ratio
    assert scaled.a>upper
    print("scaled entropy lower at threshold",args.threshold,scaled.a,flush=True)
    print("PASS",flush=True)


if __name__=="__main__":
    main()
