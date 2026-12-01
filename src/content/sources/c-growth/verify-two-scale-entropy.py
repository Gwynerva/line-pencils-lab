from decimal import Decimal as D, localcontext

with localcontext() as ctx:
    ctx.prec = 42
    v, c, d, e, k, tau = map(D, (".0823", ".2375", "1.73", ".485", ".666", ".0175"))

    def base(x):
        return v * (e**4 + 4 * e**3 * (x - e)) + c * max(0, x - k)

    def psi(weight):
        return -(1 - (-weight).exp()).ln()

    def bose(weight):
        return 1 / (weight.exp() - 1)

    def integral_U(a):
        lower = upper = D(0)
        step = D(".0005")
        for j in range(16000):
            y, z = j * step, (j + 1) * step
            lower += y / (a + y) * bose(base(a + z) + d*z*z/(a + z))
            upper += z / (a + z) * bose(base(a + y) + d*y*y/(a + y))
        return lower * step, upper * step + 2 * (-d * (8 - a)).exp() / d

    left, right, a0 = map(D, (".763", ".766", ".7648"))
    assert integral_U(left)[0] > D(".76490314")
    assert integral_U(right)[1] < D(".76438229")

    def old_weight(x):
        return base(x) + d * max(x - a0, 0)**2 / x

    head = e * (4 - v.ln() - 4 * e.ln()) + v * e**5 / 10
    segments = [
        (4850, 40000, D(".0001")),
        (4000, 10000, D(".001")),
        (1000, 3200, D(".01")),
    ]
    middle = sum(
        step * psi(old_weight(j * step))
        for low, high, step in segments for j in range(low, high)
    )
    r = (-old_weight(D(32))).exp()
    tail = r / ((1 - r) * (4*v*e**3 + c + d*(1 - (a0/32)**2)))
    low, high = integral_U(a0)
    old = (D("1.198631956299563") + d*(1 - a0*a0) + head + middle
           + tail + d*max(a0 - low, high - a0)**2)
    assert old + D("1e-27") < D("9.070473379295")

    step = D(".002")
    improvement = D(1)
    for i in range(705, 825):
        a, b = D(i) / 1000, D(i + 1) / 1000
        gain = D(0)
        for j in range(4000):
            y, z = j*step, (j + 1)*step
            g = min(a + y, 14*y)
            upper_weight = base(b + z) + d*z*z/(a + z)
            gain += psi(upper_weight) - psi(upper_weight + tau*g)
        drop = d * max(0, a - right, left - b)**2
        improvement = min(improvement, step*gain - 3*tau + drop)
    assert improvement - D("1e-27") > D(".005182491922")
    assert d * D(".058")**2 > D(".00518")
    assert old - D(".00518") + D("1e-27") < D("9.0653")
