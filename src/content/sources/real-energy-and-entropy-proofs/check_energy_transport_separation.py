"""Certify scaled energy-separation modules with rightward transport and new lines."""

import argparse
from decimal import Decimal
from fractions import Fraction
from importlib.machinery import SourceFileLoader
from pathlib import Path

import numpy as np
from mpmath import iv
from scipy.optimize import brentq


model = SourceFileLoader(
    "energy_range_certificate", str(Path(__file__).with_name("check_energy_range_separation.py"))
).load_module()
F = Fraction
D = Decimal
UNIT = model.UNIT
UNITS = 10**11


def h_lower(value):
    flo = model.FLOOR
    f = flo.divide(D(value.numerator), D(value.denominator))
    if not f:
        return D(0)
    first = flo.next_minus(flo.ln(flo.add(D(1), f)))
    second = flo.next_minus(flo.ln(flo.add(D(1), flo.divide(D(1), f))))
    return flo.add(first, flo.multiply(f, second))


def bin_sources(ticks, density, anchor, width, count, thinning):
    source = [F(0)]*count
    entropy_low = D(0)
    first = second = F(0)
    for lo, hi, value in zip(ticks, ticks[1:], density[1:]):
        f = F(float(value))/thinning
        if not f:
            continue
        left, right = F(lo, UNIT)*thinning, F(hi, UNIT)*thinning
        if left < anchor:
            piece = min(right,anchor)-left
            width_dec = model.FLOOR.divide(D(piece.numerator),D(piece.denominator))
            entropy_low = model.FLOOR.add(entropy_low,model.FLOOR.multiply(width_dec,h_lower(f)))
        left = max(left,anchor)
        while left < right:
            i = (left-anchor)//width
            assert 0 <= i < count
            end = min(right, anchor+(i+1)*width)
            source[i] += (end-left)*f
            first += (end**2-left**2)*f/2
            second += (end**3-left**3)*f/6
            left = end
    binned = [int(x*UNITS) for x in source]
    for i, amount in enumerate(source):
        removed = amount-F(binned[i],UNITS)
        high = anchor+(i+1)*width
        first -= removed*high
        second -= removed*high*high/2
    return binned,entropy_low,first,second


def pool_proposal(source, anchor, width, point_price, energy_price):
    middle = float(anchor) + float(width)*(np.arange(len(source))+.5)
    f = np.asarray(source,dtype=float)/(UNITS*float(width))
    weights = point_price*middle + .5*energy_price*middle**2
    roots, starts = [], []

    def block_root(a,b):
        demand = f[a:b].sum()
        if demand <= 0:
            return weights[a]-1e-14

        def diff(price):
            return np.sum(1/np.expm1(weights[a:b]-price))-demand

        if diff(0) >= 0:
            return 0.
        return brentq(diff,0.,weights[a]-1e-14,xtol=1e-10)

    for i,value in enumerate(f):
        price = max(0.,weights[i]-np.log1p(1/max(value,1e-300)))
        start = i
        while roots and price < roots[-1]-1e-10:
            start = starts.pop()
            roots.pop()
            price = block_root(start,i+1)
        starts.append(start)
        roots.append(price)
    offset = np.empty(len(f))
    for a,b,price in zip(starts,[*starts[1:],len(f)],roots):
        offset[a:b] = price
    desired = np.maximum(0,np.rint(float(width)*UNITS/np.expm1(weights-offset))).astype(np.int64)
    assert source[-1]==0
    target = desired.tolist()
    capacity = 0
    for j in range(len(target)-1,0,-1):
        # A line from source bin j-1 can use target bin j or any later bin.
        demand = source[j-1]
        target[j] = max(target[j],demand-capacity)
        capacity += target[j]-demand
        assert capacity >= 0
    return target


