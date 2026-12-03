"""Directed interval lower bounds for masked-lattice entropy (d=4)."""

import argparse
from bisect import bisect_right
from fractions import Fraction
from functools import lru_cache
from importlib.machinery import SourceFileLoader
from math import comb, factorial, gcd
from pathlib import Path

import numpy as np
from mpmath import iv


iv.dps = 35
geometry = SourceFileLoader(
    "lattice_mask_geometry", str(Path(__file__).with_name("masked-lattice-entropy.py"))
).load_module()

ZETA = iv.pi**4 / 90
SHAPES = {
    "initial": ((".12", ".75", ".36"), ".945", "1.52", "4.46"),
    "refined": ((".033", ".615", ".268"), ".988", "2.0725", "3.38"),
    "shared-parameter": ((".033", ".615", ".268"), ".9995", "2.0725", "1"),
}


def interval(number):
    return iv.mpf(number.numerator) / number.denominator


@lru_cache(maxsize=None)
def gamma(b):
    divisor = 2
    result = Fraction(1)
    while divisor <= b:
        if b % divisor == 0:
            result *= 1 - Fraction(1, divisor**4)
            while b % divisor == 0:
                b //= divisor
        divisor += 1
    return result


def h(lower):
    if lower <= 0:
        return iv.mpf(0)
    return iv.ln(1 + lower) + lower * iv.ln(1 + 1 / lower)


def roles(height):
    for magnitude in range(1, height + 1):
        for b in range(1, height + 1):
            if gcd(magnitude, b) == 1:
                H, l = max(magnitude, b), min(magnitude, b)
                yield magnitude, b, H, l
                yield -magnitude, b, H, l


