"""Certify strict full/cubic separation on an interval of energies."""

from decimal import Context, Decimal, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction
from importlib.machinery import SourceFileLoader
from math import comb, isqrt
from pathlib import Path

import numpy as np
from mpmath import iv


ROOT = Path(__file__).parent
mask = SourceFileLoader("interval_mask_spectrum", str(ROOT / "check_masked_lattice_entropy.py")).load_module()
planar = SourceFileLoader("planar_mask_geometry", str(ROOT / "check_planar_lattice_entropy.py")).load_module()
iv.dps = 35
D = Decimal
F = Fraction
FLOOR = Context(prec=38, rounding=ROUND_FLOOR)
CEIL = Context(prec=38, rounding=ROUND_CEILING)
ZETA = iv.pi**4 / 90
UNIT = 10**12


def data(height=8, energy_height=38, frequency=1150):
    vertices = planar.shape_vertices("many-corners", F("2.1"))
    pieces = mask.geometry.triangles(vertices)
    rho = mask.interval(sum(area for _, area in pieces))
    horizontal = mask.geometry.projection(pieces, 0, 1)
    vertical = mask.geometry.projection(pieces, 1, 0)
    energy = mask.interval(mask.geometry.second_moment(horizontal)) + ZETA*mask.interval(mask.geometry.second_moment(vertical))
    for a, b, H, l in mask.roles(energy_height):
        sections = mask.geometry.projection(pieces, a, b)
        energy += mask.interval(mask.geometry.second_moment(sections) * (F(H-F(l, 3), H**2))**3 / mask.gamma(b))
    tail = 2*ZETA*rho/energy_height**2
    energy = (energy + tail)/(2*iv.sqrt(ZETA)*rho*iv.sqrt(rho))
    print("full host energy upper", energy.b, flush=True)

    base_scale, second_scale = 1/iv.sqrt(rho*ZETA), iv.sqrt(ZETA/rho)
    ticks = [10**6]
    while ticks[-1] < 4*UNIT:
        x = ticks[-1]
        ticks.append(x + (x+frequency-1)//frequency)
    cells = [iv.mpf(x)/UNIT for x in ticks]
    cell_logs = [iv.ln(x) for x in cells]
    mesh = (
        mask.down(np.array([float(x.a) for x in cells])), mask.up(np.array([float(x.b) for x in cells])),
        mask.down(np.array([float(x.a) for x in cell_logs])), mask.up(np.array([float(x.b) for x in cell_logs])),
    )
    values = np.zeros(len(cells), dtype=np.float64)
    mask.add_density(values, mesh, horizontal, [1], base_scale, second_scale)
    mask.add_density(values, mesh, vertical, [1], second_scale, base_scale)
    for a, b, H, l in mask.roles(height):
        sections = mask.geometry.projection(pieces, a, b)
        weights = [comb(3,j)*(2*l)**j*(H-l)**(3-j) for j in range(4)]
        gamma = mask.interval(mask.gamma(b))
        mask.add_density(values, mesh, sections, weights, base_scale/(H**3*gamma), second_scale*gamma)
    return energy, ticks, values


def lower_entropy(ticks, values, probability):
    scale = 10**35
    root = isqrt(probability.numerator*scale**2//probability.denominator)
    root_lower = FLOOR.divide(D(root), D(scale))
    total = D(0)
    for lo, hi, value in zip(ticks, ticks[1:], values[1:]):
        if value <= 0:
            continue
        f = FLOOR.divide(FLOOR.multiply(D(float(value)), D(probability.denominator)), D(probability.numerator))
        first = FLOOR.next_minus(FLOOR.ln(FLOOR.add(D(1), f)))
        second = FLOOR.next_minus(FLOOR.ln(FLOOR.add(D(1), FLOOR.divide(D(1), f))))
        integrand = FLOOR.add(first, FLOOR.multiply(f, second))
        total = FLOOR.add(total, FLOOR.multiply(FLOOR.divide(D(hi-lo), D(UNIT)), integrand))
    return FLOOR.multiply(root_lower, total)


def upper_entropy(theta, alpha, beta, frequency=1400):
    theta, alpha, beta = D(theta), D(alpha), D(beta)
    start, stop = 10**8, 11*UNIT
    delta, right = D(start)/D(UNIT), D(stop)/D(UNIT)
    left_price = FLOOR.multiply(alpha, delta)
    origin = CEIL.multiply(delta, CEIL.subtract(D(1), FLOOR.next_minus(FLOOR.ln(left_price))))
    origin = CEIL.add(origin, CEIL.divide(CEIL.multiply(alpha, CEIL.multiply(delta, delta)), D(2)))
    tail_slope = FLOOR.add(alpha, FLOOR.divide(FLOOR.multiply(beta, right), D(2)))
    tail_exponential = CEIL.next_plus(CEIL.exp(FLOOR.multiply(tail_slope, right).copy_negate()))
    tail = CEIL.divide(tail_exponential, FLOOR.multiply(tail_slope, FLOOR.subtract(D(1), tail_exponential)))
    integral = CEIL.add(origin, tail)
    x = start
    while x < stop:
        y = min(stop, x + (x+frequency-1)//frequency)
        x0 = FLOOR.divide(D(x),D(UNIT))
        weight = FLOOR.add(FLOOR.multiply(alpha,x0), FLOOR.divide(FLOOR.multiply(beta,FLOOR.multiply(x0,x0)),D(2)))
        exp_upper = CEIL.next_plus(CEIL.exp(weight.copy_negate()))
        value = FLOOR.next_minus(FLOOR.ln(FLOOR.subtract(D(1),exp_upper))).copy_negate()
        integral = CEIL.add(integral, CEIL.multiply(CEIL.divide(D(y-x),D(UNIT)),value))
        x = y
    return CEIL.add(integral, CEIL.add(CEIL.multiply(D(3),alpha),CEIL.multiply(theta,beta)))


def main():
    energy, ticks, density = data()
    intervals = [
        (".78", ".79", ".14317", "1.2036"),
        (".79", ".80", ".146614", "1.184668"),
        (".80", ".82", ".153546", "1.148348"),
        (".82", ".85", ".16406", "1.0963"),
        (".85", ".89", ".17825", "1.0310"),
        (".89", ".95", ".19983", ".94118"),
        (".95", "1.02", ".225319", ".847107"),
        ("1.02", "1.12", ".261966", ".729447"),
        ("1.12", "1.25", ".309382", ".600703"),
    ]
    for lo, hi, alpha, beta in intervals:
        cap = F(lo) - F(".00015")
        guess = min(100000, int(100000 * (float(cap)/float(energy.b))**2))
        p = F(guess, 100000)
        while (iv.sqrt(mask.interval(p))*energy).b >= mask.interval(cap).a:
            p -= F(1,100000)
        lower = lower_entropy(ticks,density,p)
        upper = upper_entropy(hi,alpha,beta)
        print(lo, hi, p, "lower", lower, "upper", upper, flush=True)
        assert lower > upper
    print("PASS", flush=True)


if __name__ == "__main__":
    main()
