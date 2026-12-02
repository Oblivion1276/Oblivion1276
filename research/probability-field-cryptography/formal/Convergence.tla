-------------------------- MODULE Convergence --------------------------
EXTENDS Naturals, Sequences
CONSTANTS MaxStart, MaxDepth, MaxBudget
VARIABLES origin, current, history, spent, budget, authorized, released
vars == <<origin, current, history, spent, budget, authorized, released>>
Step(n) == IF n % 2 = 0 THEN n \div 2 ELSE (3*n+1) \div 2
InvStep(n,b) == IF b = 0 THEN 2*n ELSE (2*n-1) \div 3
RECURSIVE Recover(_, _)
Recover(n,h) ==
    IF Len(h) = 0 THEN n
    ELSE Recover(InvStep(n,h[Len(h)]), SubSeq(h,1,Len(h)-1))
Init ==
    /\ origin \in 1..MaxStart
    /\ current = origin
    /\ history = <<>>
    /\ spent = 0
    /\ budget \in 0..MaxBudget
    /\ authorized \in BOOLEAN
    /\ released = FALSE
Forward ==
    /\ ~released
    /\ Len(history) < MaxDepth
    /\ current' = Step(current)
    /\ history' = Append(history, current % 2)
    /\ UNCHANGED <<origin, spent, budget, authorized, released>>
Backward ==
    /\ ~released
    /\ Len(history) > 0
    /\ current' = InvStep(current,history[Len(history)])
    /\ history' = SubSeq(history,1,Len(history)-1)
    /\ UNCHANGED <<origin, spent, budget, authorized, released>>
Policy ==
    /\ ~released
    /\ budget' \in 0..MaxBudget
    /\ UNCHANGED <<origin, current, history, spent, authorized, released>>
Work ==
    /\ ~released
    /\ spent < MaxBudget
    /\ spent' = spent + 1
    /\ UNCHANGED <<origin, current, history, budget, authorized, released>>
Release ==
    /\ ~released
    /\ authorized
    /\ spent >= budget
    /\ released' = TRUE
    /\ UNCHANGED <<origin, current, history, spent, budget, authorized>>
Next == Forward \/ Backward \/ Policy \/ Work \/ Release \/ UNCHANGED vars
Spec == Init /\ [][Next]_vars
Reversible == Recover(current,history) = origin
ReleaseSafety == released => (authorized /\ spent >= budget)
=============================================================================
