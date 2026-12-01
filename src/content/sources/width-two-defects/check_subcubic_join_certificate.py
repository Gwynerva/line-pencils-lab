"""Exact certificate check for the uniform subcubic-join cleanliness lemma.
Not a b/c prefix enumeration: only the five exhaustive six-edge core graphs.
"""
import json
from itertools import combinations
from pathlib import Path

def cross(a,b):
 return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def pairings(xs):
 if not xs:
  yield ();return
 for j in range(1,len(xs)):
  for p in pairings(xs[1:j]+xs[j+1:]):yield ((xs[0],xs[j]),)+p

def main():
 data=json.loads(Path(__file__).with_name('subcubic-join-six-edge-certificate.json').read_text())
 P=data['points']
 assert all(dot(P[a],cross(P[b],P[c])) for a,b,c in combinations(range(6),3))
 expected={
 'C6':[(0,1),(1,2),(2,3),(3,4),(4,5),(5,0)],
 '2C3':[(0,1),(1,2),(2,0),(3,4),(4,5),(5,3)],
 'K23':[(i,j)for i in(0,1)for j in(2,3,4)],
 'theta123':[(0,1),(0,2),(2,1),(0,3),(3,4),(4,1)],
 'K4':list(combinations(range(4),2))}
 assert set(data['cases'])==set(expected)
 checked=0
 for name,E in expected.items():
  case=data['cases'][name]
  assert case['edges']==[list(e)for e in E]
  L=[cross(P[a],P[b])for a,b in E]
  result=[]
  for pairs in pairings(tuple(range(6))):
   Q=[];inc=[]
   for i,j in pairs:
    Q.append(cross(L[i],L[j]))
    common=set(E[i])&set(E[j])
    inc.append({k for k,e in enumerate(E)if common and next(iter(common)) in e}if common else{i,j})
   if set.intersection(*inc):continue
   determinant=dot(Q[0],cross(Q[1],Q[2]))
   assert determinant!=0,(name,pairs)
   result.append({'pairs':[list(p)for p in pairs],'det':determinant})
   checked+=1
  assert result==case['nonintended']
 print(f'PASS {checked} non-carrier identities disproved exactly in all five six-edge cores')
if __name__=='__main__':main()
