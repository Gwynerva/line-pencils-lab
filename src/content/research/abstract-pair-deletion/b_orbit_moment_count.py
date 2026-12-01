"""Exact full b(n): orbit-compressed square-zero exponential, modular moments/BM.
No capacity profiles or labelled pair-mask table are enumerated.
Exact canonicalization is elementary and slow; no polynomial global claim.
Known certified Mersenne primes cover only inputs passing the explicit bound.
"""
from itertools import combinations
from math import comb
import argparse,json
from b_point_graph_support import ExactGraphRegistry

def candidate_count(n):
    M=comb(n,2); dp=[0]*(M+1);dp[0]=1
    for k in range(3,n+1):
        w=comb(k,2)
        for j in range(w,M+1):dp[j]+=dp[j-w]
    return sum(dp)

def bm(seq,p):
    C=[1];B=[1];L=0;m=1;b=1
    for N in range(len(seq)):
        d=sum(C[i]*seq[N-i] for i in range(L+1))%p
        if not d:m+=1;continue
        T=C[:];coef=d*pow(b,-1,p)%p
        if len(C)<len(B)+m:C += [0]*(len(B)+m-len(C))
        for j in range(len(B)):C[j+m]=(C[j+m]-coef*B[j])%p
        if 2*L<=N:L=N+1-L;B=T;b=d;m=1
        else:m+=1
    return L

def count(n,p=None):
    if n<0:raise ValueError('n must be nonnegative')
    M=comb(n,2);radices=[M//comb(k,2)+1 for k in range(3,n+1)]
    K=1;weights={}
    for k,R in zip(range(3,n+1),radices):weights[k]=K;K*=R
    bound=max(K,(M+1)**(M+1))
    certified=[(1<<e)-1 for e in (127,521,2203)]
    if p is None:p=next((x for x in certified if x>bound),None)
    if p not in certified or p<=bound:raise ValueError('Need a larger certified prime than this baseline provides')
    D=candidate_count(n);J=2*D
    if p<=J:raise ValueError('Prime must also exceed the factorial shift length')
    # Factorial-normalized binomial shifts are polynomial convolutions.
    # Kronecker packing uses enough bytes to rule out inter-coefficient carries.
    factorial=[1]*J
    for j in range(1,J):factorial[j]=factorial[j-1]*j%p
    invfactorial=[pow(v,-1,p) for v in factorial]
    width=(2*p.bit_length()+J.bit_length()+7)//8
    def pack(values):return int.from_bytes(b''.join(v.to_bytes(width,'little') for v in values),'little')
    kernels={k:pack([pow(w,j,p)*invfactorial[j]%p for j in range(J)]) for k,w in weights.items()}
    def shifted(packed,k):
        raw=(packed*kernels[k]).to_bytes((2*J-1)*width,'little')
        return [factorial[j]*(int.from_bytes(raw[j*width:(j+1)*width],'little')%p)%p for j in range(J)]
    registry=ExactGraphRegistry()
    representative=registry.canonical
    layers=[{} for _ in range(M+1)];layers[0][representative(())]=[1]+[0]*(J-1)
    mom=[0]*J;states=0;transition_count=0;peak_vectors=1
    for mass in range(M+1):
        for graph,raw in layers[mass].items():
            states+=1
            inv=pow(mass,-1,p) if mass else 1
            values=[v*inv%p for v in raw]
            packed=pack([values[j]*invfactorial[j]%p for j in range(J)])
            shifted_cache={}
            for j in range(J):mom[j]=(mom[j]+values[j])%p
            used=set(graph);branches={}
            for k in range(3,n+1):
                for A in combinations(range(n),k):
                    clique=set(combinations(A,2))
                    if used&clique:continue
                    child=representative(tuple(sorted(used|clique)))
                    key=(child,k);branches[key]=branches.get(key,0)+1
            for (child,k),mult in branches.items():
                transition_count+=1;out=layers[len(child)].setdefault(child,[0]*J)
                if k not in shifted_cache:shifted_cache[k]=shifted(packed,k)
                moved=shifted_cache[k];factor=mult*comb(k,2)%p
                for j in range(J):out[j]=(out[j]+factor*moved[j])%p
        peak_vectors=max(peak_vectors,sum(len(layer) for layer in layers[mass:]))
        layers[mass].clear()
    return {'n':n,'b':bm(mom,p),'candidate_bound':D,'reachable_graph_orbits':states,'orbit_transitions':transition_count,'isomorphism_tests':registry.tests,'labelled_registry_aliases':len(registry.aliases),'peak_moment_vectors':peak_vectors,'field_bits':p.bit_length(),'scope':'complete exact edge-Euler orbit-total moments; no profile dictionary; exponential orbit baseline'}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('n',type=int);a=parser.parse_args()
    print(json.dumps(count(a.n)))
