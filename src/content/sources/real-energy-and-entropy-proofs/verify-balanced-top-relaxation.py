"""Directed certificate for limited-occupancy top ranks in a mixed local law."""

import argparse
from fractions import Fraction as Q
from functools import lru_cache
from importlib import import_module
from math import ceil, comb

base = import_module("verify-poisson-relaxation")
D, UP, DOWN, NEAR = base.D, base.UP, base.DOWN, base.NEAREST
A, BOUNDARY, HIGH_TOP = Q(59, 5), Q(99, 100), Q(8, 5)
P = Q(3, 10)
DOUBLE = Q(0)
NECK, TOP_FACTOR = BOUNDARY, Q(1)
SLOTS = 10
HEAD, TAIL = Q(1, 32), Q(256)
CONCENTRATED = False


def derived_parameters():
    return (P / (1 - P), 1 - 1 / (BOUNDARY * HIGH_TOP),
            2 * (P+DOUBLE) / (HIGH_TOP**2 - BOUNDARY**2),
            A * TOP_FACTOR * (NECK**-2 - BOUNDARY**-2) / 2)


R, MAX_RATE, HIGH_DENSITY, TOP_MOMENT = derived_parameters()


def cast(value, context):
    return base.cast(value, context)


def carriers(mean):
    if mean <= TOP_MOMENT:
        argument = BOUNDARY**-2 + 2 * mean / (A*TOP_FACTOR)
        return A*TOP_FACTOR/3 * (argument * base.sqrt_lower(argument) - BOUNDARY**-3)
    upper = A*TOP_FACTOR/3 * (NECK**-3 - BOUNDARY**-3)
    argument = NECK**-2 + 2 * (mean-TOP_MOMENT) / A
    return upper + A/3 * (argument * base.sqrt_lower(argument) - NECK**-3)


def deficit_upper(mean):
    def contribution(density, endpoint, argument):
        offset=density*((argument-endpoint**-2)/2+endpoint**-3/(3*HIGH_TOP))
        return offset-density*argument*base.sqrt_lower(argument)/(3*HIGH_TOP)

    if mean <= TOP_MOMENT:
        argument=BOUNDARY**-2+2*mean/(A*TOP_FACTOR)
        value=contribution(A*TOP_FACTOR,BOUNDARY,argument)
    else:
        argument=min(HIGH_TOP**2,NECK**-2+2*(mean-TOP_MOMENT)/A)
        value=contribution(A*TOP_FACTOR,BOUNDARY,NECK**-2)+contribution(A,NECK,argument)
    return min(MAX_RATE * mean, value)


@lru_cache(maxsize=2048)
def local_tails(mean, slot_mean, marker, cutoff, slot_capacity=None):
    assert 0 < mean
    if slot_capacity is None:
        assert 0 <= slot_mean <= SLOTS
        p=slot_mean/SLOTS
        atoms=[comb(SLOTS,b)*p**b*(1-p)**(SLOTS-b) for b in range(SLOTS+1)]
    else:
        assert 0 <= slot_mean <= slot_capacity
        count=int(slot_capacity)
        p=slot_mean/slot_capacity
        extra=p*(slot_capacity-count)
        core=[comb(count,b)*p**b*(1-p)**(count-b) for b in range(count+1)]
        atoms=[(1-extra)*b+extra*a for a,b in zip([Q(0)]+core,core+[Q(0)])]
    mean_up, low, high = base.poisson_tails(mean, cutoff + 10)
    mux2 = UP.multiply(mean_up, mean_up)
    totals = [[D(0)] * cutoff for _ in range(3)]
    for b,atom in enumerate(atoms):
        if not atom:
            continue
        atom_lower, atom_upper = cast(atom,DOWN), cast(atom,UP)
        shift = b+marker
        for j in range(3,cutoff):
            v = low[max(0,j-shift)]
            flags = UP.multiply(mean_up,high[max(0,j-shift-1)])
            pairs = UP.multiply(mux2,high[max(0,j-shift-2)])
            if shift:
                flags = UP.add(flags,UP.multiply(shift,high[max(0,j-shift)]))
                cross = UP.multiply(2*shift,UP.multiply(mean_up,high[max(0,j-shift-1)]))
                pairs = UP.add(pairs,UP.add(cross,UP.multiply(shift*(shift-1),high[max(0,j-shift)])))
            totals[0][j] = DOWN.add(totals[0][j],DOWN.multiply(atom_lower,v))
            totals[1][j] = UP.add(totals[1][j],UP.multiply(atom_upper,flags))
            totals[2][j] = UP.add(totals[2][j],UP.multiply(atom_upper,pairs))
    max_shift = len(atoms)-1 + marker
    upper_mean = mean + max_shift
    pair_coefficient = upper_mean**2 + mean
    cube_coefficient = upper_mean**3 + 3*mean*upper_mean + mean
    coefficient = pair_coefficient + max(12*upper_mean,base.BETA*cube_coefficient)
    remainder = UP.multiply(cast(coefficient,UP),high[cutoff-max_shift-3])
    return totals,remainder


