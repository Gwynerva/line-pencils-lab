"""Outward-rounded integral bounds for the typical Euler-slice threshold."""

from mpmath import iv


iv.dps = 35
DENOMINATOR = 1000
END = 8000
TAIL = iv.mpf("1e-10")
ONE = iv.mpf(1)


def f(x):
    return ONE / (iv.exp(x * x / 2) - ONE)


def squared_intensity(x):
    if x == 0:
        return iv.mpf(2)
    return x * x * f(x)


def decreasing_integral(function, begin, end, tail=0):
    values = [function(iv.mpf(i) / DENOMINATOR) for i in range(begin, end + 1)]
    inner = sum(values[1:-1], iv.mpf(0))
    lower = (inner + values[-1]) / DENOMINATOR
    upper = (inner + values[0]) / DENOMINATOR + tail
    return iv.mpf([lower.a, upper.b])


def energy_integral():
    midpoint = sum((squared_intensity(iv.mpf(2*i+1)/(2*DENOMINATOR))
                    for i in range(END)), iv.mpf(0))/DENOMINATOR
    # g(x)=2 psi(x^2/2), psi(t)=1 / integral_0^1 exp(st) ds.
    # |psi'| <= 1, |psi''| <= 2, hence |g''| <= 258 on [0,8].
    error = iv.mpf(8*258)/(24*DENOMINATOR**2)
    return iv.mpf([(midpoint-error).a,(midpoint+error+TAIL).b])/2


def convex_integral_upper(function, a, b, steps):
    step = (b-a)/steps
    inside = sum((function(a+i*step) for i in range(1,steps)), iv.mpf(0))
    return step*(inside+(function(a)+function(b))/2)


def main():
    # f and x*f decrease for x>0.  The derivative of x*x*f has
    # the sign of 1-x*x/(2*(1-exp(-x*x/2))) and is negative.
    energy = energy_integral()
    multiplier = iv.mpf(92) / 100
    pivot = 1840
    near = decreasing_integral(squared_intensity, 0, pivot)
    # (x-A)*f decreases for x>=2*A whenever 2*A*A>1;
    # its logarithmic derivative is 1/(x-A)-x/(1-exp(-x*x/2)).
    far = decreasing_integral(lambda x: (x - multiplier) * f(x), pivot, END, TAIL)
    dual_upper = near / (4 * multiplier) + far + multiplier**2 / 2
    cutoff = iv.mpf(87775)/100000
    # x^2(1+2f(x)) = 4 t coth(t) >= 4 for t=x^2/4, so f is convex.
    mass_upper = convex_integral_upper(f,cutoff,iv.mpf(8),7200)+TAIL
    incidence = -iv.ln(1-iv.exp(-cutoff**2/2))
    union_lower = incidence - mass_upper.b**2 / 2
    threshold_lower = energy / (dual_upper * iv.sqrt(dual_upper))
    threshold_upper = energy / (union_lower * iv.sqrt(union_lower))
    # For x>=8, f(x)<=2*exp(-x*x/2); all relevant tails are
    # bounded by integral of 2*x*x*exp(-x*x/2), less than TAIL.
    assert threshold_lower.a > iv.mpf("1.0956")
    assert threshold_upper.b < iv.mpf("2.495")
    print("I(1):", energy)
    print("g(1) bounded below by:", union_lower)
    print("g(1) bounded above by:", dual_upper)
    print("threshold lower bound:", threshold_lower)
    print("threshold upper bound:", threshold_upper)


if __name__ == "__main__":
    main()
