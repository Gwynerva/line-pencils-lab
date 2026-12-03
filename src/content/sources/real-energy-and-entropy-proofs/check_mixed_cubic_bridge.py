"""Verify exact-layer entropy lower bounds using mixed cubic bands."""

import argparse
from bisect import bisect_left
from decimal import Context, Decimal, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction
from math import comb

import numpy as np
from mpmath import iv
from scipy.integrate import quad
from scipy.optimize import brentq, root

import check_energy_range_separation as base


D = Decimal
F = Fraction
LO = Context(prec=32, rounding=ROUND_FLOOR)
HI = Context(prec=32, rounding=ROUND_CEILING)
Z = D(0)
ONE = D(1)
U = 10**21
HOST = D("1.68659171190")
CASES = (
    (".196",".211",".11","4"),
    (".21",".235",".12","4"),
    (".23",".265",".135","4"),
    (".26",".305",".145","3.5"),
    (".30",".345",".16","3.2"),
    (".34",".385",".18","2.8"),
)


def triangle(frequency, height):
    mask = base.mask
    vertices = [(F(0), F(1)), (F(1), F(0))]
    pieces = mask.geometry.triangles(vertices)
    _, ticks = mask.meshes(F(0), frequency)
    ticks = [tick for tick in ticks if tick > 0]
    cells = [iv.mpf(x)/mask.interval(F(10**12)) for x in ticks]
    logs = [iv.ln(x) for x in cells]
    mesh = (
        mask.down(np.array([float(x.a) for x in cells])),
        mask.up(np.array([float(x.b) for x in cells])),
        mask.down(np.array([float(x.a) for x in logs])),
        mask.up(np.array([float(x.b) for x in logs])),
    )
    density = np.zeros(len(ticks))
    scale = iv.sqrt(2)
    for pair in ((0,1),(1,0)):
        mask.add_density(density, mesh, mask.geometry.projection(pieces,*pair), [1], scale, scale)
    for a,b,h,l in mask.roles(height):
        coeff = [comb(2,j) * (2*l)**j * (h-l)**(2-j) for j in range(3)]
        mask.add_density(
            density, mesh, mask.geometry.projection(pieces,a,b), coeff, scale/h**2, scale
        )
    return [D(tick).scaleb(-12) for tick in ticks], [D(float(f)) for f in density[1:]]


def params(point, energy):
    def moment(a,b,k):
        return quad(lambda x: x**k/np.expm1(a*x+b*x*x/2), 0, np.sqrt(170/b), epsabs=8e-13)[0]
    answer = root(lambda t: [moment(*np.exp(t),1)-point,moment(*np.exp(t),2)/2-energy], [-6,1.3])
    assert answer.success
    return tuple(D(str(round(v,14))) for v in np.exp(answer.x))