@lru_cache(maxsize=2048)
def upper_charges(i_high,d_low,d_high):
    top_min = d_low / MAX_RATE
    mu1 = i_high-top_min
    mu0 = mu1 + R*(d_high-d_low)
    j0 = top_min+R*d_low
    j1 = top_min-d_low
    cap0,cap1=slot_capacities() if CONCENTRATED else (None,None)
    cutoff = ceil(4*mu0)+4*(ceil(cap0)+1 if CONCENTRATED else SLOTS)+24
    f0,e0 = local_tails(mu0,j0,0,cutoff,cap0)
    result=[]
    prob_up,prob_down=cast(P,UP),cast(P,DOWN)
    q_up,q_down=cast(1-P,UP),cast(1-P,DOWN)
    for marker in ((0,1,2) if DOUBLE else (0,1)):
        f1,e1 = local_tails(mu1,j1,marker,cutoff,cap1)
        best = UP.add(UP.multiply(q_up,e0),UP.multiply(prob_up,e1))
        for j in range(3,cutoff):
            v = DOWN.add(DOWN.multiply(q_down,f0[0][j]),DOWN.multiply(prob_down,f1[0][j]))
            i = UP.add(UP.multiply(q_up,f0[1][j]),UP.multiply(prob_up,f1[1][j]))
            pp = UP.add(UP.multiply(q_up,f0[2][j]),UP.multiply(prob_up,f1[2][j]))
            best=max(best,*(base.affine_upper(pp,i,v,*branch) for branch in base.AFFINE))
            best=max(best,*(base.cubic_upper(pp,i,v,*branch) for branch in base.CUBIC))
        result.append(Q(best))
    return result


def normalized_excess(i_low,i_high,d_low,d_high):
    j_high=HIGH_TOP*base.sqrt_upper(2*A*d_high)
    bottom=max(Q(0),i_low-j_high)
    argument=HIGH_TOP**2+2*bottom/A
    correction=A/3*(argument*base.sqrt_lower(argument)-HIGH_TOP**3)-HIGH_TOP*bottom
    center = max(carriers(i_low), HIGH_TOP*(i_low-d_high)+max(Q(0),correction))
    charges=upper_charges(i_high,d_low,d_high)
    c0,cp=charges[:2]
    high_mean=P+DOUBLE
    extra=DOUBLE/P
    alpha=1/HIGH_TOP
    beta=1/(2*HIGH_DENSITY*HIGH_TOP**3)
    # A quadratic minorant to the square of the carrier budget in the high mean.
    slope=(1+extra)*(cp-c0)/high_mean-2*center*alpha
    quadratic=alpha**2+2*center*beta
    if extra:
        quadratic-=extra*(charges[2]-2*cp+c0)/high_mean**2
    at_right=slope*high_mean-quadratic*high_mean**2
    maximum=max(0,at_right)
    if quadratic>0:
        h=min(high_mean,max(0,slope/(2*quadratic)))
        maximum=max(maximum,slope*h-quadratic*h*h)
    difference=c0-center**2+maximum
    return 1+difference/center**2


