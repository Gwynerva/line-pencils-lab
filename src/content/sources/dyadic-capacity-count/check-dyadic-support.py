# SPDX-License-Identifier: MIT
"""Private independent recognition/support checks; not an aggregate DP implementation."""
import itertools,json,pathlib,random,time,sys
sys.stdout.reconfigure(encoding='utf-8');START=time.perf_counter()
def local(r,sigma,width):
 out=[(0,)*width]
 for k in range(4,r+1):
  h=[0]*width;h[k-4]+=1;out.append(tuple(h))
  for l in range(k,r+1):
   if k+l<=r+sigma:
    h=[0]*width;h[k-4]+=1;h[l-4]+=1;out.append(tuple(h))
 return out

def support(rs,ms,sigmas):
 width=rs[0]-3;out={(0,)*width}
 for r,m,sigma in zip(rs,ms,sigmas):
  opts=local(r,sigma,width)
  for _ in range(m):out={tuple(a+b for a,b in zip(h,g)) for h in out for g in opts}
 return out

def recognize(hist,rs,ms,sigmas):
 if len(hist)!=rs[0]-3 or any(k<0 for k in hist) or sum(hist)>2*sum(ms):return False
 z=[0]*4+list(hist)
 for j in range(len(rs)-1):
  s=rs[j+1];P=rs[j]+sigmas[j];H=sum(z[s+1:]);U=ms[j]-H
  if U<0:return False
  low=[0]*(s+1);v=0
  for k in range(s,3,-1):
   b=P-k;slots=z[b] if s<b<=rs[j] else 0;matched=min(z[k],v+slots);low[k]=z[k]-matched;v+=slots-matched
  if P>=2*s:
   seats=2*U
   for k in range(s,3,-1):take=min(seats,low[k]);low[k]-=take;seats-=take
  else:
   assert P==2*s-1
   high=min(U,low[s]);low[s]-=high;seats=2*U-high
   for k in range(s-1,3,-1):take=min(seats,low[k]);low[k]-=take;seats-=take
  z=low
 P=rs[-1]+sigmas[-1];A=sum(z);D=0
 for k in range(P//2+1,rs[-1]+1):D=max(D,sum(z[k:])-sum(z[:max(0,P-k+1)]))
 return (A+D+1)//2<=ms[-1]

def vectors(width,budget):
 if not width:yield ();return
 for n in range(budget+1):
  for tail in vectors(width-1,budget-n):yield (n,)+tail

cases=[]
# Includes all three near-dyadic gaps and independent local overlap flags.
for eps in [-1,0,1]:
 for sig in itertools.product([0,1],repeat=2):cases.append(([2*4+eps-sig[0],4],[1,1],list(sig)))
for eps1,eps2 in [(-1,-1),(-1,1),(0,0),(1,-1),(1,1)]:
 for sig in [(0,0,0),(1,1,1),(0,1,0)]:
  rd=4;r2=2*rd+eps2-sig[1];r1=2*r2+eps1-sig[0];cases.append(([r1,r2,rd],[1,1,1],list(sig)))
for rs,ms,sg in [([17,8,4],[0,1,1],[0,0,0]),([15,8,4],[1,0,1],[0,1,1]),([15,8,4],[1,1,0],[1,0,0]),([15,8,4],[0,0,0],[0,0,0]),([31,16,8,4],[1,0,0,0],[0,0,0,0]),([9,4],[2,1],[0,1]),([4],[3],[0]),([4],[3],[1]),([9],[2],[1])]:cases.append((rs,ms,sg))
checks=0;rows=[]
for rs,ms,sg in cases:
 exact=support(rs,ms,sg);count=0
 for h in vectors(rs[0]-3,2*sum(ms)):
  actual=recognize(h,rs,ms,sg);expected=h in exact
  assert actual==expected,(rs,ms,sg,h,actual,expected)
  count+=1
 checks+=count;rows.append({'ranks':rs,'counts':ms,'overlap':sg,'profilesChecked':count,'exactDistinctSupport':len(exact)})
print('Exhaustive cases',len(rows),'profiles',checks,flush=True)
# Growing rank/count cases: known actual local assignments and impossible top suffix.
rng=random.Random(818);growth=[]
for d in [2,3,4,5]:
 for scale in [1,8,64,256]:
  sig=[rng.randrange(2) for _ in range(d)];rs=[0]*d;rs[-1]=4*scale
  for j in range(d-2,-1,-1):rs[j]=2*rs[j+1]+[-1,0,1][j%3]-sig[j]
  ms=[max(1,scale//(j+1)) for j in range(d)];h=[0]*(rs[0]-3)
  for r,m,sigma in zip(rs,ms,sig):
   for _ in range(m):
    if rng.randrange(3)==0:continue
    a=rng.randint(4,r);h[a-4]+=1
    if r+sigma-a>=4 and rng.randrange(2):h[rng.randint(4,min(r,r+sigma-a))-4]+=1
  assert recognize(h,rs,ms,sig)
  bad=[0]*len(h);bad[-1]=ms[0]+1;assert not recognize(bad,rs,ms,sig)
  growth.append({'d':d,'scale':scale,'r1':rs[0],'donors':sum(ms),'parts':sum(h)})
# Structural frontier check for neighbor/reflection factor graph, not count DP timing.
widths=[]
for d in [2,3,4,5,6]:
 for r in [4,17,64,257]:
  sig=[j%2 for j in range(d)];rs=[0]*d;rs[-1]=r
  for j in range(d-2,-1,-1):rs[j]=2*rs[j+1]+[-1,0,1][j%3]-sig[j]
  ranks=list(range(4,rs[0]+1));order=sorted(ranks,key=lambda k:(min(k%r,r-k%r),k));pos={k:i for i,k in enumerate(order)};events={};active=peak=0
  for i,k in enumerate(order):
   adj=[k-1,k+1]+[rs[j]+sig[j]-k for j in range(d)];last=max([i]+[pos[t] for t in adj if t in pos])
   active-=events.get(i,0)
   if last>i:active+=1;events[last]=events.get(last,0)+1
   peak=max(peak,active)
  assert peak<=20*4**d,(d,r,peak)
  widths.append({'d':d,'rLast':r,'r1':rs[0],'frontierRankNodes':peak})
report={'exhaustiveCases':rows,'totalProfileChecks':checks,'growingRecognitionCases':growth,'frontierChecks':widths,'elapsedSeconds':time.perf_counter()-START,'limitations':'Finite recognition tests and support-union cardinalities; no implementation or benchmark of the claimed general aggregate DP. Frontier tests validate the proposed neighbor/reflection ordering structurally. No real geometry/canonical completion is certified by these tests.'}

if len(sys.argv)>1:pathlib.Path(sys.argv[1]).write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps({'profileChecks':checks,'growingCases':len(growth),'frontierChecks':len(widths),'seconds':report['elapsedSeconds']}))
