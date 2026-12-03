"""Directed proof of an entropy bound with priced anchor and incidence moments."""

import argparse
from decimal import localcontext
from functools import lru_cache
from importlib import import_module
from math import isqrt

import numpy as np
from scipy.optimize import minimize

lorentz = import_module("verify-lorentz-upper")
D, Q = lorentz.D, lorentz.Q
DOWN, UP, ROUND = lorentz.DOWN, lorentz.UP, lorentz.NEAREST
C, S = lorentz.C, lorentz.S
PENALTY = lorentz.DUAL_D
TAIL_PRICE = lorentz.TAIL_PRICE
BUDGET = lorentz.BUDGET
CAST = lorentz.decimal_bound
BASE_UPPER = D("9.060686212996")
LAST_RANK = D(8)
ANCHOR_TAIL_RATIO = Q(2,225)


def psi(x):
    return -np.log(-np.expm1(-x))


def lower_gain(weight, extra):
    new_weight = DOWN.add(weight, extra)
    if new_weight <= 0:
        return None
    if not extra:
        return D(0)
    old_exp = ROUND.next_minus(ROUND.exp(weight.copy_negate()))
    new_exp = ROUND.next_plus(ROUND.exp(new_weight.copy_negate()))
    ratio = DOWN.divide(DOWN.subtract(1, new_exp), UP.subtract(1, old_exp))
    return ROUND.next_minus(ROUND.ln(ratio))


def base(x, a):
    return Q(lorentz.base_weight(x)) + Q(PENALTY) * max(0, Q(x-a)) ** 2 / Q(x)


def anchor(x, a):
    return max(0, 1-Q(a)/Q(x))


@lru_cache(maxsize=256)
def rank_intervals(a, step):
    intervals = []
    for left, end in ((min(S, a), S), (S, LAST_RANK)):
        while left < end:
            right = min(end, left+step)
            intervals.append((left, right))
            left = right
    return tuple(intervals)


def support_price(a, b, low, high, floor, prices, hinge_upper):
    price_a, price_i, price_b = prices[:3]
    assert price_b <= 0 or hinge_upper is not None
    value = (price_a * Q(b if price_a > 0 else a)
            + price_i * (high if price_i > 0 else low)
            + price_b * (hinge_upper if price_b > 0 else floor))
    if len(prices)==4:
        price_w = prices[3]
        endpoint = Q(a if price_w>0 else b)
        value += price_w*(1-endpoint*endpoint+3*ANCHOR_TAIL_RATIO)
    return value


