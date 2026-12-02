"""Finite PFC experiments (not a cipher), Python 3 standard library."""
from collections import Counter
from itertools import product as cartesian
from math import log2, exp, log

def forward(n, steps):
    h = 0
    for _ in range(steps):
        b = n & 1
        h = 2*h + b
        n = (3*n+1)//2 if b else n//2
    return n,h

def reverse(n,h,steps):
    for _ in range(steps):
        b=h&1
        h >>= 1
        if b:
            assert (2*n-1)%3 == 0
            n=(2*n-1)//3
            assert n&1
        else:
            n*=2
    return n

Q=((1,2,3,4),(2,-1,4,-3),(3,-4,-1,2),(4,3,-2,-1))
def mul(a,b): return (1 if a*b>0 else -1)*Q[abs(a)-1][abs(b)-1]
def inv(a): return a if abs(a)==1 else -a
def product(xs):
    r=1
    for x in xs: r=mul(r,x)
    return r
def halftrace(q): return q if abs(q)==1 else 0
def gauge_path(links,gs):
    return [mul(mul(gs[i],u),inv(gs[i+1])) for i,u in enumerate(links)]

def main():
    N=4096
    print("steps,unique_projected,max_multiplicity,conditional_entropy_bits,unique_lifted,round_trip_failures")
    for t in (1,4,8,16,32):
        pairs=[forward(n,t) for n in range(1,N+1)]
        counts=Counter(n for n,h in pairs)
        entropy=sum(c/N*log2(c) for c in counts.values())
        fails=sum(reverse(n,h,t)!=i for i,(n,h) in enumerate(pairs,1))
        print(t,len(counts),max(counts.values()),f"{entropy:.9f}",len(set(pairs)),fails,sep=",")
        assert fails==0 and len(set(pairs))==N
        if t==1:
            assert N-len(counts)==(N+2)//6
    assert forward(3,2)[0]==forward(32,2)[0]==8
    A=[2,3,1]; B=[3,2,1]; control=[2,3,1]
    a,b=product(A),product(B)
    W=mul(a,inv(b)); W0=mul(a,inv(product(control)))
    print("path products,loop,Wilson penalty,control penalty:",a,b,W,1-halftrace(W),1-halftrace(W0))
    units=(1,-1,2,-2,3,-3,4,-4)
    failures=tested=0
    for gs in cartesian(units,repeat=6):
        ap=product(gauge_path(A,[gs[i] for i in (0,1,2,5)]))
        bp=product(gauge_path(B,[gs[i] for i in (0,3,4,5)]))
        failures+=halftrace(mul(ap,inv(bp)))!=halftrace(W)
        tested+=1
    print("gauge configurations,failures:",tested,failures)
    assert tested==8**6 and failures==0
    V={'S':-1,'3':-2,'5':-3,'32':-1.5,'16':-2.5,'8':-4}
    paths=[['S','3','5','8'],['S','32','16','8']]
    def cost(path):
        return sum(1+max(0,V[y]-V[x]) for x,y in zip(path,path[1:]))
    for strength in (0,1,2):
        barriers=[cost(paths[0]),cost(paths[1])+strength*(1-halftrace(W))]
        print("coupling,barriers,probabilities:",strength,barriers,[exp(-x)/sum(exp(-y) for y in barriers) for x in barriers])
    print("forward base costs:",[cost(p) for p in paths],"reverse base costs:",[cost(p[::-1]) for p in paths])
    for p in paths:
        assert cost(p)-cost(p[::-1])==V[p[-1]]-V[p[0]]
    for power,t in ((100,10),(10,100)):
        print("thermal",power,t,power*t,25+.5*power*(1-exp(-t/10)))
    for power in (100,60):
        t=-10*log(1-25/(.5*power))
        print("equal target",power,t,power*t)
    print("ideal Landauer per one-third bit at 300 K:",1.380649e-23*300*log(2)/3)
if __name__=="__main__":
    main()
