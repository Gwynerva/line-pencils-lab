# Portable adaptation; output writes disabled. Licensing status unknown.
from pathlib import Path
from math import comb
import json
from positive_log_arithmetic import lnrat,SCALE
B=Path(__file__).resolve().parent;Z={'geometry_upper_log_fixed128':int(json.loads((B/'positive-log-certificate.json').read_text(encoding='utf-8'))['upper_log_cN_fixed128'])};C=[1,1,1,2,3,5,9,16,28,53,98,180,336,622,1120,2002];g=[0]*16;e=[0]*16
for n in range(1,16):
 g[n]=n*C[n]-sum(g[j]*C[n-j] for j in range(1,n));e[n]=(g[n]-sum(d*e[d] for d in range(1,n) if n%d==0))//n
N=3600;a=[0]*(N+1);a[0]=1
for k in range(1,16):
 cs=[comb(e[k],j) for j in range(min(e[k],N//k)+1)];out=[0]*(N+1)
 for n in range(N+1):out[n]=sum(cs[j]*a[n-k*j] for j in range(min(e[k],n//k)+1))
 a=out
lo=lnrat(a[N],up=False);up=Z['geometry_upper_log_fixed128'];print(e,sum(e),'lower',lo/SCALE,'upper',up/SCALE,'margin',(lo-up)/SCALE);assert lo>up
out={'status':'EXACT INTEGER CERTIFICATE PASS','scope':'ACTUAL C is not ANY positive independent repeat-occupancy product: factors 1+z^d+...+z^(md), m>=1 or infinity','N':N,'known_Euler_prefix_min':e,'mandatory_minimum_primitive_factors':sum(e),'hypothetical_lower_integer_at_N':str(a[N]),'lower_log_fixed128':lo,'geometry_upper_log_fixed128':up,'display_lower_log':lo/SCALE,'display_upper_log':up/SCALE,'display_margin':(lo-up)/SCALE,'c15_used_ONLY_verified_lower':2002,'c15_NOT_recomputed':True}

