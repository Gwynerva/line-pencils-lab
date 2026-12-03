"""Explore one-coordinate polygon masks for the rational lattice catalogue."""

from __future__ import annotations

from functools import lru_cache
from math import comb, factorial, gcd, sqrt

import numpy as np
from scipy.special import zeta


def triangles(vertices):
    result = []
    for (x, y), (u, v) in zip(vertices, vertices[1:]):
        if y:
            result.append((((x, 0), (u, 0), (x, y)), (u - x) * y / 2))
        if v:
            result.append((((x, y), (u, 0), (u, v)), (u - x) * v / 2))
    return result


def projection(pieces, a, b):
    """Return (width, endpoint density, endpoint density) for every affine piece."""
    tents = []
    breaks = set()
    for corners, mass in pieces:
        low, middle, high = sorted(b * x + a * y for x, y in corners)
        assert low < high
        height = 2 * mass / (high - low)
        breaks.update((low, middle, high))
        if low < middle:
            tents.append((low, middle, 0, height))
        if middle < high:
            tents.append((middle, high, height, 0))
    breaks = sorted(breaks)
    result = []
    for lo, hi in zip(breaks, breaks[1:]):
        if hi == lo or isinstance(hi, (float, np.floating)) and hi - lo < 1e-14:
            continue
        left = right = 0
        midpoint = (lo + hi) / 2
        for start, end, first, last in tents:
            if start < midpoint < end:
                slope = (last - first) / (end - start)
                left += first + slope * (lo - start)
                right += first + slope * (hi - start)
        result.append((hi - lo, max(0, left), max(0, right)))
    return result


def add_density(out, ranks, segments, weights, scale, mass):
    for width, start, end in segments:
        low, high = sorted((start, end))
        if high <= 0:
            continue
        last = np.searchsorted(ranks, high * scale)
        if not last:
            continue
        x = ranks[:last] / scale
        if abs(low - high) < 1e-13:
            logarithm = np.log(high / x)
            for j, weight in enumerate(weights[1:], 1):
                if weight:
                    out[:last] += mass * width * weight / (high * scale) * logarithm ** (j - 1) / factorial(j - 1)
        else:
            factor = mass * width / ((high - low) * scale)
            if weights[0]:
                first = np.searchsorted(ranks, low * scale, side="right")
                out[first:last] += factor * weights[0]
            if any(weights[1:]):
                log_high = np.log(high / x)
                log_low = np.maximum(0, np.log(low / x)) if low else 0
                for j, weight in enumerate(weights[1:], 1):
                    if weight:
                        out[:last] += factor * weight * (log_high**j - log_low**j) / factorial(j)


def second_moment(segments):
    return sum(width * (start * start + start * end + end * end) / 3 for width, start, end in segments)


@lru_cache(maxsize=None)
def gamma(b, d):
    value = 1.0
    divisor = 2
    while divisor <= b:
        if b % divisor == 0:
            value *= 1 - divisor ** (-d)
            while b % divisor == 0:
                b //= divisor
        divisor += 1
    return value


def law(vertices, d=4, height_cutoff=6, grid_size=2048, ranks=None):
    pieces = triangles(vertices)
    rho = sum(area for _, area in pieces)
    Z = float(zeta(d, 1))
    if ranks is None:
        ranks = np.geomspace(1e-7, 1.00001 * sqrt(Z / rho), grid_size)
    density = np.zeros_like(ranks)
    base = projection(pieces, 0, 1)
    infinite = projection(pieces, 1, 0)
    add_density(density, ranks, base, [1], 1 / sqrt(rho * Z), sqrt(Z / rho))
    add_density(density, ranks, infinite, [1], sqrt(Z / rho), 1 / sqrt(rho * Z))
    energy = second_moment(base) + Z * second_moment(infinite)
    for abs_a in range(1, height_cutoff + 1):
        for b in range(1, height_cutoff + 1):
            if gcd(abs_a, b) > 1:
                continue
            high, low = max(abs_a, b), min(abs_a, b)
            factor = gamma(b, d)
            weights = [comb(d - 1, j) * (2 * low)**j * (high - low)**(d - 1 - j) for j in range(d)]
            for a in (-abs_a, abs_a):
                segments = projection(pieces, a, b)
                scale = 1 / (factor * sqrt(rho * Z) * high**(d - 1))
                add_density(density, ranks, segments, weights, scale, factor * sqrt(Z / rho))
                energy += second_moment(segments) * ((high - low / 3) / high**2)**(d - 1) / factor
    energy /= 2 * sqrt(Z) * rho**1.5
    return ranks, density, energy, rho


def entropy(ranks, density, thinning=1):
    volume = density / thinning
    integrand = np.zeros_like(volume)
    positive = volume > 0
    value = volume[positive]
    integrand[positive] = np.log1p(value) + value * np.log1p(1 / value)
    return sqrt(thinning) * np.trapezoid(integrand, ranks)


if __name__ == "__main__":
    for vertices in (
        [(0, 1), (1, 0)],
        [(0, 1), (.15, .55), (.55, .15), (1, 0)],
    ):
        x, f, energy, rho = law(vertices, height_cutoff=24, grid_size=8192)
        print(vertices, "mass", rho, "energy (truncated)", energy, "entropy (quadrature)", entropy(x, f))