def meshes(anchor, frequency):
    unit = 10**12
    ticks = [10**6]
    while ticks[-1] < unit * 3:
        tick = ticks[-1]
        ticks.append(tick + (tick + frequency - 1) // frequency)
    ticks.append(int(anchor * unit))
    return unit, sorted(set(ticks))


def scalar_add_density(values, ticks, unit, cells, sections, weights, scale, mass):
    for width, start, end in sections:
        lo, hi = sorted((start, end))
        if hi == 0:
            continue
        unscaled_low, unscaled_high = interval(lo), interval(hi)
        low, high = unscaled_low * scale, unscaled_high * scale
        last = bisect_right(ticks, float(high.b) * unit + 2)
        c = interval(width) * mass / scale
        if lo != hi:
            c /= unscaled_high - unscaled_low
        else:
            c /= unscaled_high
        for i in range(1, last):
            left, right = cells[i - 1], cells[i]
            if high.a < right.b:
                continue
            y = iv.ln(high / right)
            if lo != hi:
                z = iv.mpf(0)
                if lo:
                    log_low = iv.ln(low / right)
                    z = iv.mpf((max(iv.mpf(0), log_low.a), max(iv.mpf(0), log_low.b)))
                result = iv.mpf(weights[0] if low.b <= left.a else 0)
                for j, weight in enumerate(weights[1:], 1):
                    if weight:
                        result += (y**j - z**j) * weight / factorial(j)
            else:
                result = iv.mpf(0)
                for j, weight in enumerate(weights[1:], 1):
                    if weight:
                        result += y ** (j - 1) * weight / factorial(j - 1)
            values[i] = (values[i] + max(iv.mpf(0), (c * result).a)).a


def down(value):
    return np.nextafter(value, -np.inf)


def up(value):
    return np.nextafter(value, np.inf)


def add_density(values, mesh, sections, weights, scale, mass):
    """Use interval logarithms and outward-rounded binary64 basic operations."""
    lower, upper, log_lower, log_upper = mesh
    for width, start, end in sections:
        lo, hi = sorted((start, end))
        if hi == 0:
            continue
        unscaled_low, unscaled_high = interval(lo), interval(hi)
        low, high = unscaled_low * scale, unscaled_high * scale
        last = np.searchsorted(upper, down(float(high.a)), side="right")
        if last <= 1:
            continue
        c = interval(width) * mass / scale
        if lo != hi:
            c /= unscaled_high - unscaled_low
        else:
            c /= unscaled_high
        y = np.maximum(0, down(down(float(iv.ln(high).a)) - log_upper[1:last]))
        z = np.zeros_like(y)
        if lo:
            z = np.maximum(0, up(up(float(iv.ln(low).b)) - log_lower[1:last]))
        Y = np.ones_like(y)
        W = np.ones_like(z)
        out = values[1:last]
        if lo != hi and weights[0]:
            covered = lower[:last - 1] >= up(float(low.b))
            out[:] = np.maximum(0, down(out + covered * down(float((c * weights[0]).a))))
        for j, weight in enumerate(weights[1:], 1):
            if lo != hi:
                Y = np.maximum(0, down(Y * y))
                W = up(W * z)
                quantity = np.maximum(0, down(Y - W))
                factor = down(float((c * weight / factorial(j)).a))
            else:
                quantity = Y
                Y = np.maximum(0, down(Y * y))
                factor = down(float((c * weight / factorial(j - 1)).a))
            if weight:
                term = np.maximum(0, down(quantity * factor))
                out[:] = np.maximum(0, down(out + term))


def verify(shape, height, energy_height, frequency, scalar=False, target="4.2969"):
    (u, v, t), alpha, anchor, stretch = SHAPES[shape]
    u, v, t, alpha, anchor, stretch = map(Fraction, (u, v, t, alpha, anchor, stretch))
    vertices = [(0, 1), (u, v), (t, t), (v, u), (1, 0)]
    # Fraction inputs, including the corners, make every projection exact.
    vertices = [(Fraction(x), Fraction(y)) for x, y in vertices]
    pieces = geometry.triangles(vertices)
    rho = interval(sum(area for _, area in pieces))
    al, a0, C = interval(alpha), interval(anchor), interval(stretch)
    synchronized = shape == "shared-parameter"
    dimension = 3 if synchronized else 4
    zeta_value = iv.mpf(1) if synchronized else ZETA
    base = geometry.projection(pieces, 0, 1)
    infinity = geometry.projection(pieces, 1, 0)
    base_scale, infinity_scale = 1 / iv.sqrt(rho * zeta_value), iv.sqrt(zeta_value / rho)
    base_mass, infinity_mass = iv.sqrt(zeta_value / rho), 1 / iv.sqrt(rho * zeta_value)
    high_parts = []
    if stretch > 1:
        assert (base_scale * zeta_value / 2**dimension).b < a0.a
        for kind in (-1, 1):
            high = max(max(lo, hi) for _, lo, hi in geometry.projection(pieces, kind, 1))
            assert (base_scale * interval(high)).b < a0.a
        for scale, mass in ((base_scale, base_mass), (infinity_scale, infinity_mass)):
            assert (scale * interval(v)).b < a0.a < scale.a
            density = interval(u / (1 - v)) * mass / scale
            high_parts.append((scale - a0, density))
    moments = [sum(density * width**2 / 2 for width, density in high_parts)]
    moments.append(sum(density * (a0 * width**2 / 2 + width**3 / 3) for width, density in high_parts))
    moments.append(sum(density * width**3 / 6 for width, density in high_parts))
    point_cost = al * (1 + (C - 1) * moments[0])
    assert point_cost.b < 1

    energy = interval(geometry.second_moment(base)) + zeta_value * interval(geometry.second_moment(infinity))
    for a, b, H, l in roles(energy_height):
        sections = geometry.projection(pieces, a, b)
        coefficient = (Fraction(H - Fraction(l, 3), H**2))**(dimension - 1)
        if not synchronized:
            coefficient /= gamma(b)
        energy += interval(geometry.second_moment(sections) * coefficient)
    tail = 4 * (rho if synchronized else zeta_value) / ((dimension - 2) * energy_height**(dimension - 2))
    energy = (energy + tail) / (2 * iv.sqrt(zeta_value) * rho * iv.sqrt(rho))
    energy = al * iv.sqrt(al) * (energy + (C - 1) * moments[1] + (C - 1)**2 * moments[2])
    print(shape, "upper point cost", point_cost.b, "upper energy", energy.b, flush=True)
    assert energy.b < iv.mpf("1.70" if synchronized else "1.25")

    unit, ticks = meshes(anchor, frequency)
    cells = [iv.mpf(x) / unit for x in ticks]
    if scalar:
        values = [iv.mpf(0) for _ in cells]

        def contribute(sections, weights, scale, mass):
            scalar_add_density(values, ticks, unit, cells, sections, weights, scale, mass)
    else:
        values = np.zeros(len(cells), dtype=np.float64)
        cell_logs = [iv.ln(x) for x in cells]
        mesh = (
            down(np.array([float(x.a) for x in cells])), up(np.array([float(x.b) for x in cells])),
            down(np.array([float(x.a) for x in cell_logs])), up(np.array([float(x.b) for x in cell_logs])),
        )

        def contribute(sections, weights, scale, mass):
            add_density(values, mesh, sections, weights, scale, mass)

    contribute(base, [1], base_scale, base_mass)
    contribute(infinity, [1], infinity_scale, infinity_mass)
    for a, b, H, l in roles(height):
        sections = geometry.projection(pieces, a, b)
        weights = [comb(dimension - 1, j) * (2 * l)**j * (H-l)**(dimension - 1 - j) for j in range(dimension)]
        factor = iv.mpf(1) if synchronized else interval(gamma(b))
        contribute(sections, weights, base_scale / (H**(dimension - 1) * factor), base_mass * factor)

    result = iv.mpf(0)
    cut = int(anchor * unit)
    for i in range(1, len(cells)):
        f = iv.mpf(values[i] if scalar else float(values[i]))
        if ticks[i - 1] >= cut:
            contribution = C * h((f / C).a)
        else:
            contribution = h(f)
        result += contribution * (iv.mpf(ticks[i] - ticks[i - 1]) / unit)
    result *= iv.sqrt(al)
    print(shape, "certified entropy lower bound", result.a, "mesh cells", len(cells)-1, flush=True)
    assert result.a > iv.mpf(target) >= iv.mpf("4.287858")
    print("PASS", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--shape", choices=SHAPES, default="refined")
    parser.add_argument("--height", type=int, default=8)
    parser.add_argument("--energy-height", type=int, default=32)
    parser.add_argument("--frequency", type=int, default=1000)
    parser.add_argument("--scalar", action="store_true", help="use interval arithmetic for every operation")
    parser.add_argument("--target", default=None, help="entropy threshold to certify")
    options = parser.parse_args()
    target = options.target or {"initial": "4.287858", "refined": "4.2969", "shared-parameter": "4.560"}[options.shape]
    verify(options.shape, options.height, options.energy_height, options.frequency, options.scalar, target)
