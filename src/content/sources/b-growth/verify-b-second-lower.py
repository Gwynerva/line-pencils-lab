from fractions import Fraction as F
from decimal import Decimal, localcontext

def log_lower(x, terms=9):
    z=(x-1)/(x+1)
    s=2*sum((z**(2*r+1)/F(2*r+1) for r in range(terms)),F(0))
    if z<0:s-=2*abs(z)**(2*terms+1)/(F(2*terms+1)*(1-z*z))
    return s

def u(j):return F(9,8) if j==0 else F(3) if j==1 else F(4**j)
def w(j,l):
    v=(1146,1086,903,865) if j==0 else (1178,1100,889,833) if j<=2 else (1205,1110,876,809)
    return F(v[l],1000)

s=1+2*log_lower(F(2),40)
for j in range(27):
    for l in range(4):
        f=u(j)*w(j,l)
        if j>=1:f+=u(j-1)*w(j-1,int(l<2))
        if j>=2:f+=u(j-2)*w(j-2,2)
        f+=sum((u(i)*w(i,3) for i in range(j-2)),F(0))
        s+=F(1,2**(j+3))*log_lower(f/F(4**j))
assert s>F(25226720,10000000)
with localcontext() as c:
    c.prec=50
    print(Decimal(s.numerator)/Decimal(s.denominator))
