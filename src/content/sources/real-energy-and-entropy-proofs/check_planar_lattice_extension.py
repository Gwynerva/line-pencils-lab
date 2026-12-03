"""Certify a rightward transport and shared columns for a planar mask."""

import argparse
from collections import defaultdict
from fractions import Fraction
from importlib.machinery import SourceFileLoader
from pathlib import Path

import numpy as np
from mpmath import iv


iv.dps = 35
base = SourceFileLoader(
    "planar_mask_certificate", str(Path(__file__).with_name("check_planar_lattice_entropy.py"))
).load_module()
F = Fraction


def histogram(changes, anchor, width, count, units):
    source = defaultdict(F)
    low = defaultdict(F)
    source_moment = F(0)
    left = density = F(0)
    for right, change in changes:
        assert density >= 0
        if right > left and density:
            if left < anchor:
                low[left] += density
                low[min(right, anchor)] -= density
            while right > max(left, anchor):
                left = max(left, anchor)
                span = (left - anchor) // width
                assert 0 <= span < count
                border = min(right, anchor + (span + 1) * width)
                source[span] += (border - left) * density
                source_moment += (border**2 - left**2) * density / 2
                left = border
        left, density = right, density + change
    assert density == 0
    binned = [int(source[i] * units) for i in range(count)]
    source_moment -= sum((amount - F(binned[i], units)) * (anchor + (i + 1) * width) for i, amount in source.items())
    return binned, source_moment, low


def suggest(source, anchor, width, units, beta):
    """The floating convex minorant only proposes integer output masses."""
    count = len(source)
    mass = sum(source)
    cumulative = np.cumsum([0, *source], dtype=np.float64)
    nodes = float(anchor) + float(width) * np.arange(count + 1)
    transformed_x = np.exp(-beta * nodes)
    transformed_y = np.exp(-beta * (mass - cumulative) / units)
    hull = [(0.0, 1.0)]
    for x, y in zip(transformed_x[::-1], transformed_y[::-1]):
        while len(hull) >= 2:
            x0, y0 = hull[-2]
            x1, y1 = hull[-1]
            if (y1 - y0) * (x - x1) < (y - y1) * (x1 - x0):
                break
            hull.pop()
        hull.append((x, y))
    xs, ys = np.array(hull).T
    target = np.interp(transformed_x, xs, ys)
    target = mass + units * np.log(np.maximum(target, np.finfo(float).tiny)) / beta
    used = available = 0
    output = []
    for i, amount in enumerate(source):
        candidate = max(used, round(target[i + 1]))
        if i == count - 1:
            candidate = mass
        current = min(candidate, available)
        assert current >= used
        output.append(current - used)
        used = current
        available += amount
    assert used == available == mass
    return output


def guaranteed_shifts(source, target):
    """Match identical ordered masses and count their guaranteed increments."""
    old = [(i, f) for i, f in enumerate(source) if f]
    new = [(j, f) for j, f in enumerate(target) if f]
    i = j = 0
    increments = defaultdict(int)
    left, right = old[i][1], new[j][1]
    while i < len(old) and j < len(new):
        mass = min(left, right)
        gap = new[j][0] - old[i][0] - 1
        assert gap >= 0
        increments[gap] += mass
        left -= mass
        right -= mass
        if left == 0:
            i += 1
            if i < len(old):
                left = old[i][1]
        if right == 0:
            j += 1
            if j < len(new):
                right = new[j][1]
    assert i == len(old) and j == len(new) and sum(increments.values()) == sum(source)
    return increments


def entropy_above(changes, anchor):
    integral = iv.mpf(0)
    left = density = F(0)
    for right, change in sorted(changes.items()):
        assert density >= 0
        if right > max(left, anchor) and density:
            value = base.interval(density)
            integral += base.interval(right-max(left, anchor)) * (iv.ln(1+value)+value*iv.ln(1+1/value))
        left, density = right, density + change
    assert density == 0
    return integral


def certify(vertices, height, anchor, width, count, units, beta, columns, baseline=None):
    rho, changes = base.spectrum(vertices, height)
    source, source_moment, additions = histogram(changes, anchor, width, count, units)
    target = suggest(source, anchor, width, units, beta)
    increments = guaranteed_shifts(source, target)
    target_moment = anchor * F(sum(target), units) + width * F(sum((2*j + 1)*mass for j, mass in enumerate(target)), 2*units)
    donor_cost = target_moment - source_moment
    assert donor_cost >= 0

    if columns:
        capacity = sum(mass for level, mass in increments.items() if level)
        previous = 0
        for level in sorted(level for level, mass in increments.items() if level and mass):
            upper = F(capacity, units)
            lower = upper * F(columns - 1, columns)
            density = width * (level - previous) / (upper - lower)
            additions[lower] += density
            additions[upper] -= density
            capacity -= increments[level]
            previous = level
        assert capacity == 0

    for j, amount in enumerate(target):
        if amount:
            density = F(amount, units) / width
            additions[anchor+j*width] += density
            additions[anchor+(j+1)*width] -= density

    if baseline is None:
        integral = entropy_above(additions, 0)
    else:
        # All omitted normals have raw rank no larger than 1/(height+1).
        # Below the anchor we can retain the independently certified baseline.
        assert anchor >= F(1, height + 1)
        original_high = entropy_above(dict(changes), anchor)
        integral = iv.mpf(baseline)*iv.sqrt(base.interval(rho)) - original_high + entropy_above(additions, anchor)
    return integral / iv.sqrt(base.interval(rho+donor_cost)), rho, donor_cost


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shape", choices=[*base.SHAPES, *base.ASYMMETRIC_SHAPES], default="stretched")
    parser.add_argument("--aspect", type=F, default=F("1.795"))
    parser.add_argument("--height", type=int, default=135)
    parser.add_argument("--anchor", type=F, default=F(".18"))
    parser.add_argument("--width", type=F, default=F(".00025"))
    parser.add_argument("--count", type=int, default=11000)
    parser.add_argument("--units", type=int, default=10**10)
    parser.add_argument("--beta", type=float, default=9.7)
    parser.add_argument("--columns", type=int, default=0)
    parser.add_argument("--baseline", help="independently certified lower bound for the complete baseline")
    parser.add_argument("--target", default="6.909")
    args = parser.parse_args()
    result, rho, cost = certify(
        base.shape_vertices(args.shape, args.aspect), args.height, args.anchor, args.width,
        args.count, args.units, args.beta, args.columns, args.baseline,
    )
    print("normalized extension cost", float(cost/rho), "certified lower bound", result.a)
    assert result.a > iv.mpf(args.target)
    print("PASS")