def tangent_candidate(lo, hi, slope, offset):
    """Bounds for I - s sqrt(I² + (2a - 1)I - 2b)."""
    scale = 10**23
    linear = 2*slope-1
    p_lo, p_hi = (x*x+linear*x-2*offset for x in (lo, hi))
    if p_lo <= 0 or p_hi <= 0:
        return None
    floor_sqrt = lorentz.square_root_lower
    ceil_sqrt = lambda x: Q(isqrt(x.numerator*scale**2//x.denominator)+1,scale)
    cap = max(lo-Q(S)*floor_sqrt(p_lo), hi-Q(S)*floor_sqrt(p_hi))
    lower = lo-Q(S)*ceil_sqrt(p_hi)
    curvature = linear*linear/4+2*offset
    if curvature > 0:
        lower = max(lower, floor_sqrt(curvature*(1-Q(S)**2))-linear/2)
    return cap, lower


def crossing_candidates(lo,hi,full):
    primary_cap,primary=lorentz.hinge_cap(lo,hi,True)
    candidates=[(primary_cap,primary,Q(1),Q(1))]
    if not full or lo < Q(6) or hi > Q(9):
        return candidates
    floor=lorentz.HINGE_FLOOR
    center=(lo+hi)/2
    alternatives=[]
    for threshold,beta in lorentz.CUBICS:
        for offset in map(Q,("0",".08",".18",".35")):
            tangent=max(threshold,center+offset)
            slope=3*beta*tangent*tangent/2
            intercept=beta*tangent**3
            values=tangent_candidate(lo,hi,slope,intercept)
            if values is None:
                continue
            cap,lower=values
            if cap<floor:
                return [(cap,("linear",slope,intercept),Q(1),Q(1))]
            factor_low=1/(1-max(0,lower-floor)/(2*(hi-floor)))
            factor_high=1/(1-max(0,cap-floor)/(2*(lo-floor)))
            alternatives.append((cap,("linear",slope,intercept),factor_low,factor_high))
    alternatives.sort(key=lambda result:result[0])
    return candidates+alternatives[:4]


def tail_error(b, prices):
    price_a, price_i, price_b = map(abs, prices[:3])
    price_w = prices[3] if len(prices)==4 else Q(0)
    if all(price>=0 for price in prices):
        return D(0)
    scale, extent = Q("0.0823"), Q("0.485")
    base_slope = 4*scale*extent**3+Q(C)
    base_intercept = -3*scale*extent**4-Q(C)*Q(S)
    assert 14*LAST_RANK >= 15*b
    new_penalty=Q(PENALTY)+price_w
    new_tail_price=Q(TAIL_PRICE)+ANCHOR_TAIL_RATIO*price_w
    assert new_penalty>=0 and 0<=new_tail_price<=ANCHOR_TAIL_RATIO*new_penalty
    if price_w:
        slope = new_penalty+base_slope+new_tail_price+prices[1]+prices[2]
        intercept = 2*new_penalty*Q(b)+max(0,-prices[0])-base_intercept+prices[2]*Q(S)
    else:
        slope = new_penalty+base_slope+new_tail_price-price_i-price_b
        intercept = 2*new_penalty*Q(b) + price_a - base_intercept
    if slope <= 0:
        return None
    first = CAST(Q(LAST_RANK)*slope-intercept, DOWN)
    if first <= 0:
        return None
    exponent = ROUND.next_plus(ROUND.exp(first.copy_negate()))
    return UP.divide(exponent, DOWN.multiply(CAST(slope, DOWN), DOWN.subtract(1, exponent)))


@lru_cache(maxsize=131072)
def get_lorentz(x, lo, hi, z, floor):
    assert floor == lorentz.HINGE_FLOOR
    return Q(lorentz.lorentz_tail(Q(x),lo,hi,z))


@lru_cache(maxsize=32768)
def get_clip(x, hi, clip, floor):
    assert floor == lorentz.HINGE_FLOOR
    return lorentz.clip_weight(Q(x),hi,clip)


def exact_attempt(a,b,lo,hi,cross_cap,clip,mix,z,prices,step,factor_low,factor_high,hinge_upper=None):
    floor=lorentz.HINGE_FLOOR
    rho=min(Q(1),Q(S)/Q(b))
    anchor_cap=rho+(1-rho)*hi
    tail_cost=factor_high*Q(S)**2*z/(2*(lo-floor))
    cost=hinge_upper if mix is None else mix*(cross_cap+tail_cost)+(1-mix)*anchor_cap
    dist=max(0,Q(a-lorentz.STAR_HI),Q(lorentz.STAR_LO-b))
    total=CAST(Q(PENALTY)*dist**2-3*Q(TAIL_PRICE)+Q(C)*(BUDGET-cost)
               -support_price(a,b,lo,hi,floor,prices,hinge_upper),DOWN)
    tail=tail_error(b,prices)
    if tail is None:
        return -D(1)
    total=DOWN.subtract(total,tail)
    pa,pj,pb=prices[:3]
    pw=prices[3] if len(prices)==4 else Q(0)
    if pw:
        assert Q(PENALTY)+pw >= 0
        assert 0<=Q(TAIL_PRICE)+ANCHOR_TAIL_RATIO*pw<=ANCHOR_TAIL_RATIO*(Q(PENALTY)+pw)
    for xl,xr in rank_intervals(a,step):
        extra=Q(TAIL_PRICE)*min(Q(xl),15*max(0,Q(xl-b)))
        if xl>=S:
            if mix is not None:
                extra+=(1-mix)*Q(C)*Q(S)/Q(b)*max(0,Q(a-xr))
            extra+=pj*Q(xl if pj>0 else xr)+pb*Q((xl if pb>0 else xr)-S)
        extra+=pa*anchor(xl,b) if pa>0 else pa*anchor(xr,a)
        if pw:
            x_end,a_end=(Q(xl),Q(b)) if pw>0 else (Q(xr),Q(a))
            shift=max(Q(0),x_end-a_end)
            extra+=pw*(shift**2/x_end+ANCHOR_TAIL_RATIO*min(x_end,15*shift))
        if mix:
            extra+=mix*factor_low*(get_lorentz(xl,lo,hi,z,floor)+get_clip(xl,hi,clip,floor))
        weight=CAST(base(xr,a), UP) if extra>=0 else CAST(base(xl,b),DOWN)
        score=lower_gain(weight,CAST(extra,DOWN))
        if score is None:
            return -D(1)
        total=DOWN.add(total,DOWN.multiply(xr-xl,score))
    return total


def fast_ranking(a,b,lo,hi,cross_cap,clip,step,anchors,factor_low,factor_high,hinge_upper=None,
                 reprice=False):
    l,r=np.array(rank_intervals(a,step),dtype=float).T
    h=r-l
    aa,bb,jj,kk,s,cc=map(float,(a,b,lo,hi,S,C))
    floor=float(lorentz.HINGE_FLOOR)
    p=float(PENALTY);tau=float(TAIL_PRICE)
    rho=min(1,s/bb)
    anchor_cap=rho+(1-rho)*kk
    dd=p*max(0,aa-float(lorentz.STAR_HI),float(lorentz.STAR_LO)-bb)**2
    tail=tau*np.minimum(l,15*np.maximum(0,l-bb))
    middle=cc*s/bb*np.maximum(0,aa-r)*(l>=s)
    bweight=lambda x:.0823*(.485**4+4*.485**3*(x-.485))+cc*np.maximum(0,x-s)
    wplus=bweight(r)+p*np.maximum(0,r-aa)**2/r
    wminus=bweight(l)+p*np.maximum(0,l-bb)**2/l
    cv=np.array([float(get_clip(D(str(x)),hi,clip,lorentz.HINGE_FLOOR)) for x in l])
    ylo,yhi=jj-floor,kk-floor
    af=l-1/s; ar=(floor-1+np.sqrt(np.asarray(anchors,dtype=float))[:,None]*np.sqrt(np.maximum(0,1-1/l**2)))*l
    y=np.clip(np.divide(ar,np.abs(af),out=np.full_like(ar,np.inf),where=af!=0),ylo,yhi)
    gain=float(factor_low)*((l>=1)*cc*s*s*np.maximum(0,af*y+ar)**2/(2*l*y)+cv)
    mix_values=np.asarray(lorentz.MIXES,dtype=float)
    m=mix_values[:,None,None]
    dv=tail+(1-m)*middle+m*gain
    const=dd-3*tau+cc*(float(BUDGET)-(1-m[:,:,0])*anchor_cap-m[:,:,0]*(float(cross_cap)+float(factor_high)*s*s*np.asarray(anchors,dtype=float)/(2*ylo)))
    w0=np.where(dv>=0,wplus,wminus)
    old=const+((psi(w0)-psi(w0+dv))*h).sum(axis=2)
    order=np.unravel_index(np.argsort(old,axis=None)[-5:],old.shape)
    low_shape=np.array([np.maximum(0,1-bb/l),l*(l>=s),(l-s)*(l>=s)])
    high_shape=np.array([np.maximum(0,1-aa/r),r*(l>=s),(r-s)*(l>=s)])
    rhs1=np.array([aa,jj,floor])
    rhs2=np.array([bb,kk,float(hinge_upper) if hinge_upper is not None else floor])
    limits=[(-.3,.3),(-.035,.10),(-.3,.3 if hinge_upper is not None else 0)]
    if reprice:
        ratio=float(ANCHOR_TAIL_RATIO)
        lr=np.maximum(0,l-bb)
        rr=np.maximum(0,r-aa)
        low_shape=np.vstack((low_shape,lr**2/l+ratio*np.minimum(l,15*lr)))
        high_shape=np.vstack((high_shape,rr**2/r+ratio*np.minimum(r,15*rr)))
        rhs1=np.append(rhs1,1-bb**2+3*ratio)
        rhs2=np.append(rhs2,1-aa**2+3*ratio)
        limits.append((-.8,.6))
    output=[]
    best_estimate=-1.
    ranked=[]
    for i,j in zip(*order):
        ranked.append((dv[i,j],const[i,j],lorentz.MIXES[i],anchors[j],old[i,j]))
    if hinge_upper is not None:
        constant=dd-3*tau+cc*(float(BUDGET)-float(hinge_upper))
        value=constant+np.dot(h,psi(wplus)-psi(wplus+tail))
        ranked.append((tail,constant,None,Q(0),value))
    for e,constant,mix,z,old_value in ranked:
        def fun(v):
            shape=np.where(v[:,None]>0,low_shape,high_shape)
            rhs=np.where(v>0,rhs2,rhs1)
            ep=e+v@shape
            w=np.where(ep>=0,wplus,wminus)
            u=w+ep
            if np.min(u)<=0:
                return 1e5+abs(np.min(u)),np.zeros(len(limits))
            value=constant+np.dot(h,psi(w)-psi(u))-v@rhs
            density=np.exp(-u)/(-np.expm1(-u))
            gradient=rhs-shape@(h*density)
            return -value,gradient
        old_price=(Q(0),)*len(limits)
        output.append((old_value,mix,z,old_price))
        f=minimize(fun,np.zeros(len(limits)),jac=True,method="L-BFGS-B",
                   bounds=limits, options={"maxiter":50 if reprice else 35,"ftol":2e-10})
        prices=tuple(Q(round(float(v)*100000),100000) for v in f.x)
        approx=-fun(np.asarray(prices,dtype=float))[0]
        if prices!=old_price:
            output.append((approx,mix,z,prices))
        best_estimate=max(best_estimate,old_value,approx)
    return sorted(output,key=lambda candidate:candidate[0],reverse=True),best_estimate


def verify(target,max_depth,full,from_incidence,until_incidence,reprice=False):
    floor=lorentz.HINGE_FLOOR
    assert Q(TAIL_PRICE)<=2*Q(PENALTY)/15**2
    assert Q(C)*(BUDGET-floor)+Q(".00518")>Q(target)
    ends=(Q(13,4),Q(27,8),Q(7,2),*lorentz.INCIDENCE_ENDPOINTS,Q(12 if reprice else 11))
    if reprice:
        ends=(Q(3,2),Q(3),*ends)
        assert floor<ends[0] and lorentz.hinge_cap(Q(1),ends[0])<floor
    else:
        assert lorentz.hinge_cap(Q(1),Q(3))<floor
        assert lorentz.hinge_cap(Q(3),ends[0])<floor
    assert lorentz.cubic_falling(ends[-1],lorentz.CUBICS[-1][1])
    assert lorentz.cubic_hinge_upper(ends[-1],ends[-1],lorentz.CUBICS[-1][1])<floor
    start_a=D(".575") if reprice else (D(".605") if target>D(".0405") else D(".610"))
    end_a=D(".955") if reprice else D(".935")
    assert PENALTY*(lorentz.STAR_LO-start_a)**2>target
    assert PENALTY*(end_a-lorentz.STAR_HI)**2>target
    batch=D(".01")
    a_edges=[start_a+batch*i for i in range(int((end_a-start_a)/batch)+1)]
    if a_edges[-1]<end_a:
        a_edges.append(end_a)
    start_cells=list(reversed(list(zip(a_edges,a_edges[1:]))))
    start=max(ends[0],from_incidence) if from_incidence is not None else ends[0]
    stop=min(ends[-1],until_incidence) if until_incidence is not None else ends[-1]
    assert start < stop
    active_edges=(start,*(cut for cut in ends if start < cut < stop),stop)

    def incidence(lo,hi):
        candidates=crossing_candidates(lo,hi,full)
        if any(cap<floor for cap,*_ in candidates):
            return D(1),None
        candidates=[(cap,lorentz.choose_clip(lo,hi,branch),fmin,fmax)
                    for cap,branch,fmin,fmax in candidates]
        anchors=[lorentz.square_factor(s,lo,floor)*z*z for s,z in lorentz.TESTS]
        anchors+=list(map(lambda x:Q(x,10)**2,(0,2,4,6,8,9,10,11,12,13,14)))
        anchors=tuple(dict.fromkeys(anchors))
        stack=list(start_cells)
        min_gain=D(1)
        while stack:
            a,b=stack.pop()
            rho=min(1,Q(S)/Q(b))
            if rho+(1-rho)*hi<floor:
                continue
            drop=PENALTY*max(0,a-lorentz.STAR_HI,lorentz.STAR_LO-b)**2
            if drop>target:
                min_gain=min(min_gain,drop)
                continue
            value=D(-1)
            steps=(D(".012"),D(".003"),D(".001")) if b-a<D(".002") else (D(".012"),D(".003"))
            if full and b-a<D(".0008"):
                steps+=(D(".0005"),)
                if reprice:
                    steps+=(D(".00025"),)
            for step in steps:
                for cap,clip,fmin,fmax in candidates:
                    hinge_upper=min(cap,rho+(1-rho)*hi) if reprice else None
                    ranked,forecast=fast_ranking(a,b,lo,hi,cap,clip,step,anchors,fmin,fmax,
                                                 hinge_upper,reprice=reprice)
                    if forecast < float(target)-2e-6:
                        continue
                    for _,mix,z,price in ranked[:3]:
                        value=max(value,exact_attempt(a,b,lo,hi,cap,clip,mix,z,price,step,fmin,fmax,
                                                      hinge_upper))
                        if value>target:
                            break
                    if value>target:
                        break
                if value>target:
                    break
            if value<=target:
                if b-a>(D(".0003125") if reprice else (D(".000625") if full else D(".00125"))):
                    middle=(a+b)/2
                    stack.extend(((middle,b),(a,middle)))
                    continue
                return min_gain,(a,b,value)
            min_gain=min(min_gain,value)
        return min_gain,None

    minimum=D(1)
    pending=[(lo,hi,0) for lo,hi in reversed(list(zip(active_edges,active_edges[1:])))]
    while pending:
        lo,hi,depth=pending.pop()
        v,bad=incidence(lo,hi)
        if bad:
            assert depth<max_depth,(lo,hi,bad,v)
            mid=(lo+hi)/2
            pending.extend(((mid,hi,depth+1),(lo,mid,depth+1)))
            print("Refine",lo,hi,bad,flush=True)
        else:
            minimum=min(minimum,v)
            print("Completed",lo,hi,"minimum",minimum,flush=True)
    if start==ends[0] and stop==ends[-1]:
        print("Certified upper:",BASE_UPPER-target,flush=True)
    else:
        print("Certified gain", target, "for", start, "<= I <=", stop,flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gain",type=D,default=D(".040"))
    parser.add_argument("--floor",type=Q,default=Q("1.41"))
    parser.add_argument("--max-depth",type=int,default=6)
    parser.add_argument("--full-cubic",action="store_true")
    parser.add_argument("--reprice-anchor",action="store_true")
    parser.add_argument("--from-incidence",type=Q)
    parser.add_argument("--until-incidence",type=Q)
    args=parser.parse_args()
    lorentz.HINGE_FLOOR=args.floor
    with localcontext(ROUND):
        verify(args.gain,args.max_depth,args.full_cubic,args.from_incidence,args.until_incidence,
               args.reprice_anchor)