def moment_bounds(i_high):
    m=ceil(max(1,R)*deficit_upper(A*HIGH_TOP**2))
    mu=i_high
    high_mean=P+DOUBLE
    pairs=mu**2+2*high_mean*mu+m*m+2*high_mean*m+2*DOUBLE
    cube=(mu**3+(3+3*high_mean)*mu**2+(3*m*m+1+6*high_mean*(m+1)+6*DOUBLE)*mu
          +m**3+3*m*m+high_mean*(3*m*m+6*m+1)+6*DOUBLE*(m+1))
    return pairs+max(12*(mu+high_mean),base.BETA*cube)


def slot_capacities():
    jmax=TOP_MOMENT+A*(HIGH_TOP**2-NECK**-2)/2
    arg=HIGH_TOP**2
    dmax=(TOP_MOMENT-A*TOP_FACTOR*(NECK**-3-BOUNDARY**-3)/(3*HIGH_TOP)
          +A*(arg-NECK**-2)/2-A*(HIGH_TOP**3-NECK**-3)/(3*HIGH_TOP))
    return jmax+R*dmax,jmax-dmax


def analytic_ends():
    assert 1/HIGH_TOP < NECK <= BOUNDARY <= HIGH_TOP
    assert 0 < TOP_FACTOR <= 1
    high_mean=P+DOUBLE
    assert 0<P<1 and 0<=DOUBLE<=P
    assert 2*DOUBLE*HIGH_TOP**2<=high_mean**2
    cap0,cap1=slot_capacities()
    if CONCENTRATED:
        def pair_multiplier(cap):
            count=int(cap)
            return 1-(count+(cap-count)**2)/cap**2

        assert ((1-P)*pair_multiplier(cap0)*((1+R)*BOUNDARY-R/HIGH_TOP)**2
                +P*pair_multiplier(cap1)/HIGH_TOP**2) < 1
    else:
        assert cap0 < SLOTS
        assert BOUNDARY**2*(1-Q(1,SLOTS))*(1+R*MAX_RATE**2) < 1
    rate=1+R*MAX_RATE
    near_zero=(rate**3*BOUNDARY**2+Q(3,4)*rate**2*BOUNDARY*HIGH_TOP
               +6*DOUBLE*rate*HIGH_TOP**2/high_mean**2)
    assert 7*HEAD*near_zero < 1
    m=ceil(max(1,R)*deficit_upper(A*HIGH_TOP**2))
    assert TAIL >= TOP_MOMENT
    kappa=NECK**-2-2*TOP_MOMENT/A
    gamma=NECK**-3-TOP_FACTOR*(NECK**-3-BOUNDARY**-3)
    root=base.sqrt_lower(kappa+2*TAIL/A)
    budget=(
        A*A/9*(kappa**3-2*gamma*kappa**2/root+gamma**2),
        2*A/9*(3*kappa**2-4*gamma*kappa/root),
        Q(4,9)*(3*kappa-2*gamma/root),
        8/(9*A),
    )
    affine=(m*m+2*high_mean*m+2*DOUBLE+12*high_mean,2*high_mean+12,Q(1),Q(0))
    beta=base.BETA
    cubic=(
        m*m+2*high_mean*m+2*DOUBLE+beta*(
            m**3+3*m*m+high_mean*(3*m*m+6*m+1)+6*DOUBLE*(m+1)),
        2*high_mean+beta*(3*m*m+1+6*high_mean*(m+1)+6*DOUBLE),
        1+(3+3*high_mean)*beta,
        beta,
    )
    for charge in (affine,cubic):
        diff=tuple(b-c for b,c in zip(budget,charge))
        for j in range(4):
            assert sum(comb(k,j)*diff[k]*TAIL**(k-j) for k in range(j,4)) > 0


