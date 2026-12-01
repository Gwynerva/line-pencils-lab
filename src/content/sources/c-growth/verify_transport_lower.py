"""Certify a lower bound using private rightward transport of rich lines.

The floating-point convex hull proposes a target profile only. Integer masses
and capacities recheck feasibility, and Decimal intervals bound the entropy
and resource consumption of the proposed profile independently of the hull.

In the quadratic-field ellipsoid, a primitive slope contributes density delta
on (0, sqrt(2/delta)). Rounding its density and endpoint down selects a
subprofile. The part below START/MESH is kept. Above that cutoff, cumulative
target mass never exceeds cumulative source mass, so the quantile coupling
moves every selected carrier to the right. Adding generic private points
realizes these moves. The point budget rises by the difference of first
moments. Dividing the resulting entropy by the square root of this budget
gives the lower bound at every sufficiently large size via the profile lemma.
"""

from collections import defaultdict
from decimal import Decimal, localcontext
from math import exp, isqrt, log

import numpy as np


MESH = 1_000_000
RATE = 10**6
UNIT = MESH * RATE
TICKS = 250
START = 300_000
STOP = 7_000_000
BETA = 3.25


def entropy(density):
    if not density:
        return Decimal(0)
    return (1 + density).ln() + density * (1 + 1 / density).ln()


