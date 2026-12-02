----------------------------- MODULE Echo -----------------------------
EXTENDS Naturals
CONSTANTS N, MaxWeight, MaxLambda
VARIABLES weights, attenuation, strength, result, phase
vars == <<weights, attenuation, strength, result, phase>>
Indices == 1..N
Support(w) == {i \in Indices : w[i] > 0}
Init ==
    /\ weights \in [Indices -> 0..MaxWeight]
    /\ attenuation \in [Indices -> 0..2]
    /\ strength \in 0..MaxLambda
    /\ result = weights
    /\ phase = 0
Apply ==
    /\ phase = 0
    /\ result' = [i \in Indices |-> (1 + strength * attenuation[i]) * weights[i]]
    /\ phase' = 1
    /\ UNCHANGED <<weights, attenuation, strength>>
Next == Apply \/ UNCHANGED vars
Spec == Init /\ [][Next]_vars
SupportInvariant == Support(result) = Support(weights)
=============================================================================
