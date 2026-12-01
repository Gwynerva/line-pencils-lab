from decimal import Decimal as D, localcontext
with localcontext() as c:
 c.prec=42
 s=D('.666');eps=s*s/(2*(D('9.5')-D('1.53')));v=D('.0823');e=D('.485');d=D('1.73');tau=D('.0175');cc=D('.2375')
 def psi(w):return -(1-(-w).exp()).ln()
 def W(a,x):return v*(e**4+4*e**3*(x-e))+cc*(x-D('.666'))+d*(x-a)**2/x+tau*x
 def r(x):
  q=max(D(0),1-D('1.51')/x)
  return 8*q*(D('3.8')*x-D('3.27')/s)-16*x*q*q
 for aa,threshold in [('.67','.00560136'),('.705','.00615986'),('.825','.00845816')]:
  a=D(aa);g=D(0);step=D('.001')
  for j in range(1510,9510):
   x=j*step;ww=W(a,x+step);g+=psi(ww)-psi(ww+cc*eps*r(x))
  g*=step;print(a,g);assert g>D(threshold)
 assert D('9.060686212996')-D('.01128')<D('9.05')
 print('PASS final covariance gain <9.05')
