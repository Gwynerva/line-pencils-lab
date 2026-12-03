"""Independent planar certificate by exact edge intersections and Decimal logs."""

import argparse
from collections import defaultdict
from decimal import Context, Decimal, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction
from math import gcd, isqrt


F = Fraction
D = Decimal
CTX = Context(prec=50, rounding=ROUND_FLOOR)
UP = Context(prec=50, rounding=ROUND_CEILING)
SHAPES = {
    "two-corners": (".0164", ".7126", ".1049", ".4387", ".2718"),
    "stretched": (".0103", ".8389", ".0585", ".6451", ".29465"),
}
UPPER_CHAINS = {
    "many-corners": (
        ("0", "1"), (".00455", ".79782"), (".01595", ".68804"), (".04173", ".59103"),
        (".09081", ".50324"), (".35330", ".22763"), (".69110", ".04667"),
        (".80065", ".03489"), (".87068", ".01389"), (".92619", ".00573"), ("1", "0"),
    ),
}


def polygon(shape, aspect):
    if shape in UPPER_CHAINS:
        vertices = [(0, 0), *UPPER_CHAINS[shape]]
    else:
        a, b, c, d, t = map(F, SHAPES[shape])
        vertices = [(0, 0), (0, 1), (a, b), (c, d), (t, t), (d, c), (b, a), (1, 0)]
    return tuple((F(x) / aspect, F(y)) for x, y in vertices)


def lower_rational(x):
    # Keep the Decimal conversion small even when critical geometric fractions
    # have a large common denominator.
    scale = 10**29
    tick = x.numerator * scale // x.denominator
    return CTX.divide(D(tick), D(scale))


def lower_log(x):
    return CTX.next_minus(CTX.ln(x))


def projection_sections(vertices, a, b):
    z = [b * x + a * y for x, y in vertices]
    cuts = sorted(set(z))
    transverse = [y if b else x for x, y in vertices]
    edges = []
    for start, finish, c0, c1 in zip(z,z[1:]+z[:1],transverse,transverse[1:]+transverse[:1]):
        if start != finish:
            slope = (c1-c0)/(finish-start)
            edges.append((min(start,finish),max(start,finish),c0-start*slope,slope))
    for lo, hi in zip(cuts, cuts[1:]):
        d = hi - lo
        mid = (lo+hi)/2
        hits = sorted((offset+mid*slope,slope) for start,finish,offset,slope in edges if start < mid < finish)
        assert len(hits)%2 == 0
        mid_value = sum((y[0]-x[0] for x,y in zip(hits[::2],hits[1::2])),F(0))/(b or 1)
        slope = sum((y[1]-x[1] for x,y in zip(hits[::2],hits[1::2])),F(0))/(b or 1)
        left, right = mid_value - slope*d/2, mid_value + slope*d/2
        assert left >= 0 and right >= 0
        yield d, left, right


def main(vertices, height, target):
    shifts = defaultdict(F)
    for b in range(height + 1):
        for a in range(-height, height + 1):
            if gcd(a, b) != 1 or (b == 0 and a != 1):
                continue
            for width, start, end in projection_sections(vertices, a, b):
                low, high = sorted((start, end))
                if low < high:
                    weight = width / (high - low)
                    shifts[low] += weight
                    shifts[high] -= weight

    integral = D(0)
    pos = F(0)
    density_lower = density_upper = D(0)
    for level, change in sorted((x,d) for x,d in shifts.items() if d):
        assert density_upper >= 0 and level >= pos
        if density_lower > 0 and level != pos:
            f = density_lower
            if f:
                first = lower_log(CTX.add(D(1), f))
                second = lower_log(CTX.add(D(1), CTX.divide(D(1), f)))
                total = CTX.add(first, CTX.multiply(f, second))
                integral = CTX.add(integral, CTX.multiply(lower_rational(level - pos), total))
        density_lower = CTX.add(density_lower, lower_rational(change))
        density_upper = UP.add(density_upper, UP.divide(D(change.numerator), D(change.denominator)))
        pos = level
    assert density_lower <= 0 <= density_upper

    rho = -sum(x * v - y * u for (x, y), (u, v) in zip(vertices, vertices[1:] + vertices[:1])) / 2
    assert 0 < rho < 1
    scale = 10**50
    root_up = isqrt(rho.numerator * scale**2 // rho.denominator) + 1
    divisor = CTX.divide(D(root_up), D(scale))
    lower = CTX.divide(integral, divisor)
    print("independent lower bound", lower, "area", rho, "breakpoints", len(shifts))
    assert lower > target
    print("PASS")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shape", choices=[*SHAPES, *UPPER_CHAINS], default="two-corners")
    parser.add_argument("--aspect", type=F, default=F(1))
    parser.add_argument("--height", type=int, default=55)
    parser.add_argument("--target", type=D, default=D("6.80145743"))
    args = parser.parse_args()
    assert args.aspect >= 1 and args.height >= 1
    main(polygon(args.shape, args.aspect), args.height, args.target)
