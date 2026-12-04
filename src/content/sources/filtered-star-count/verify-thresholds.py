"""Verify the two uniform margins using only rational arithmetic."""
from fractions import Fraction as Q
from math import factorial


def exp_minus(x, degree):
    return sum((-x) ** i / factorial(i) for i in range(degree + 1))


def main():
    x = [Q(v, 100) for v in [20, 30, 40, 50, 60, 70, 75, 80, 85, 90, 93]]
    mass = [Q(v, 10000) for v in [41, 56, 78, 117, 189, 347, 508, 807, 1460, 3345, 6904]]
    a_lo = 2 * sum(Q(1, (2*i+1) * 3**(2*i+1)) for i in range(20))
    a_hi = a_lo + Q(3, 41 * 3**41)
    gamma_lo, gamma_hi = a_lo + Q(95, 10**6), a_hi + Q(95, 10**6)
    slope_lo = (1-a_hi) / a_hi**2
    slope_hi = (1-a_lo) / a_lo**2
    for endpoint, weight in zip(x, mass):
        z_lo = exp_minus(gamma_hi * endpoint, 19)
        assert z_lo > Q(1, 2)
        f_hi = (1-z_lo) / (gamma_lo * endpoint)
        defect_lo = 1/(2*a_hi) + slope_lo*(z_lo-Q(1, 2)) - f_hi
        bound = gamma_hi * (1/(2*a_lo) + slope_hi/10**9 - weight*defect_lo)
        assert bound < Q(1, 2) - Q(29, 10**9)

    # H_2(p) <= p log_2(e/p), e < 2.72, 2.72/p < 665 < 2^(47/5).
    p = mass[0]
    assert Q(272, 100) / p < 665 and 665**5 < 2**47
    entropy_hi = p * Q(47, 5)
    rate_hi = 1/x[-1] - 1/(2*a_hi) + Q(1, 2) + Q(1, 2000)
    rate_hi += sum(mass[j]*(1/x[j-1]-1/x[j]) for j in range(1, len(x)))
    assert entropy_hi + rate_hi < Q(999, 1000)
    assert Q(1, 2) + entropy_hi + p < Q(55, 100)
    print("Verified 11 star margins and both complementary-mask bounds.")


if __name__ == "__main__":
    main()
