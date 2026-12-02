"""Analytic toy examples; not the historical SU(2) Monte Carlo simulation."""
from math import exp, sqrt, cos, isclose
def eig(a,b,z2):
    d=sqrt((a-b)**2+4*z2)
    return ((a+b-d)/2,(a+b+d)/2)
def main():
    m,lam,tau=1.2,.7,3
    # Echo of a single spectral mode multiplies amplitude, not exponent.
    for t in (0,1,2,5):
        assert isclose(exp(-m*t)+lam*exp(-m*(t+tau)),
                       (1+lam*exp(-m*tau))*exp(-m*t))
    # Fixed-frequency eigenvalues depend on magnitude, not a single phase.
    for phi in (0,.5,1,2,3):
        z2=(.4*cos(phi))**2+(.4**2)*(1-cos(phi)**2)
        assert all(isclose(x,y) for x,y in zip(eig(1,2,z2),eig(1,2,.4**2)))
    for k,m2 in ((1,1),(.5,1),(2,3)):
        lo,hi=eig(k,k+m2,k*k)
        assert lo>0 and hi>0
        print("two-mode stiffness",k,m2,lo,sqrt(lo))
    assert eig(0,1,.25)[0]<0
    print("echo, phase and stiffness sanity checks passed")
if __name__=="__main__":
    main()
