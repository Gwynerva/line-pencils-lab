# Portable adaptation of the preserved certificate, with output writes disabled. Licensing status unknown.
"""ALL-INTEGER certificate: C and D cannot have all nonnegative LOGARITHMIC coefficients.
No unknown c(n) computed. Geometry upper for c(3600), known-prefix exp-log lower.
Uses per-bin rational weights, exact hull/support integration, directed integer logs.
"""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import json,time,hashlib
from positive_log_arithmetic import lnrat,loggeom_upper,SCALE,BITS,WD,ceildiv
BASE=Path(__file__).resolve().parent;N=3600;RN=60;SG=60000;QR=10**6
PARAM=json.loads((BASE/'positive-log-parameters.json').read_text(encoding='utf-8'))
assert PARAM['N']==N and RN*RN==N and SG%RN==0

def support_table(maxindex):
 # R(E)=E^2-E+2 max(0,E-3,E^3/64 for E>=4), E in intervals[i/10,(i+1)/10].
 X=[];Y=[]
 for i in range(10,N*5):
  num=320*i*i-3200*i+max(0,6400*(i-30),i**3 if i>=40 else 0)
  xx=isqrt(num*QR*QR//32000)
  assert 32000*xx*xx<=num*QR*QR<32000*(xx+1)*(xx+1)
  X.append(xx);Y.append((i+1)*(QR//10))
 H=[]
 for i in range(len(X)):
  while len(H)>=2:
   a,b=H[-2:]
   if (Y[b]-Y[a])*(X[i]-X[b]) <= (Y[i]-Y[b])*(X[b]-X[a]):H.pop()
   else:break
  H.append(i)
 for a,b,c in zip(H,H[1:],H[2:]):
  assert (Y[b]-Y[a])*(X[c]-X[b]) > (Y[c]-Y[b])*(X[b]-X[a])
 out=[];delta=SG//RN
 for j in range(maxindex+1):
  if j<delta:out.append((N//2)*QR*SG);continue
  q=j-delta;lo=0;hi=len(H)-1
  while lo<hi:
   mid=(lo+hi)//2;a,b=H[mid:mid+2]
   if (Y[b]-Y[a])*SG > q*(X[b]-X[a]):lo=mid+1
   else:hi=mid
  z=Y[H[lo]]*SG-q*X[H[lo]]
  # maximum over concave upper hull. Exhaustive spotchecks exact.
  if j%997==0:assert z==max(y*SG-q*x for x,y in zip(X,Y))
  out.append(max(QR*SG,z))
 assert all(a>=b for a,b in zip(out,out[1:]))
 return out,len(H)

def ghost(A):
 q=[0]
 for n in range(1,len(A)):q.append(n*A[n]-sum(q[j]*A[n-j] for j in range(1,n)))
 assert all(x>0 for x in q[1:]);return q

def positive_log_lower(q,m):
 # n L_n = FLOOR of known-prefix ghost recurrence. A genuine integer lower.
 L=[1]
 for n in range(1,m+1):L.append(sum(q[j]*L[n-j] for j in range(1,min(n,len(q)-1)+1))//n)
 assert all(x>0 for x in L);return L[m]

if __name__=='__main__':
 st=time.monotonic();ps=[{k:F(v) for k,v in row.items()} for row in PARAM['rows']]
 assert ps[0]['lo']==0 and ps[-1]['hi']==1
 assert all(a['hi']==b['lo'] for a,b in zip(ps,ps[1:]))
 assert all(p[k]>0 for p in ps for k in ['v','c','d','e','k'])
 maxidx=max(int(p[k]*SG) for p in ps for k in ['e','k'])
 assert all((p[k]*SG).denominator==1 for p in ps for k in ['e','k'])
 B,hullsize=support_table(maxidx)
 sums=[0]
 for j in range(maxidx):sums.append(sums[-1]+B[j]*((j+1)**3-j**3))
 rows=[]
 for bi,p in enumerate(ps):
  e=p['e'];k0=p['k'];A=4*p['v']*F(sums[int(e*SG)],QR*SG**4)+p['c']*F(B[int(k0*SG)],QR*SG)
  budget=RN*(A+p['d']*(1-p['lo']**2));total=ceildiv(budget.numerator*SCALE,budget.denominator)
  for k in range(3,N+1):
   x=F(k,RN);h=x**4 if x<=e else 4*e**3*x-3*e**4;g=(x-p['hi'])**2/x if x>p['hi'] else 0
   w=p['v']*h+p['c']*max(F(0),x-k0)+p['d']*g;wf=w.numerator*WD//w.denominator
   assert wf>0;total+=loggeom_upper(wf)
  rows.append({'lo':str(p['lo']),'hi':str(p['hi']),'log_upper_fixed128':total,'display':total/SCALE})
  if bi%10==0:print('bin',bi,total/SCALE,'wall',time.monotonic()-st,flush=True)
 upper=max(row['log_upper_fixed128'] for row in rows)+lnrat(len(rows),up=True)
 C=[1,1,1,2,3,5,9,16,28,53,98,180,336,622,1120,2002]
 source=json.loads((BASE/'positive-log-certificate.json').read_text(encoding='utf-8'))['source_audit']
 # The saved provenance records certify the prefix used; this portable run verifies the arithmetic conditional on that prefix.

 lowers=[]
 for name,A,m,first in [('C',C,N,16),('D',C[1:],N-1,15)]:
  q=ghost(A);L=positive_log_lower(q,m);ll=lnrat(L,up=False)
  assert ll>upper
  lowers.append({'normalization':name,'known_prefix_ghost_coefficients':q,'target_coefficient_index':m,'first_possible_negative_log_index':first,'last_possible_negative_log_index':m,'integer_lower_coefficient_decimal':str(L),'log_lower_fixed128':ll,'display_log_lower':ll/SCALE,'proved_gap_lower':(ll-upper)/SCALE})
 out={'status':'EXACT INTEGER CERTIFICATE PASS','scope':'No unknown actual c(n) computed; refutes all-n nonnegative logarithmic coefficients for full C,D. c15 used only verified lower2002.','N':N,'upper_log_cN_fixed128':upper,'display_upper_log_cN':upper/SCALE,'source_audit':source,'c15_unresolved':17,'support_hull_size':hullsize,'support_grid':SG,'E_grid_denominator':10,'rows':rows,'lower_certificates':lowers,'wall_seconds':time.monotonic()-st}
 print('PASS',upper/SCALE,[(r['normalization'],r['display_log_lower'],r['proved_gap_lower']) for r in lowers],out['wall_seconds'])
