from fractions import Fraction as Q
from math import isqrt

T1, T2 = Q(203, 30), Q(133, 18)
A1, A2 = Q(3000, 41209), Q(1296, 17689)
scale = 10**20

def sqrt_lower(value):
    return Q(isqrt(value.numerator * scale**2 // value.denominator), scale)

def phi_linear(I):
    return max(Q(0), I-3, (7*I-25)/3, (37*I-155)/9,
               5*I-Q(203,9), 6*I-Q(266,9))

ends = (*map(Q, range(1, 7)), T1)
fixed = [(i, sqrt_lower(i*i-i+2*phi_linear(i))) for i in ends]

def cubic(s, A, lower, upper):
    def G(i):
        return (A*i+1)*i*i-i

    def derivative_sign(i):
        return 4*G(i) - (s*((3*A*i+2)*i-1))**2

    if derivative_sign(lower) <= 0:
        upper = lower
    elif derivative_sign(upper) >= 0:
        lower = upper
    else:
        for _ in range(65):
            mid = (lower + upper) / 2
            if derivative_sign(mid) > 0:
                lower = mid
            else:
                upper = mid
    return upper - s*sqrt_lower(G(lower))

def bound(s):
    maximum_I = 4 / (A2*s*s)
    maximum_I = Q(-(-maximum_I.numerator // maximum_I.denominator))
    return max(max(i-s*u for i, u in fixed),
               cubic(s, A1, T1, T2), cubic(s, A2, T2, maximum_I))

s, end, step = Q(".005"), Q(".485"), Q(".0005")
moment = 4*s/(27*A2)
left = bound(s)
while s < end:
    right = bound(s+step)
    moment += step * (
        left * (s*s/2+s*step/3+step*step/12)
        + right * (s*s/2+2*s*step/3+step*step/4)
    )
    s += step
    left = right
assert 12 * Q(".0823") * moment < Q(".818121064904")
assert bound(Q(".666")) < Q("1.560942")
assert Q(".818121064904") + Q(".2375")*Q("1.560942") < Q("1.188844790")