def tick_grid(stop, frequency, start=10):
    tick = start
    while tick < stop:
        yield tick
        precision = frequency if tick >= U//500 else max(frequency//12,300)
        tick += max(1,(tick+precision-1)//precision)
    yield stop


def f_lower(x,alpha,beta):
    w = HI.add(HI.multiply(alpha,x),HI.divide(HI.multiply(beta,HI.multiply(x,x)),D(2)))
    e = HI.next_plus(HI.exp(w))
    return LO.divide(ONE,HI.subtract(e,ONE))


def potential_upper(x,alpha,beta):
    w = LO.add(LO.multiply(alpha,x), LO.divide(LO.multiply(beta,LO.multiply(x,x)),D(2)))
    e = HI.next_plus(HI.exp(w.copy_negate()))
    return LO.next_minus(LO.ln(LO.subtract(ONE,e))).copy_negate()


def gibbs_upper(theta,alpha,beta,frequency):
    left = D("1e-10")
    stop = 11*U
    prior = potential_upper(left,alpha,beta)
    # The potential is convex, so linear interpolation bounds it from above.
    wl = LO.multiply(alpha,left)
    origin = HI.multiply(left,HI.subtract(ONE,LO.next_minus(LO.ln(wl))))
    origin = HI.add(origin,HI.divide(HI.multiply(alpha,HI.multiply(left,left)),D(2)))
    slope = LO.add(alpha,LO.divide(LO.multiply(beta,D(11)),D(2)))
    e = HI.next_plus(HI.exp(LO.multiply(slope,D(11)).copy_negate()))
    tail = HI.divide(e,LO.multiply(slope,LO.subtract(ONE,e)))
    accum = HI.add(origin,tail)
    for tick in tick_grid(stop,frequency,10**11):
        x = D(tick).scaleb(-21)
        if x == left:
            continue
        now = potential_upper(x,alpha,beta)
        trapezoid = HI.divide(HI.multiply(x-left,HI.add(prior,now)),D(2))
        accum = HI.add(accum,trapezoid)
        left,prior = x,now
    return HI.add(accum,HI.add(HI.multiply(D(3),alpha),HI.multiply(beta,theta)))


def core_grid(stop,alpha,beta,frequency,extra=()):
    ticks = sorted(set(tick_grid(int(stop*U),frequency))|set(int(x*U) for x in extra))
    points = [D(tick).scaleb(-21) for tick in ticks]
    values = [f_lower(x,alpha,beta) for x in points[1:]]
    return points,values


def propose_bands(points,values):
    data = np.asarray(points,dtype=float)
    dens = np.asarray(values,dtype=float)
    width = np.diff(data)
    mass = width*dens
    first = mass*(data[:-1]+width/2)
    low_first = np.r_[0,np.cumsum(first)]
    high_first = np.r_[np.cumsum(first[::-1])[::-1],0]
    high_mass = np.r_[np.cumsum(mass[::-1])[::-1],0]

    def ratio(a,b):
        return first[a:b].sum()**2/(2*mass[a:b].sum()*data[b]**3)

    for v in np.linspace(.15,.55,401)[::-1]:
        h0 = int(np.searchsorted(data,v))
        cut = int(np.searchsorted(data,v/2))
        if ratio(cut,h0) > 1.011:
            break
    else:
        raise ValueError("could not choose the first high rank")
    high = np.unique(np.searchsorted(data,np.linspace(data[h0],data[-1],700)))
    low_mass = np.r_[0,np.cumsum(mass)]
    for anchor in (1e-10,1e-9,1e-8,1e-7,1e-6,1e-5,1e-11,1e-12,1e-14,1e-19):
        floor = int(np.searchsorted(data,anchor))
        donor = np.searchsorted(low_first,low_first[floor]+2.025*high_first[high])
        if donor[0] >= h0:
            continue
        pred = np.full(len(high),-1)
        pred[0] = 0
        for i in range(len(high)-1):
            if pred[i]<0:
                continue
            j = np.arange(i+1,len(high))
            test = np.divide(
                (high_mass[high[i]]-high_mass[high[j]]+low_mass[donor[i]]-low_mass[donor[j]])
                * data[high[j]]*data[donor[i]]**2,
                2*(high_first[high[i]]-high_first[high[j]])**2,
            )
            supply = low_first[donor[i]]-low_first[donor[j]]
            demand = 2*(high_first[high[i]]-high_first[high[j]])
            for k in j[(test<.995)&(supply>demand*1.00001)]:
                if pred[k]<0:
                    pred[k]=i
        if pred[-1] >= 0:
            break
    else:
        raise ValueError(f"no mixed partition, cutoff {data[h0]}, last reachable {data[high[pred>=0][-1]]}")
    i = len(high)-1
    mixed=[]
    while i:
        j = pred[i]
        mixed.append((high[j],high[i],donor[i],donor[j]))
        i = j
    homogeneous=[]
    for a,b in ((int(donor[0]),int(high[0])),(0,int(donor[-1]))):
        while data[b]/data[a]>2:
            j = int(np.searchsorted(data,data[b]/2))
            homogeneous.append((j,b))
            b=j
        if ratio(a,b)>1.005:
            homogeneous.append((a,b))
        else:
            c=homogeneous.pop()[1]
            assert ratio(a,c)>1.005
            homogeneous.append((a,c))
    return mixed,homogeneous


def scaled_core(points,values,mixed,homogeneous):
    def moment(a,b,k,ctx):
        total=Z
        for l,h,y in zip(points[a:b],points[a+1:b+1],values[a:b]):
            width = ctx.subtract(h,l)
            if k == 1:
                width = ctx.multiply(width,ctx.divide(ctx.add(h,l),D(2)))
            total = ctx.add(total,ctx.multiply(y,width))
        return total

    scales=[None]*len(values)
    for h0,h1,l0,l1 in mixed:
        sh,sl = moment(h0,h1,1,LO),moment(l0,l1,1,HI)
        sh_hi,sl_lo = moment(h0,h1,1,HI),moment(l0,l1,1,LO)
        rr = HI.add(moment(h0,h1,0,HI),moment(l0,l1,0,HI))
        vh,vl = points[h1],points[l1]
        assert HI.multiply(rr,HI.multiply(vh,HI.multiply(vl,vl))) < LO.multiply(D(2),LO.multiply(sh,sh))
        assert HI.multiply(D(2),sh_hi) < sl_lo
        scales[h0:h1]=[ONE]*(h1-h0)
        scales[l0:l1]=[LO.divide(LO.multiply(D(2),sh),sl)]*(l1-l0)
    for a,b in homogeneous:
        s=moment(a,b,1,LO)
        r=moment(a,b,0,HI)
        v=points[b]
        assert LO.multiply(s,s)>HI.multiply(D(2),HI.multiply(r,HI.multiply(v,HI.multiply(v,v))))
        scales[a:b]=[ONE]*(b-a)
    assert all(v is not None for v in scales)
    return [LO.multiply(f,s) for f,s in zip(values,scales)]


def budget(points,values,sigma):
    first,second=Z,Z
    for l,h,f in zip(points,points[1:],values):
        mass=HI.multiply(f,HI.subtract(h,l))
        first=HI.add(first,HI.multiply(mass,HI.divide(HI.add(h,l),D(2))))
        norm=HI.add(HI.add(HI.multiply(h,h),HI.multiply(l,l)),HI.multiply(h,l))
        second=HI.add(second,HI.multiply(mass,HI.divide(norm,D(6))))
    assert HI.divide(first,D(3)) < LO.subtract(ONE,HI.multiply(sigma,sigma))
    return HI.add(second,HI.multiply(HOST,HI.multiply(sigma,HI.multiply(sigma,sigma))))


def entropy_lower(points,values,ghost):
    def entropy(f):
        if f<=0:
            return Z
        lo = LO.next_minus(LO.ln(LO.add(ONE,f)))
        hi = LO.next_minus(LO.ln(LO.add(ONE,LO.divide(ONE,f))))
        return LO.add(lo,LO.multiply(f,hi))
    ticks,extras = ghost
    union=sorted(set(points)|set(ticks))
    result=Z
    i=j=0
    for left,right in zip(union,union[1:]):
        while i<len(values) and points[i+1]<=left:
            i+=1
        while j<len(extras) and ticks[j+1]<=left:
            j+=1
        a = values[i] if left>=points[0] and i<len(values) else Z
        b = extras[j] if left>=ticks[0] and j<len(extras) else Z
        result = LO.add(result, LO.multiply(LO.subtract(right,left),entropy(LO.add(a,b))))
    return result


def one(lo,hi,sigma,stop,host,frequency):
    a,b = params(float(3*(ONE-sigma*sigma)-D("1e-7")),float(hi-HOST*sigma**3-D("1e-6")))
    points,values = core_grid(stop,a,b,frequency)
    mixed,homogeneous = propose_bands(points,values)
    lower = scaled_core(points,values,mixed,homogeneous)
    # Upper budget includes all proposed low donors before the harmless scaling down.
    upper_energy = budget(points,values,sigma)
    assert upper_energy<hi
    host_ticks,host_values=host
    h=entropy_lower(points,lower,([t*sigma for t in host_ticks],host_values))
    aa,bb=params(3.,float(lo))
    ub=gibbs_upper(lo,aa,bb,max(1000,frequency//2))
    one_third=iv.mpf(1)/3
    lower_ratio=(iv.mpf(str(h))/iv.power(iv.mpf(str(hi)),one_third)).a
    upper_ratio=(iv.mpf(str(ub))/iv.power(iv.mpf(str(lo)),one_third)).b
    print(lo,hi,"sigma",sigma,"modules",len(mixed),len(homogeneous),"E<",upper_energy,
          "lower",lower_ratio,"upper",upper_ratio,flush=True)
    return lower_ratio>upper_ratio


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case",nargs=4,action="append",default=[])
    parser.add_argument("--frequency",type=int,default=3000)
    parser.add_argument("--height",type=int,default=16)
    args=parser.parse_args()
    host=triangle(2100,args.height)
    passed=[one(*map(D,case),host,args.frequency) for case in (args.case or CASES)]
    assert all(passed)
    print("PASS",flush=True)


if __name__=="__main__":
    main()
