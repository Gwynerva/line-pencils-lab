# Arithmetic routines preserved from certify_full_euler_refutation.py; licensing status unknown.
"""ALL-INTEGER certificate: full c(10000) upper bound vs finite positive-Euler completions.
No unknown c value is computed. All analysis bounds verified by integer comparisons.
Elementary crossing lemma + pair budget + finite Chernoff product only.
"""
from pathlib import Path
from fractions import Fraction
from math import isqrt,factorial
import json,time
N=10000;ROOTN=100;ESCALE=10;QROOT=10**6;SGRID=10000;BITS=128;SCALE=1<<BITS;WBITS=32;WD=1<<WBITS;DEG=32

def ceildiv(a,b):return -((-a)//b)
def mulup(a,b):return ceildiv(a*b,SCALE)
def muldn(a,b):return a*b//SCALE
assert 2*3**49*64*(1<<64)<=49*55*8**49

def logmant(z,up):
 # z in [0,1/3], rounded outward to fixed-point, use atanh series.
 Z=ceildiv(z.numerator*SCALE,z.denominator) if up else z.numerator*SCALE//z.denominator
 assert 0<=Z<=3*SCALE//8
 mul=mulup if up else muldn;zz=mul(Z,Z);p=Z;s=0
 for j in range(24):
  s+=ceildiv(p,2*j+1) if up else p//(2*j+1);p=mul(p,zz)
 return 2*s+((1<<(BITS-64)) if up else 0)
LN2UP=logmant(Fraction(1,3),True);LN2DN=logmant(Fraction(1,3),False)
def lnrat(num,den=1,up=True):
 assert num>=den>0
 e=max(0,num.bit_length()-den.bit_length())
 while num<(den<<e):e-=1
 while num>=(den<<(e+1)):e+=1
 dd=den<<e;z=Fraction(num-dd,num+dd)
 return e*(LN2UP if up else LN2DN)+logmant(z,up)

Q=WD**DEG*factorial(DEG);coeff=[WD**(DEG-j)*(factorial(DEG)//factorial(j)) for j in range(DEG+1)]
def loggeom_upper(wfloor):
 assert wfloor>0
 P=coeff[-1]
 for c in reversed(coeff[:-1]):P=P*wfloor+c
 assert P>Q
 if P>=17*Q:return ceildiv(Q*SCALE,P-Q) # log(1+u)<=u, u<=1/16.
 return lnrat(P,P-Q,True)

