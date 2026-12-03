# SPDX-License-Identifier: MIT
from fractions import Fraction as F
from pathlib import Path
import json,math
checks=0
for j in range(1,101):
 for deg in range(101):
  assert F(deg*(deg-1),2)>=j*deg-F(j*(j+1),2);checks+=1
alpha,beta=F(7,3),F(25,3);j=4
threshold=((j+alpha)/4-F(1,2))/(F(j*(j+1),2)+beta)
linear=(alpha-F(1,2))/(F(j*(j+1),2)+beta)
assert threshold==F(13,220) and linear==F(1,10)
G=lambda u:max((2*j*u-1)/(j*(j+1)) for j in range(1,1001))
assert G(F(1,4))==F(1,20)
assert 120**2*G(F(31,120))==768
for deg in range(101):
 g=0 if deg<2 else F(deg*(deg-1),2)+deg-3
 assert g>=5*deg-13;checks+=1
x4,x5=F(2,52),F(1,52)
assert 4*x4+5*x5==F(1,4) and 7*x4+12*x5==F(1,2) and x4+x5==F(3,52)
assert F(13,220)>F(3,52)>F(1,20)
assert 4*573+5*264==3612 and 573+264==837 and 7*573+12*264==7179
assert 6*573+10*264==6078<7200
assert 837<840 and 7179<7200
# Formulae are asymptotic; the decomposition onset is deliberately not inferred.
out={'status':'PASS rational constants and inequalities','integerConvexityChecks':checks,'realThreshold':str(threshold),'realLinearCorrection':str(linear),'abstractThreshold':'1/20','selectedCarrierMelchiorThreshold':'3/52','uniform31mAbstractLeadingPointCount':768,'narrowFamilyLeadingBudgets':{'points':837,'availablePoints':840,'incidences':3612,'gBudget':7179,'availablePairBudget':7200,'consumedDualPairs':6078},'scope':'Exact constant and inequality checks; no explicit finite onset or geometric witness is certified by this script.'}
Path(__file__).with_name('check-results.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8');print(json.dumps(out,indent=2))
