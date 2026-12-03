"""Verify constants in the low-energy many-copy argument."""

from mpmath import iv


iv.dps = 35
q = iv.mpf


def lt(a, b):
    assert q(a).b < q(b).a, (a, b)


def main():
    beta = q(4)
    eta_bound = q(".81")*iv.exp(-q("1.5")*beta)
    alpha_bound = q(".00402")
    cutoff = q("3.2")
    w = q("1.69")*4/3
    kappa = q(".0002")
    lt(-iv.ln(1-iv.exp(-q(".5"))),".934")
    lt(iv.exp(q(".467"))/2/(1-iv.exp(-(3*beta-q(".934"))/2)),".81")
    lt(".43",iv.exp(-q(".125"))/2)
    lt(eta_bound,".00201")
    lt(eta_bound*iv.sqrt(beta),alpha_bound)
    lt("1.79",2/(1+2*eta_bound/q(".3"))-q(".18"))
    lt(1,q("1.79")**2*iv.ln(2)**2/(4*q(".6")**2))
    lt(-iv.ln(1-iv.exp(-q(".18"))),"1.81")
    c=q("1.007")
    lt(1+2*eta_bound/q(".6"),c)
    lt("1.64",(iv.ln(1-iv.exp(-2*c))-iv.ln(1-iv.exp(-q(".18")*c)))/c)
    lt("3.79",2*iv.ln(q(20)/3)-(13**2-q(".25")**2)*eta_bound**2/4)
    lt(2*q("1.81")/q("3.79"),".96")
    lt(q("1.81")/(q(".6")*iv.sqrt(beta)),"1.51")
    lt(iv.ln(q("7.8")),"2.06")
    lt(cutoff*13**2*(q("2.06")*alpha_bound+q("1.51")*alpha_bound**2)/(2*q("1.64")**2),".84")
    low_y=26*eta_bound
    lt(16,q(".04")/(iv.exp(low_y*(eta_bound+low_y/2))-1))
    s_bound=alpha_bound/(10*beta)
    lt(w/10,".25")
    lt(iv.exp(alpha_bound*s_bound*w*(1+w/20)),"1.001")
    lt(q("1.001")*(1+w/20)*(2*iv.sqrt(2)+24*iv.sqrt(2)/iv.exp(2)+3/w),10)
    lt(alpha_bound**2/(100*beta),kappa/2)
    lt(q(".59"),1-q(".169")-500*w*kappa/q(".98")**2)
    exponent=cutoff**2/2
    lt((cutoff/2+q("1.5")/(cutoff*beta))/(1-iv.exp(-exponent*beta)),"1.73")
    base = q(".43")*kappa/2
    lt(q("1.73")*iv.sqrt(beta)*iv.exp(-(exponent-q("1.5"))*beta)/base,".084")
    lt((4+q("7.5")*beta)*iv.sqrt(beta)*iv.exp(-q("4.5")*beta)/base,".05")

    # Lower sum for the Gibbs energy at beta=4 and alpha at its upper bound.
    # The theoretical Gibbs alpha is smaller, and each summand decreases with alpha.
    unit=10**14
    old=10**5
    total=q(0)
    while old<4*unit:
        new=min(4*unit,old+(old+4999)//5000)
        x,y=q(old)/unit,q(new)/unit
        mass=(y-x)*(y*y+x*y+x*x)/6
        total+=mass/(iv.exp(alpha_bound*y+beta*y*y/2)-1)
        old=new
    lt(".20",total)
    print("Gibbs energy at beta=4 >",total.a)
    print("PASS")


if __name__ == "__main__":
    main()
