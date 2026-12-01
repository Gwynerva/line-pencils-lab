"""Exact arbitrary-length abstract kernels with demands 1,2,3."""
from math import comb,isqrt

def triples(n):
    return (n*((n-1)//2))//3-int(n%6==5) if n>=3 else 0

def inverse_triples(t):
    if t==0:return 0
    answers=[]
    for r,(b,c) in enumerate([(-2,0),(1,0),(2,0),(5,1),(6,1),(9,2)]):
        if c>=t:q=0
        else:
            q=max(0,(-b+isqrt(b*b+24*(t-c)))//12)
            while 6*q*q+b*q+c<t:q+=1
        answers.append(6*q+r)
    return min(answers)

def inverse_pairs(w):
    if not w:return 0
    n=(1+isqrt(1+8*w))//2
    return n+int(comb(n,2)<w)

def minimum(t,u,v=0):
    assert min(t,u,v)>=0
    return max(inverse_triples(t),inverse_pairs(3*t+u),int(t+u+v>0))

def count(m,n):
    if not n:return int(not m)
    C=comb(n,2);T=min(m,triples(n),C//3)
    j=min(T,max(-1,(C-m)//2))
    return ((j+1)*(m+1)-j*(j+1)//2+(T-j)*(C+1)
            -3*(T*(T+1)-j*(j+1))//2)

if __name__=='__main__':
    checks=0
    for n in range(101):
        for m in range(101):
            direct=sum(max(0,1+min(m-t,comb(n,2)-3*t)) for t in range(min(m,triples(n))+1)) if n else int(not m)
            assert count(m,n)==direct,(m,n)
            checks+=1
    for t in range(10001):
        n=inverse_triples(t)
        assert triples(n)>=t and (not n or triples(n-1)<t),(t,n)
    big=10**100
    print({'status':'PASS','mass_states':checks,'inverse_values':10001,
           'arbitrary_length_example':{'t':big,'u':big,'v':big,'minimum':minimum(big,big,big)}})
