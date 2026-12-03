# SPDX-License-Identifier: MIT
"""Compare the s=2 specialization with the published hole-packing table."""
from math import comb
import json

def predicted(n,k,s):
 m=n-k
 assert m%s==0 and (m-1)%(s-1)==0
 assert k>s+1 and k*(s-1)<m-1
 A0=k*m//s;d=m-1-k*(s-1);e0=m*d//2;ell=d%s;w=comb(s+1,2)
 return A0+(2*e0-m*ell)//(2*w)-(ell==0 and e0%w!=0)

def published_leave(u,v):
 """Figure1, Bryant--Khodkar pp269--270; here v>2u+1."""
 a,b=u%6,v%6;m=v-u
 if (a,b) in {(1,1),(1,3),(3,1),(3,3),(5,5)}:return 0
 if (a,b) in {(1,5),(3,5)}:return 4
 if (a,b) in {(5,1),(5,3)}:return 5
 if (a,b) in {(0,0),(0,2),(2,0),(2,2),(4,4)}:return m//2
 if (a,b) in {(0,4),(2,4)}:return m//2+1
 if (a,b) in {(4,0),(4,2)}:return m//2+2
 if (a,b) in {(1,0),(1,2),(3,0),(3,2),(5,4)}:return v//2
 if (a,b) in {(1,4),(3,4)}:return v//2+1
 if (a,b) in {(5,0),(5,2)}:return v//2+2
 if (a,b) in {(4,1),(4,3)}:return u+2
 if (a,b) in {(0,5),(2,5)}:return u+1
 if (a,b) in {(0,1),(0,3),(2,1),(2,3),(4,5)}:return u
 raise AssertionError((a,b))

if __name__=='__main__':
 checked=0
 for m in range(6,601,2):
  for k in range(4,m-1):
   n=k+m;leave=published_leave(k,n)
   assert (comb(n,2)-comb(k,2)-leave)%3==0
   exact=(comb(n,2)-comb(k,2)-leave)//3
   assert predicted(n,k,2)==exact,(n,k,exact,predicted(n,k,2))
   checked+=1
 print(json.dumps({'status':'PASS','s2_table_comparisons':str(checked),'external_order_min':'6','external_order_max':'600','scope':'Finite s=2 consistency with the independently transcribed primary Figure1. Higher fixed ranks and eventual existence are proved separately, not certified by these finite checks.'},indent=2))
