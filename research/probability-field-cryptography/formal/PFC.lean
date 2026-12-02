import Mathlib

/- Candidate arithmetic theorems; not executed in authoring runtime.
   These are correctness lemmas, not security proofs. -/
namespace PFC
def step (n : Nat) : Nat :=
  if n % 2 = 0 then n / 2 else (3*n+1)/2

def lift (n h : Nat) : Nat × Nat :=
  (step n, 2*h+n%2)

def undo (p : Nat × Nat) : Nat × Nat :=
  (if p.2%2 = 0 then 2*p.1 else (2*p.1-1)/3, p.2/2)

theorem even_inverse (n : Nat) (h : n%2 = 0) :
    2*(n/2) = n := by omega

theorem odd_inverse (n : Nat) (h : n%2 = 1) :
    (2*((3*n+1)/2)-1)/3 = n := by omega

theorem history_append (h b : Nat) (hb : b < 2) :
    (2*h+b)/2 = h ∧ (2*h+b)%2 = b := by omega

theorem lift_inverse (n h : Nat) : undo (lift n h) = (n,h) := by
  have hb : n % 2 < 2 := Nat.mod_lt _ (by decide)
  have hmod := (history_append h (n%2) hb).2
  have hdiv := (history_append h (n%2) hb).1
  by_cases he : n%2 = 0
  · simp [undo, lift, step, hmod, hdiv, he, even_inverse n he]
  · have ho : n%2 = 1 := by omega
    simp [undo, lift, step, hmod, hdiv, he, odd_inverse n ho]

theorem lift_injective : Function.Injective (fun p : Nat × Nat => lift p.1 p.2) := by
  intro a b hab
  have ha := lift_inverse a.1 a.2
  have hb := lift_inverse b.1 b.2
  have h := congrArg undo hab
  rw [ha, hb] at h
  exact h

def cost (a b : ℝ) : ℝ := 1 + max 0 (b-a)

theorem cost_difference (a b : ℝ) :
    cost a b - cost b a = b-a := by
  unfold cost
  by_cases h : a ≤ b
  · rw [max_eq_right (sub_nonneg.mpr h), max_eq_left (sub_nonpos.mpr h)]
    ring
  · have h' : b ≤ a := le_of_lt (lt_of_not_ge h)
    rw [max_eq_left (sub_nonpos.mpr h'), max_eq_right (sub_nonneg.mpr h')]
    ring
end PFC
