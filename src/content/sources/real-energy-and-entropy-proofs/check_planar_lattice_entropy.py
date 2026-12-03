"""Exact rational step densities for planar polygonal lattice catalogues."""

import argparse
from collections import defaultdict
from fractions import Fraction
from importlib.machinery import SourceFileLoader
from math import gcd
from pathlib import Path

from mpmath import iv


iv.dps = 35
geometry = SourceFileLoader(
    "lattice_mask_geometry", str(Path(__file__).with_name("masked-lattice-entropy.py"))
).load_module()
SHAPES = {
    "triangle": ("0.5", "0.5", "0.5"),
    "initial": (".12", ".75", ".36"),
    "refined": (".033", ".615", ".268"),
    "two-corners": (".0164", ".7126", ".1049", ".4387", ".2718"),
    "stretched": (".0103", ".8389", ".0585", ".6451", ".29465"),
}
ASYMMETRIC_SHAPES = {
    "many-corners": (
        ("0", "1"), (".00455", ".79782"), (".01595", ".68804"), (".04173", ".59103"),
        (".09081", ".50324"), (".35330", ".22763"), (".69110", ".04667"),
        (".80065", ".03489"), (".87068", ".01389"), (".92619", ".00573"), ("1", "0"),
    ),
}


def interval(number):
    return iv.mpf(number.numerator) / number.denominator


def polygon(parameters, aspect=1):
    values = list(map(Fraction, parameters))
    assert len(values) % 2 == 1
    t = values[-1]
    corners = list(zip(values[:-1:2], values[1:-1:2]))
    points = [(0, 1), *corners, (t, t), *((y, x) for x, y in reversed(corners)), (1, 0)]
    assert all(x <= u and v <= y for (x, y), (u, v) in zip(points, points[1:]))
    return [(Fraction(x) / aspect, Fraction(y)) for x, y in points]


def shape_vertices(shape, aspect):
    if shape in ASYMMETRIC_SHAPES:
        return [(Fraction(x) / aspect, Fraction(y)) for x, y in ASYMMETRIC_SHAPES[shape]]
    return polygon(SHAPES[shape], aspect)


def spectrum(vertices, height, omit_parity=False):
    pieces = geometry.triangles(vertices)
    rho = sum(area for _, area in pieces)
    changes = defaultdict(Fraction)
    modulus, retained = (2, [(0, 0), (0, 1), (1, 0)]) if omit_parity else (1, [(0, 0)])
    rho *= Fraction(len(retained), modulus**2)

    def contribute(a, b):
        present = [0] * modulus
        for x, u in retained:
            present[(b*x+a*u) % modulus] += 1
        for width, start, end in geometry.projection(pieces, a, b):
            low, high = sorted((start, end))
            if low < high:
                density = width / (high - low)
                for count in present:
                    if count:
                        rate = Fraction(count, modulus)
                        changes[rate*low] += density / count
                        changes[rate*high] -= density / count

    contribute(0, 1)
    contribute(1, 0)
    for magnitude in range(1, height + 1):
        for b in range(1, height + 1):
            if gcd(magnitude, b) == 1:
                contribute(magnitude, b)
                contribute(-magnitude, b)
    return rho, sorted((point, change) for point, change in changes.items() if change)


def certify(vertices, height, omit_parity=False):
    rho, changes = spectrum(vertices, height, omit_parity)
    total = iv.mpf(0)
    left = density = Fraction(0)
    for right, change in changes:
        assert density >= 0
        if right > left and density:
            f = interval(density)
            total += interval(right - left) * (iv.ln(1 + f) + f * iv.ln(1 + 1 / f))
        left, density = right, density + change
    assert density == 0
    return total / iv.sqrt(interval(rho)), rho, len(changes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--height", type=int, default=32)
    parser.add_argument("--shape", choices=[*SHAPES, *ASYMMETRIC_SHAPES], default="initial")
    parser.add_argument("--parameters", nargs="+", help="corners U1 V1 ... and diagonal coordinate T")
    parser.add_argument("--aspect", default="1", help="divide horizontal coordinates by this rational number")
    parser.add_argument("--omit-parity", action="store_true", help="omit the point class (1,1) modulo 2")
    parser.add_argument("--target", default="6.62758413")
    settings = parser.parse_args()
    aspect = Fraction(settings.aspect)
    vertices = polygon(settings.parameters, aspect) if settings.parameters else shape_vertices(settings.shape, aspect)
    result, rho, intervals = certify(vertices, settings.height, settings.omit_parity)
    print("polygon", settings.shape, "aspect", settings.aspect, "area", rho, "role cutoff", settings.height, "breakpoints", intervals)
    print("certified entropy lower bound", result.a)
    assert result.a > iv.mpf(settings.target)
    print("PASS")
