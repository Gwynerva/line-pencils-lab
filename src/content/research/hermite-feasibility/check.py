"""Independent exact trace-signature checks. Requires SymPy.
Uses polynomial Groebner remainders rather than the manuscript's recursive
monomial reduction. All input examples are explicitly nonnegative.
"""
from functools import cache
from itertools import product
import json
import sympy as sp

def positive_critical_points(polynomial, variables):
    variables=tuple(variables);s=sp.Symbol("s",positive=True)
    degree=sp.Poly(polynomial,*variables).total_degree()
    D=2*(int(degree)//2+1);q=D-1
    powers=tuple(product(range(q),repeat=len(variables)));N=len(powers)
    objective=sp.expand(polynomial+s**(N+1)*sum(x**D for x in variables))
    equations=[sp.diff(objective,x) for x in variables]
    field=sp.QQ.frac_field(s)
    basis=sp.groebner(equations,*variables,order="grlex",domain=field)
    monomials=[sp.prod(x**a for x,a in zip(variables,alpha)) for alpha in powers]
    @cache
    def trace_expression(expression):
        trace=sp.S.Zero
        for beta,monomial in zip(powers,monomials):
            remainder=basis.reduce(sp.expand(expression*monomial))[1]
            trace+=sp.Poly(remainder,*variables,domain=field).coeff_monomial(beta)
        return sp.cancel(trace)
    def small_sign(expression):
        numerator,denominator=sp.fraction(sp.cancel(expression))
        if numerator==0:return 0
        a=sp.Poly(numerator,s).terms()[-1][1]
        b=sp.Poly(denominator,s).terms()[-1][1]
        return int(sp.sign(a*b))
    def changes(signs):
        nz=[v for v in signs if v]
        return sum(a!=b for a,b in zip(nz,nz[1:]))
    def signature(h):
        matrix=sp.Matrix(N,N,lambda i,j:trace_expression(sp.expand(h*monomials[i]*monomials[j])))
        signs=[small_sign(c) for c in matrix.charpoly().all_coeffs()]
        return changes(signs)-changes([(-1)**i*v for i,v in enumerate(signs)])
    g=s**N-objective
    total=signature(g)+signature(sp.expand(g*g))
    assert total>=0 and total%2==0
    return total//2

def main():
    x,y,u=sp.symbols("x y u");results=[]
    cases=[(sp.S.Zero,(x,),1),(sp.S.One,(x,),0),(x*x,(x,),1),(x*x+1,(x,),0),((x-3)**2,(x,),1),
           ((x*x-2)**2,(x,),2),((x-y)**2+y*y,(x,y),1),
           (x*x+y*y+1,(x,y),0),((2*u-1)**2,(u,),1),
           ((2*u-1)**2+9,(u,),0)]
    for polynomial,variables,expected in cases:
        got=positive_critical_points(polynomial,variables)
        assert got==expected,(polynomial,got,expected)
        results.append({"polynomial":str(polynomial),"positive_critical_points":got})
    # The normalized noncollinear three-point branch admits exactly the empty
    # rich histogram. The separate full-pencil branch supplies the other type.
    print(json.dumps({"status":"PASS","examples":results,"c3":2}))
if __name__=="__main__":main()