def certificate(host_energy, ticks, density, parameters, thinning=F(1)):
    anchor, width, stop, point_price, energy_price = parameters
    count = int((stop-anchor)/width)+1
    source, entropy_low, old_first, old_second = bin_sources(ticks,density,anchor,width,count,thinning)
    target = pool_proposal(source,anchor,width,point_price,energy_price)
    first, second = -old_first, -old_second
    result = entropy_low
    step = model.FLOOR.divide(D(width.numerator),D(width.denominator))
    for i,(old,new) in enumerate(zip(source,target)):
        x = anchor+i*width
        y = x+width/2
        first += F(new,UNITS)*y
        second += F(new,UNITS)*(y**2+width**2/12)/2
        if new:
            result = model.FLOOR.add(result,model.FLOOR.multiply(step,h_lower(F(new,UNITS)/width)))
    assert first>=0 and second>=0
    area = mask.interval(thinning+first)
    energy = host_energy*mask.interval(thinning**2) + mask.interval(second)
    energy_upper = F(str(round(float(energy.b),10)+2e-10))
    assert mask.interval(energy_upper).a>energy.b
    coefficient = iv.mpf(str(result))/iv.power(mask.interval(energy_upper),mask.interval(F(1,3)))
    cap = mask.interval(energy_upper)/(area*iv.sqrt(area))
    print("parameters",parameters,"thinning",thinning,"coefficient",coefficient.a,"cap",cap.a,"point cost",float(first),flush=True)
    return coefficient,cap


mask = model.mask


def main(exhaustive=False, lower_range=False):
    host_energy,ticks,density = model.data(
        height=12 if lower_range else 9, energy_height=64 if lower_range else 44,
        frequency=1800 if lower_range else 1300,
    )
    if exhaustive:
        for anchor in (".03",".08",".14",".20"):
            for point_price in (.025,.045,.06,.085,.12,.17,.22):
                for energy_price in (.95,1.05,1.18):
                    certificate(host_energy,ticks,density,(F(anchor),F(".003"),F(8),point_price,energy_price))
    elif lower_range:
        for thinning,anchor,point_price,energy_price,theta_0,theta_1,alpha,beta in (
            (".65",".023",.04,1.65,".383",".411",".027693259","2.472421406"),
            (".80",".028",.04,1.29,".411",".43",".033379653","2.330823845"),
        ):
            lower,cap = certificate(host_energy,ticks,density,(F(anchor),F(".0007"),F(8),point_price,energy_price),F(thinning))
            upper = iv.mpf(str(model.upper_entropy(theta_0,alpha,beta,frequency=3600)))/iv.power(iv.mpf(theta_0),mask.interval(F(1,3)))
            print(theta_0,theta_1,"coefficient lower",lower.a,"upper",upper.b,flush=True)
            assert lower.a > upper.b and cap.a > iv.mpf(theta_1).b
        print("PASS",flush=True)
    else:
        for anchor,point_price,energy_price,theta_0,theta_1,alpha,beta in (
            (".03",.04,1.0,".43",".466",".037492593","2.242375590"),
            (".03",.05,1.0,".466",".506",".045816","2.0890"),
            (".03",.06,1.04,".506",".57",".055809","1.9377"),
            (".08",.07,1.04,".57",".72",".073243","1.7273"),
            (".03",.12,1.05,".72",".78",".119601377","1.344571012"),
        ):
            lower,cap = certificate(host_energy,ticks,density,(F(anchor),F(".001"),F(8),point_price,energy_price))
            upper = iv.mpf(str(model.upper_entropy(theta_0,alpha,beta,frequency=3200)))/iv.power(iv.mpf(theta_0),mask.interval(F(1,3)))
            print(theta_0,theta_1,"coefficient lower",lower.a,"upper",upper.b,flush=True)
            assert lower.a > upper.b and cap.a > iv.mpf(theta_1).b
        print("PASS",flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--explore", action="store_true")
    parser.add_argument("--lower-range", action="store_true")
    args = parser.parse_args()
    main(args.explore,args.lower_range)
