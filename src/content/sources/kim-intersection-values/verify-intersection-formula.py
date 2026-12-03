"""Compare Kim's two closed forms, the Lab formula, and explicit band counting.

New verification code: MIT, Line Pencils Lab contributors.
This verifies algebra and finite band counts, not the geometric incidence theorems.
"""
import json
from math import comb,isqrt
from pathlib import Path
import argparse


def kim_ceil(n):
    q=isqrt(n)+(isqrt(n)**2<n)
    e=q*q-n
    return comb(n,2)-q*(n-q)+(q-1)*q*(2*q-1)//6-q+2-e+(e>=1)+(e>=3)


def kim_floor(n):
    k=isqrt(n)
    return comb(n,2)-k*(n+1)+k*(k+1)*(2*k+1)//6+isqrt(n-1)-isqrt(n+2)+3


def lab(n):
    r,s=isqrt(n-1),isqrt(n+2)
    return comb(n,2)-r*(n-1)+r*(r+1)*(2*r+1)//6-2*s+3+(s*s>n)


def band_count(n):
    q=isqrt(n)+(isqrt(n)**2<n)
    c=comb(n,2)
    result=set()
    for k in range(q):
        g=k*(n-k)+comb(k,2)+1
        h=k*(n-k)-comb(k,2)+1
        result.update(set(range(h,g+1))-{g-1,g-3})
    h=q*(n-q)-comb(q,2)+1
    result.update(set(range(h,c+1))-{c-1,c-3})
    return len(result)


def verify():
    for n in range(40,100001):
        assert kim_ceil(n)==kim_floor(n)==lab(n),n
        if n<600:
            assert band_count(n)==lab(n),n
    square_cases=[]
    for k in (7,10,100,10000,10**10):
        for offset in (-3,-2,-1,0,1,2,3):
            n=k*k+offset
            assert kim_ceil(n)==kim_floor(n)==lab(n),n
            square_cases.append({"n":str(n),"value":str(lab(n))})
    published={40:628,41:662,50:1011,100:4327,1000:478888}
    assert all(lab(n)==value for n,value in published.items())
    # p(K)=18*F_K(K^2-2) in Lemma 3.2; expand about K=7.
    coefficients=[sum(c*comb(power,j)*7**(power-j) for power,c in enumerate([-4,27,25,-18,2]) if power>=j) for j in range(5)]
    assert all(c>0 for c in coefficients)
    return {"status":"PASS","threeFormulaComparisonRange":[40,100000],"explicitBandUnionRange":[40,599],
            "publishedTable":{str(n):str(v) for n,v in published.items()},"largeSquareChecks":square_cases,
            "lemma32PolynomialAboutSeven":coefficients,
            "limits":"Kim's geometric theorem is stated for n>=40; these arithmetic checks do not extend it below 40 or reprove Langer's and Melchior's inequalities."}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    text=json.dumps(verify(),indent=2)+'\n'
    if args.output:args.output.write_text(text,encoding='utf-8',newline='\n')
    print(text)
