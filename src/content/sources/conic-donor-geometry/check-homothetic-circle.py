# SPDX-License-Identifier: MIT
from pathlib import Path
import json
here=Path(__file__).resolve().parent
rows=[]
for p in (5,13,17,29):
 chi=lambda x:0 if x%p==0 else (1 if pow(x%p,(p-1)//2,p)==1 else -1)
 D=next(x for x in range(2,p) if chi(x)==-1);Q=lambda x,y:(x*x-D*y*y)%p
 # sign of z on norm-one group from trace identity, with special z=-1
 def eps(x,y):
  if (x%p,y%p)==(p-1,0):return -1 # |U|=p+1=2 mod4
  return chi(2+2*x)
 count=0
 for rho in (1,2):
  for a in range(1,p):
   r=rho*a%p
   for ap in range(1,p):
    if ap in (a,(-a)%p):continue
    rp=rho*ap%p;k=(ap-a)%p
    for t in range(1,p):
     h=k*(t+D*pow(t,-1,p))*pow(2,-1,p)%p;u=k*(t-D*pow(t,-1,p))*pow(2,-1,p)%p
     if not u:continue
     A=(u+r+rp)%p;B=(u+r-rp)%p;C=(u-r+rp)%p;E=(u-r-rp)%p
     if not A*B*C*E%p:continue
     # circle-circle difference makes x linear in y (h may be0); direct O(p) search
     pts=[]
     if h:
      for y in range(p):
       x=(2*D*(ap-a)*y+Q(h,ap)-Q(0,a)+r*r-rp*rp)*pow(2*h,-1,p)%p
       if Q(x,y-a)==r*r%p and Q(x-h,y-ap)==rp*rp%p:pts.append((x,y))
     else:
      y=(D*(a*a-ap*ap)+r*r-rp*rp)*pow(2*D*(a-ap),-1,p)%p
      for x in range(p):
       if Q(x,y-a)==r*r%p and Q(x-h,y-ap)==rp*rp%p:pts.append((x,y))
     assert len(pts)==(2 if chi(A*B*C*E)==-1 else 0),(p,a,ap,t,pts)
     if pts:
      s=chi(2*k*pow(r,-1,p))*chi(t*A*B);sp=chi(2*k*pow(rp,-1,p))*chi(t*B*E)
      assert all(eps(x*pow(r,-1,p),(y-a)*pow(r,-1,p))==s and eps((x-h)*pow(rp,-1,p),(y-ap)*pow(rp,-1,p))==sp for x,y in pts),(p,a,ap,t,pts,s,sp)
     count+=1
 rows.append({'p':p,'nonsquare':D,'heightParameterChecks':count})
(here/'homothetic-circle-check.json').write_text(json.dumps({'status':'PASS','checks':rows,'scope':'Every nondegenerate t and nonopposite pair of heights for rho1,2 in four fields; exact common-point existence and both half-circle signs. No asymptotic Fourier estimate checked.'},indent=2),encoding='utf8')
print(rows)
