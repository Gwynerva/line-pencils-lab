# SPDX-License-Identifier: MIT
"""Exact arithmetic identities, not a replay of asymptotic design existence."""
from fractions import Fraction as F
import json

def G(u):return max((2*j*u-1)/(j*(j+1)) for j in range(1,101))

def verify():
 convex=0
 for r in range(101):
  for j in range(1,31):
   assert r*(r-1)/2 >= j*r-F(j*(j+1),2);convex+=1
 mixture=0
 for r in range(2,30):
  for step in range(21):
   p=F(step,20);u=p/F(r-1)+(1-p)/r
   cost=p/F(r*(r-1))+(1-p)/F(r*(r+1))
   assert cost==G(u);mixture+=1
 inversions=0
 # Rational points on every active branch of the envelope.
 # x=a^2 and y=s(a) are rational; G(y/x)=1/x.
 for j in range(1,30):
  for step in range(21):
   x=F(j*(j-1))+F(step,20)*(2*j)
   if not x:continue
   y=min((h+1+x/h)/2 for h in range(1,101))
   assert y==(j+1+x/j)/2
   assert G(y/x)==1/x;inversions+=1
 # The two-color exact asymptotic support calculation.
 assert F(7,20)-F(1,32)+F(3,4)**2*G(F(2,3))==F(19,40)
 assert F(9,20)<F(223,480)<F(19,40)
 return dict(status='PASS',integerConvexInequalities=convex,uniformMixtureIdentities=mixture,envelopeInverseIdentities=inversions,twoColorPointCost='19/40',scope='Exact rational identities underlying the envelopes. Wilson and Pippenger–Spencer existence and the mixed-rank asymptotic limit require their written proofs.')

if __name__=='__main__':print(json.dumps(verify(),indent=2))