def entropy():
    log_a=NEAR.next_minus(NEAR.ln(cast(A,DOWN)))
    log_b=NEAR.next_plus(NEAR.ln(cast(BOUNDARY,UP)))
    low=DOWN.multiply(cast(BOUNDARY,DOWN),DOWN.subtract(DOWN.add(log_a,5),UP.multiply(4,log_b)))
    taper=NEAR.next_minus(NEAR.ln(cast(TOP_FACTOR,DOWN)))
    low=DOWN.add(low,DOWN.multiply(cast(BOUNDARY-NECK,UP),taper))
    upper_density=cast(HIGH_DENSITY,DOWN)
    first=NEAR.next_minus(NEAR.ln(DOWN.add(1,upper_density)))
    second=NEAR.next_minus(NEAR.ln(DOWN.add(1,DOWN.divide(1,upper_density))))
    high=DOWN.multiply(cast(HIGH_TOP-BOUNDARY,DOWN),DOWN.add(first,DOWN.multiply(upper_density,second)))
    return DOWN.add(low,high)


def verify():
    analytic_ends()
    cuts=[x for x in (HEAD,Q(1,8),Q(1,2),1,2,4,8,16,32,64,128) if x<TAIL]+[TAIL]
    count=0
    worst=Q(0)
    for begin,end in zip(cuts,cuts[1:]):
        stack=[(Q(begin),Q(end),Q(0),deficit_upper(Q(end)),0)]
        while stack:
            lo,hi,d_lo,d_hi,depth=stack.pop()
            if d_lo>deficit_upper(hi):
                continue
            d_hi=min(d_hi,deficit_upper(hi))
            moment=moment_bounds(hi)/carriers(lo)**2
            if moment < 1:
                count+=1
                worst=max(worst,moment)
                continue
            bound=normalized_excess(lo,hi,d_lo,d_hi)
            if bound < 1:
                count+=1
                worst=max(worst,bound)
                continue
            assert depth<38,(lo,hi,d_lo,d_hi,float(bound))
            if hi-lo>3*(d_hi-d_lo):
                mid=(lo+hi)/2
                stack.extend(((mid,hi,d_lo,d_hi,depth+1),(lo,mid,d_lo,d_hi,depth+1)))
            else:
                mid=(d_lo+d_hi)/2
                stack.extend(((lo,hi,mid,d_hi,depth+1),(lo,hi,d_lo,mid,depth+1)))
        print("completed",begin,end,"cells",count,flush=True)
    value=entropy()
    assert value>D("7.928")
    print("worst directed relative bound",cast(worst,UP))
    print("entropy lower bound",value)
    print("PASS")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--taper",action="store_true")
    parser.add_argument("--tail-only",action="store_true")
    parser.add_argument("--concentrated",action="store_true")
    parser.add_argument("--profile",type=Q,nargs=6,metavar=("A","B","Y","P","NECK","FACTOR"))
    parser.add_argument("--high-double",type=Q,default=Q(0))
    parser.add_argument("--analytic-head",type=Q)
    parser.add_argument("--analytic-tail",type=Q)
    args=parser.parse_args()
    CONCENTRATED=args.concentrated
    if args.taper:
        A,BOUNDARY,HIGH_TOP=Q(12),Q(1),Q(8,5)
        P,NECK,TOP_FACTOR=Q(9,25),Q(9,10),Q(39,50)
        R,MAX_RATE,HIGH_DENSITY,TOP_MOMENT=derived_parameters()
        TAIL=Q(128)
    if args.profile:
        A,BOUNDARY,HIGH_TOP,P,NECK,TOP_FACTOR=args.profile
        R,MAX_RATE,HIGH_DENSITY,TOP_MOMENT=derived_parameters()
    if args.high_double:
        DOUBLE=args.high_double
        P-=DOUBLE
        R,MAX_RATE,HIGH_DENSITY,TOP_MOMENT=derived_parameters()
    if args.analytic_head:
        HEAD=args.analytic_head
    if args.analytic_tail:
        TAIL=args.analytic_tail
    if args.tail_only:
        analytic_ends()
        print("analytic ends PASS",HEAD,TAIL)
        print("entropy lower bound",entropy())
    else:
        verify()
