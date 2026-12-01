"""Reproduce the 8000-direction-bound certificate from the preserved manuscript.

Requires NumPy. This enumerates 52,330,488 directions and may be expensive.
The driver and catalogue-bound adjustment follow lower-certificate.md.txt.
The publication audit did not rerun this full enumeration.
"""
import sys
from collections import defaultdict
from decimal import Decimal as D, localcontext

from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify_transport_lower as model
from verify_transport_lower import (
    BETA, MESH, RATE, START, TICKS, UNIT, catalog, entropy,
    intervals, source_bins, target_bins, verify,
)

factor = [[24, 0, 0, 0], [-10, 15, 0, 0],
          [15, 2, 26, 0], [-5, 12, -6, 22]]
directions, rates = catalog(8000, factor)
assert directions == 52_330_488
assert len(rates) == 20004
source = source_bins(intervals(rates, START))
target = target_bins(source, BETA)
prefix_gap = [0]
for from_mass, to_mass in zip(source, target):
    prefix_gap.append(prefix_gap[-1] + from_mass - to_mass)
for tick, expected in ((571250, 2139681525), (571500, 2577703703),
                       (727500, 9372679382), (727750, 9572687703)):
    assert prefix_gap[(tick - START) // TICKS] == expected

# Уточняем сетку после проверки разностей для прежнего смещённого слоя.
model.START = START = 275000
model.TICKS = TICKS = 25
BETA = 3.2718
source = source_bins(intervals(rates, START))
target = target_bins(source, BETA)

hist = defaultdict(int)
i = j = 0
left, right = source[i], target[j]
while i < len(source) and j < len(target):
    mass = min(left, right)
    hist[max(0, j - i - 1)] += mass
    left -= mass
    right -= mass
    if not left:
        i += 1
        if i < len(source):
            left = source[i]
    if not right:
        j += 1
        if j < len(target):
            right = target[j]
assert sum(hist.values()) == sum(source) == sum(target)

with localcontext() as ctx:
    ctx.prec = 55
    k = 512
    cap = sum(mass for level, mass in hist.items() if level)
    aux = defaultdict(D)
    start = 1
    for level in sorted(level for level, mass in hist.items() if level and mass):
        rate = D(k * (level - start + 1) * TICKS * RATE) / cap
        aux[(k - 1) * cap] += rate
        aux[k * cap] -= rate
        cap -= hist[level]
        start = level + 1
    assert cap == 0

    base = defaultdict(D)
    for lo, hi, mass in intervals(rates, 0):
        if lo < START:
            base[k * lo * RATE] += D(mass) / RATE
            base[k * min(hi, START) * RATE] -= D(mass) / RATE
    for j, mass in enumerate(target):
        if mass:
            rate = D(mass) / (RATE * TICKS)
            base[k * (START + j * TICKS) * RATE] += rate
            base[k * (START + (j + 1) * TICKS) * RATE] -= rate

    old = extra = gain = peak = D(0)
    last = 0
    for x in sorted(set(base) | set(aux)):
        width = D(x - last) / (k * UNIT)
        if extra > D('1e-30'):
            gain += width * (entropy(max(0, old + extra)) - entropy(max(0, old)))
        old += base[x]
        extra += aux[x]
        peak = max(peak, abs(old), abs(extra))
        last = x
    numerator, cost, _ = verify(rates, BETA)
    assert len(base) + len(aux) < 2 * 10**6 and peak < D(10)**16
    assert D(last) / (k * UNIT) < D('10000')
    assert gain - D('1e-25') > D('.00010498')
    assert (numerator + gain - D('1e-25')) ** 2 > D('6.6275305') ** 2 * cost
    print(gain, (numerator + gain) / cost.sqrt())
