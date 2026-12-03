-------------------------- MODULE TemporalField --------------------------
EXTENDS Integers, FiniteSets
CONSTANTS M, T, K
VARIABLES x,h,t,origin
vars == <<x,h,t,origin>>
States == (0..(M-1)) \X (0..(M-1)) \X (0..(T-1))
F(v,p) == (v*v+(p+1)*v+K)%M
G(v,p) == (v*v+3*v+p+(K \div M))%M
Forward(s) == LET hh == (s[2]+F(s[1],s[3]))%M
              IN <<(s[1]+G(hh,s[3]))%M,hh,(s[3]+1)%T>>
Backward(s) == LET tt == (s[3]-1)%T
                   xx == (s[1]-G(s[2],tt))%M
               IN <<xx,(s[2]-F(xx,tt))%M,tt>>
Init == /\ origin \in States
        /\ <<x,h,t>> = origin
Next == /\ \/ <<x',h',t'>> = Forward(<<x,h,t>>)
           \/ <<x',h',t'>> = Backward(<<x,h,t>>)
        /\ UNCHANGED origin
Spec == Init /\ [][Next]_vars
TypeOK == <<x,h,t>> \in States
RoundTrip == /\ Backward(Forward(<<x,h,t>>)) = <<x,h,t>>
             /\ Forward(Backward(<<x,h,t>>)) = <<x,h,t>>
=============================================================================