def catalog(bound, cholesky=None):
    """Enumerate primitive slopes using roots of r^2+r-1 modulo their index."""
    assert 1 <= bound <= 8000  # Extended bound: companion lower-certificate.md.txt, lines 922-929.
    by_end = defaultdict(int)
    if cholesky is None:
        by_end[isqrt(2*MESH**2*27//16)] = RATE*16//27
    else:
        from itertools import combinations
        factor = np.asarray(cholesky, dtype=np.int64)
        assert factor.shape == (4, 4) and np.all(factor == np.tril(factor))
        assert np.all(factor.diagonal() > 0)
        determinant = int(factor.diagonal().prod())
        gram = factor @ factor.T
        pairs = list(combinations(range(4), 2))
        exterior = np.array([[gram[a,c]*gram[b,d] - gram[a,d]*gram[b,c]
                              for c,d in pairs] for a,b in pairs])
        # Four independent entries of the primitive bivector in Z^4.
        lift = np.array([[1,0,0,0], [0,0,1,0], [0,1,1,0],
                         [0,-1,0,0], [0,0,-1,0], [0,0,0,1]])
        metric = lift.T @ exterior @ lift
        cap = int(np.abs(metric).sum()) * bound**2
        assert cap < 2**62 and 2*MESH**2*determinant < 2**62
        max_chunk = min(60_000, (2**62)//(1+cap*RATE//determinant))
        num_inf = int(metric[3,3])
        by_end[isqrt(2*MESH**2*determinant//num_inf)] = RATE*num_inf//determinant
    directions = 1
    roots = {}
    for g in range(1, bound + 1):
        residues = np.arange(g, dtype=np.int64)
        roots[g] = residues[(residues*residues + residues - 1) % g == 0]

    # g=gcd(s,p^2+pq-q^2), lambda=s/g. The Gram bound implies lambda*s<=B
    # and lambda^2 * (p^2+(p+q)^2+2q^2)<=B^2. Primitivity implies q is a
    # unit modulo g, thus r=p/q mod g is one of the roots listed above.
    for lam in range(1, isqrt(bound) + 1):
        limit = bound // lam
        coords = np.arange(-limit, limit+1, dtype=np.int64)
        for g in range(1, bound//(lam*lam) + 1):
            if not len(roots[g]):
                continue
            s = lam*g
            qs = coords[np.gcd(coords, g) == 1]
            shifts = g*np.arange(-((limit+g-1)//g), limit//g+1, dtype=np.int64)
            rows = max(1, (60_000 if cholesky is None else max_chunk)//len(shifts))
            for root in roots[g]:
                for start in range(0, len(qs), rows):
                    q = qs[start:start+rows, None]
                    p = (root*q) % g + shifts
                    norm = p*p + p*q - q*q
                    tr = p*p + (p+q)**2 + 2*q*q
                    use = ((np.abs(p) <= limit) & (np.gcd(s, norm) == g)
                           & (np.gcd(s, np.gcd(p,q)) == 1)
                           & (s**4 + s*s*tr + norm*norm <= bound**2*g*g))
                    ii, jj = np.nonzero(use)
                    if not len(ii):
                        continue
                    i, j = p[ii,jj], q[ii,0]
                    if cholesky is not None:
                        coords4 = [s*s//g, s*i//g, s*j//g, norm[ii,jj]//g]
                        num = sum(metric[u,v]*coords4[u]*coords4[v]
                                  for u in range(4) for v in range(4))
                        assert np.all(num > 0)
                        quota = 2*MESH**2*determinant//num
                        ends = np.sqrt(quota).astype(np.int64)
                        assert np.all(ends*ends <= quota) and np.all((ends+1)**2 > quota)
                        whole, rem = np.divmod(num, determinant)
                        rates = whole*RATE + (rem*RATE)//determinant
                        # The one-row case can exceed max_chunk for very small g.
                        for k in range(0, len(ends), max_chunk):
                            e, r = ends[k:k+max_chunk], rates[k:k+max_chunk]
                            chunk = np.zeros(int(e.max())+1, dtype=np.int64)
                            np.add.at(chunk, e, r)
                            for end in np.flatnonzero(chunk):
                                by_end[int(end)] += int(chunk[end])
                        directions += len(ii)
                        continue
                    a = 9*s*s + 6*s*i + 4*(i*i+j*j)
                    b = 6*s*j + 8*i*j + 4*j*j
                    num = a*a + a*b - b*b
                    den = 27*g*g
                    whole, rem = np.divmod(num, den)
                    ends = np.sqrt((2.*MESH*MESH*den)/num).astype(np.int64)
                    # Compare k^2*num <= 2*MESH^2*den via quotient and
                    # remainder. Q >= (2/5)I implies num/den >= 16*s^2/75.
                    # Hence ends^2*rem <= 2*MESH^2*(75/16)*27 < 3e14.
                    def ceil_scaled_square(k):
                        sq = k*k
                        return sq*whole + (sq*rem + den-1)//den
                    assert np.all(ceil_scaled_square(ends) <= 2*MESH**2)
                    assert np.all(ceil_scaled_square(ends+1) > 2*MESH**2)
                    rates = whole*RATE + (rem*RATE)//den
                    # Q <= (7/4) I and V=3/4 give delta <= (49/12) B^2.
                    # Thus even a whole chunk sums to < 6.2e18 in int64.
                    chunk = np.zeros(int(ends.max())+1, dtype=np.int64)
                    np.add.at(chunk, ends, rates)
                    for end in np.flatnonzero(chunk):
                        by_end[int(end)] += int(chunk[end])
                    directions += len(ii)
    return directions, by_end


def intervals(by_end, start):
    rate = 0
    right = None
    pieces = []
    for end, increment in sorted(by_end.items(), reverse=True):
        if end <= start:
            break
        if right is not None:
            pieces.append((end, right, rate))
        right = end
        rate += increment
    pieces.append((start, right, rate))
    return list(reversed(pieces))


def source_bins(pieces):
    masses = [0] * ((STOP - START) // TICKS)
    for left, right, rate in pieces:
        while left < right:
            j = (left - START) // TICKS
            boundary = min(right, START + (j + 1) * TICKS)
            masses[j] += (boundary - left) * rate
            left = boundary
    return masses


def target_bins(source, beta):
    # Construct a trial profile by an exponential change of coordinates.
    # The subsequent mass check works for every trial, optimal or otherwise.
    total = sum(source)
    remaining = total
    nodes = []
    for j in range(len(source) + 1):
        x = (START + j * TICKS) / MESH
        nodes.append((exp(-beta * x), exp(-beta * remaining / UNIT)))
        if j < len(source):
            remaining -= source[j]
    hull = [(0., 1.)]
    for x, y in reversed(nodes):
        while len(hull) >= 2:
            x0, y0 = hull[-2]
            x1, y1 = hull[-1]
            if (y1-y0)*(x-x1) < (y-y1)*(x1-x0):
                break
            hull.pop()
        hull.append((x, y))

    allocated = available = 0
    segment = len(hull) - 2
    output = []
    for j, amount in enumerate(source):
        t = nodes[j+1][0]
        while segment and t < hull[segment][0]:
            segment -= 1
        x0, y0 = hull[segment]
        x1, y1 = hull[segment+1]
        value = ((x1-t)*y0 + (t-x0)*y1) / (x1-x0)
        desired = total + round(UNIT * log(value) / beta)
        if j == len(source)-1:
            desired = total
        available += amount
        cumulative = min(available, max(allocated, desired))
        output.append(cumulative - allocated)
        allocated = cumulative
    assert allocated == available == total
    return output


def verify(rates, beta=BETA):
    with localcontext() as ctx:
        ctx.prec = 55
        tiny = Decimal('1e-35')
        pieces = intervals(rates, START)
        source = source_bins(pieces)
        target = target_bins(source, beta)
        low = sum(Decimal(min(r,START)-l) / MESH * (entropy(Decimal(f)/RATE) - tiny)
                  for l, r, f in intervals(rates, 0) if l < START)
        gain = Decimal(0)
        available = used = 0
        moment = -sum((r*r-l*l)*rate for l, r, rate in pieces)
        for j, (given, taken) in enumerate(zip(source, target)):
            # The source distribution function is concave within each bin
            # because its density is decreasing. The target is linear, so
            # checking domination at both boundaries also checks the interior.
            available += given
            used += taken
            assert 0 <= taken and used <= available
            left = START + j*TICKS
            # Twice the exact moment in mass units times fine-mesh ticks.
            moment += (2*left + TICKS)*taken
            density = Decimal(taken) / (RATE * TICKS)
            gain += Decimal(TICKS) / MESH * (entropy(density) - tiny)
        assert used == available and moment >= 0
        # The displayed tiny margins dominate accumulated Decimal rounding:
        # all values involved are < 10^15 and there are < 3*10^4 additions.
        numerator = low + gain - Decimal('1e-28')
        cost = 1 + Decimal(moment) / (2 * UNIT * MESH) + Decimal('1e-28')
        return numerator, cost, numerator / cost.sqrt()


if __name__ == '__main__':
    factor = [[24, 0, 0, 0], [-10, 15, 0, 0],
              [15, 2, 25, 0], [-5, 12, -5, 22]]
    directions, rates = catalog(5000, factor)
    assert directions == 20_443_300
    numerator, cost, value = verify(rates)
    print('Distinct slopes:', directions)
    print('Certified entropy numerator:', numerator)
    print('Certified upper cost:', cost)
    print('Lower bound:', value)
    assert numerator**2 > Decimal('6.62666')**2 * cost
