"""Exact rational parameter brackets for the two-parallel-family entropy proof."""
from fractions import Fraction as Q

def log_bounds(x):
    powers=0
    while x<1:x*=2;powers-=1
    while x>=2:x/=2;powers+=1
    def at(y):
        z=(y-1)/(y+1)
        lower=2*sum(z**j/j for j in range(1,80,2))
        return lower,lower+2*z**81/(81*(1-z*z))
    lo,hi=at(x);l2,h2=at(Q(2))
    return (lo+powers*l2,hi+powers*h2)if powers>=0 else(lo+powers*h2,hi+powers*l2)

def atan_bounds(x):
    value=sum((-1)**j*x**(2*j+1)/(2*j+1)for j in range(100))
    return value,value+x**201/201

a,b=atan_bounds(Q(1,5));c,d=atan_bounds(Q(1,239))
pi=(16*a-4*d,16*b-4*c)
def dilog_bounds(z):
    lower=sum(z**j/j**2 for j in range(1,31))
    return lower,lower+z**31/(31**2*(1-z))

for z,sign in [(Q('0.692'),-1),(Q('0.697'),1)]:
    logz=log_bounds(z);log1=log_bounds(1-z)
    wl,wu=-logz[1],-logz[0];xl,xu=-log1[1],-log1[0]
    dl,du=dilog_bounds(z)
    ll,lu=pi[0]**2/6-du-wu*xu,pi[1]**2/6-dl-wl*xl
    fl,fu=ll/wu**2-4*du/xl**2,lu/wl**2-4*dl/xu**2
    assert fu<0 if sign<0 else fl>0
    assert Q('.36')<wl<wu<Q('.37')
    assert Q('1.59')<xl/(2*wu)<xu/(2*wl)<Q('1.66')
    print('z',float(z),'equation bracket',float(fl),float(fu))

def exp_upper(x):
    partial=sum(x**j/__import__('math').factorial(j)for j in range(31))
    term=x**31/__import__('math').factorial(31)
    return partial+term/(1-x/32)
assert exp_upper(Q('.185'))<Q('1.21')
assert exp_upper(Q('.37'))<Q('1.45')
assert Q('.37')/Q('.21')>1/Q('.5724')
assert Q('.37')/Q('.45')>1/(Q('.8586')+Q('.8586')**2/2)
print('PASS exact root brackets, gamma bounds and both Gale--Ryser concavity inequalities')

