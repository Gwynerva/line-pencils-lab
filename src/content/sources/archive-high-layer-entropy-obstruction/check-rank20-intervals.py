# SPDX-License-Identifier: MIT
"""Outward Decimal intervals for the remaining rank20 numerical margins."""
from decimal import Decimal as D, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as Q
import json

PREC=90
def rounded(fn,direction):
 with localcontext() as c:
  c.prec=PREC;c.rounding=direction
  return fn()
class I:
 def __init__(self,a,b=None):self.a=D(str(a));self.b=self.a if b is None else D(str(b));assert self.a<=self.b
 def __add__(x,y):
  y=as_i(y);return I(rounded(lambda:x.a+y.a,ROUND_FLOOR),rounded(lambda:x.b+y.b,ROUND_CEILING))
 __radd__=__add__
 def __neg__(x):return I(x.b.copy_negate(),x.a.copy_negate())
 def __sub__(x,y):return x+-as_i(y)
 def __rsub__(x,y):return as_i(y)+-x
 def __mul__(x,y):
  y=as_i(y);vals=[(a,b) for a in (x.a,x.b) for b in (y.a,y.b)]
  return I(min(rounded(lambda:a*b,ROUND_FLOOR) for a,b in vals),max(rounded(lambda:a*b,ROUND_CEILING) for a,b in vals))
 __rmul__=__mul__
 def __truediv__(x,y):
  y=as_i(y);assert not y.a<=0<=y.b
  return x*I(rounded(lambda:1/y.b,ROUND_FLOOR),rounded(lambda:1/y.a,ROUND_CEILING))
 def __rtruediv__(x,y):return as_i(y)/x
 def exp(x):
  with localcontext() as c:
   c.prec=PREC
   return I(x.a.exp().next_minus(),x.b.exp().next_plus())
 def ln(x):
  assert x.a>0
  with localcontext() as c:
   c.prec=PREC
   return I(x.a.ln().next_minus(),x.b.ln().next_plus())
 def squared(x):
  lo=0 if x.a<=0<=x.b else min(rounded(lambda:x.a*x.a,ROUND_FLOOR),rounded(lambda:x.b*x.b,ROUND_FLOOR))
  hi=max(rounded(lambda:x.a*x.a,ROUND_CEILING),rounded(lambda:x.b*x.b,ROUND_CEILING))
  return I(lo,hi)
 def pair(x):return [str(x.a),str(x.b)]
def as_i(x):return x if isinstance(x,I) else I(x)
def rational(x):return I(rounded(lambda:D(x.numerator)/D(x.denominator),ROUND_FLOOR),rounded(lambda:D(x.numerator)/D(x.denominator),ROUND_CEILING))
def atan_inverse(q):
 n=100;s=sum((Q((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n)),Q())
 nxt=Q((-1)**n,(2*n+1)*q**(2*n+1))
 return I(rational(min(s,s+nxt)).a,rational(max(s,s+nxt)).b)
pi=16*atan_inverse(5)-4*atan_inverse(239);zeta=pi.squared()/6
def li2_series(x):
 assert 0<=x.a<=x.b<=D('.5')
 power=x;answer=I(0);n=250
 for j in range(1,n+1):
  answer+=power/(j*j);power*=x
 tail=power/((n+1)*(n+1)*(1-x))
 return I(answer.a,(answer+tail).b)
def li2_point(x):
 x=I(x)
 if x.a==1:return zeta
 if x.a<=D('.5'):return li2_series(x)
 return zeta-x.ln()*(1-x).ln()-li2_series(1-x)
def li2(x):return I(li2_point(x.a).a,li2_point(x.b).b)

lam=I('.0454');mu=I('1.303');tau=I('.31562');s=I('.666');b=lam+mu+tau
def weight(a,x):
 a=as_i(a);x=as_i(x)
 return lam*x+mu*I(max(0,(x-a).a),max(0,(x-a).b))+tau*I(max(0,(x-s).a),max(0,(x-s).b))
def psi(x):return -(1-(-x).exp()).ln()
def derivative(a):return mu*(psi(weight(a,a))/b-as_i(a))
a0=I('1.08225');ws=weight(a0,s);wa=weight(a0,a0)
Ls=li2((-ws).exp());La=li2((-wa).exp())
integral=(zeta-Ls)/lam+(Ls-La)/(lam+tau)+La/b
K=20*lam+mu*(1-a0.squared()/2)+tau*I('1.560942')+integral
upper=K+derivative(a0).squared()/(2*mu)
assert upper.b<D('6.632161'),upper.pair()
assert derivative(I('1.082')).a>0
def gain(a):
 ans=I('-.024')
 for j in range(1,8):
  ans+=(1-(-I('.4')*j).exp())*((-weight(a,2)*j).exp()-(-weight(a,3)*j).exp())/(j*j*b)
 return ans
g99=gain(I('.99'));g103=gain(I('1.03'))
assert g99.a>D('.00409') and g103.a>D('.00573')
drops=[tau*(I('1.560942')-I('1.54425')),I('.00573'),I('.00409')+mu*I('.052').squared()/2,mu*I('.092').squared()/2]
drop=min(x.a for x in drops)
bound=I('6.632161')-I(drop)
assert bound.b<D('6.6269')
result={'status':'PASS','precision':PREC,'Kmax_upper':upper.pair(),'Kprime_1.082':derivative(I('1.082')).pair(),'gain_0.99':g99.pair(),'gain_1.03':g103.pair(),'minimum_certified_drop':str(drop),'rank20_entropy_upper':bound.pair(),'scope':'Outward numerical margins only. Pairwise covariance inequality, strong concavity, original crossing hypotheses and280000 exact hinge cells are separate reviewed proof inputs.'}
print(json.dumps(result,indent=2))
