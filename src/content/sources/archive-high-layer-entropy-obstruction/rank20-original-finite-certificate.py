from fractions import Fraction as Q

s, bound = Q('.666'), Q('1.54425')
A1, A2 = Q(3000, 41209), Q(1296, 17689)
T1, T2 = Q(203, 30), Q(133, 18)
assert s*s*A2*32 > 1
for j in range(40000, 320000):
    I = Q(j, 10000)
    phi = max(Q(0), I-3, (7*I-25)/3, (37*I-155)/9,
              5*I-Q(203, 9), 6*I-Q(266, 9))
    if I >= T1:
        phi = max(phi, A1*I**3/2)
    if I >= T2:
        phi = max(phi, A2*I**3/2)
    deficit = 2*(I-1)-(I-Q('1.54'))/s
    assert deficit > 0
    G = I*I-I + 2*phi + Q(3, 91)*deficit**2
    assert s*s*G > (I+Q(1, 10000)-bound)**2
print('PASS 280000 exact Fraction cells for rank20 hinge tightening')
