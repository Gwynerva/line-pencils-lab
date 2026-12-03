
"""Directed entropy gain from an incidence-preserving downward transport."""

from argparse import ArgumentParser

from mpmath import iv


iv.dps = 50
real = iv.mpf


def entropy(value):
    return (1 + value) * iv.ln(1 + value) - value * iv.ln(value)


def entropy_primitive(value):
    return ((1 + value) ** 2 * iv.ln(1 + value) - value ** 2 * iv.ln(value)) / 2 - (2 * value + 1) / 4


def improvement(left, right, incidence, tilt):
    width = right - left
    moment = (right**2 - left**2) / 2
    constant = incidence / moment
    barycenter = (right**3 - left**3) / (3 * moment)
    at_left = constant * (1 + tilt * (barycenter - left))
    at_right = constant * (1 + tilt * (barycenter - right))
    assert 0 < at_right.a < constant.a < at_left.a
    integral = (entropy_primitive(at_left) - entropy_primitive(at_right)) / (constant * tilt)
    return integral - width * entropy(constant)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--left", default=".9915")
    parser.add_argument("--right", default="1.524")
    parser.add_argument("--incidence", default=".577")
    parser.add_argument("--tilt", default="1.1")
    parser.add_argument("--known-lower", default="8.0955881918986428390965")
    parser.add_argument("--target", default="8.09937265")
    args = parser.parse_args()
    gain = improvement(real(args.left), real(args.right), real(args.incidence), real(args.tilt))
    lower = real(args.known_lower) + gain
    assert gain.a > 0
    assert lower.a > real(args.target).b
    print("entropy improvement >", gain.a)
    print("relaxation entropy lower >", lower.a)
    # Right rectangles bound the decreasing integrand in the small-rank test.
    cells = 512
    k = real(1) / 3
    coefficient = real(".087")
    witness = real("12.05")
    integral = sum(
        iv.ln(1 + witness * k**2 / (coefficient * (1 + real(j) / cells) ** 4))
        for j in range(1, cells + 1)
    ) / cells
    assert integral.a > (real("9.020686212996") * k / 2).b
    print("small-rank coefficient at least", coefficient.a)
    print("PASS")


if __name__ == "__main__":
    main()
