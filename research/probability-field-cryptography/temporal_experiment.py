"""PFC-003 finite controls; NOT an encryption implementation. Standard library."""
from collections import Counter
from math import exp, log, sqrt, asin, sin, pi, gcd
import cmath

M=16
T=4

def f(x,t,k): return (x*x+(t+1)*x+k)%M

def g(h,t,k): return (h*h+3*h+t+k//16)%M

def forward(x,h,t,k):
    h=(h+f(x,t,k))%M
    x=(x+g(h,t,k))%M
    return x,h,(t+1)%T

def backward(x,h,t,k):
    t=(t-1)%T
    x=(x-g(h,t,k))%M
    h=(h-f(x,t,k))%M
    return x,h,t

def run(x,h,t,k,n=7):
    for _ in range(n): x,h,t=forward(x,h,t,k)
    return x,h,t

def main():
    states=[(x,h,t) for x in range(M) for h in range(M) for t in range(T)]
    keys=(0,1,37,173,255)
    checks=0
    for k in keys:
        images=set()
        for s in states:
            z=run(*s,k)
            images.add(z)
            for _ in range(7): z=backward(*z,k)
            assert z==s
            checks+=1
        assert len(images)==len(states)
    print('round trips:',checks,'distinct complete states per key:',len(states))
    c=Counter(run(*s,173)[0] for s in states)
    print('visible values:',len(c),'multiplicities:',sorted(set(c.values())))
    # Nonconservative cost ledger, distinct from heat/work.
    edges={('S','A'):(1,5),('A','D'):(2,6),('S','B'):(3,2),('B','D'):(4,3)}
    scores=[]
    for p in ('A','B'):
        w=[edges['S',p],edges[p,'D']]
        scores.append(tuple(map(sum,zip(*w))))
    print('directed costs A,B:',scores,'circulation:',(scores[0][0]-scores[0][1])-(scores[1][0]-scores[1][1]))
    # Potential switch occurs at intermediate node; heat is INTO system.
    V0={'S':0,'A':1,'B':2,'D':0}; V1={'S':0,'A':4,'B':-1,'D':0}
    for p in ('A','B'):
        q=V0[p]-V0['S']+V1['D']-V1[p]
        w=V1[p]-V0[p]
        assert q+w==V1['D']-V0['S']
        print('driven path',p,'work',w,'heat into system',q)
    # Continuous-time rates with local detailed balance on a driven cycle.
    # Positive direction uses affinity a=1 per edge and flat potential.
    kp,km=exp(.5),exp(-.5)
    J=(kp-km)/3
    sigma=3*J*log(kp/km)
    assert abs(sigma-(kp-km))<1e-12
    print('cycle current',round(J,9),'entropy production rate',round(sigma,9))
    # Grover control on public toy input-output pairs, not real credentials.
    target=173; probes=[(0,0,0),(1,2,1),(8,13,2)]
    outputs=[run(*s,target) for s in probes]
    hits=[k for k in range(256) if all(run(*s,k)==z for s,z in zip(probes,outputs))]
    n=256; theta=asin(sqrt(len(hits)/n))
    iters=round(pi/(4*theta)-.5)
    amplitudes=[1/sqrt(n)]*n
    print('toy matching keys:',hits,'Grover iterations:',iters)
    for j in range(iters+1):
        probability=sum(amplitudes[k]**2 for k in hits)
        assert abs(probability-sin((2*j+1)*theta)**2)<1e-10
        assert abs(sum(a*a for a in amplitudes)-1)<1e-10
        if j in (0,1,4,8,iters): print('Grover',j,round(probability,9))
        for k in hits: amplitudes[k]*=-1
        mean=sum(amplitudes)/n
        amplitudes=[2*mean-a for a in amplitudes]
    # Shor control: exact finite Fourier distribution for modular exponentiation
    # N=15, a=2, Q=64. Trace out the modular-value register.
    N,a,Q=15,2,64
    groups={}
    for x in range(Q): groups.setdefault(pow(a,x,N),[]).append(x)
    probs=[sum(abs(sum(cmath.exp(2j*pi*x*y/Q) for x in group))**2 for group in groups.values())/Q**2 for y in range(Q)]
    assert abs(sum(probs)-1)<1e-10
    peaks=[(y,round(p,9)) for y,p in enumerate(probs) if p>1e-8]
    print('Shor control Fourier peaks:',peaks)
    r=4
    assert pow(a,r,N)==1 and all(pow(a,j,N)!=1 for j in range(1,r))
    print('order:',r,'factors:',gcd(pow(a,r//2)-1,N),gcd(pow(a,r//2)+1,N))

if __name__=='__main__': main()
