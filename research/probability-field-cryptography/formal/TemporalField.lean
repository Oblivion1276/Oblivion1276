import Mathlib

/- PFC-003 candidate lemmas; Lean not available in authoring runtime.
   Abstract additive-group shear proof, not a security proof. -/
namespace PFCTemporal

def forward {G : Type*} [AddGroup G] (f g : G → G) (p : G × G) : G × G :=
  let h := p.2 + f p.1
  (p.1 + g h, h)

def backward {G : Type*} [AddGroup G] (f g : G → G) (p : G × G) : G × G :=
  let x := p.1 - g p.2
  (x, p.2 - f x)

theorem left_inverse {G : Type*} [AddGroup G] (f g : G → G) :
    Function.LeftInverse (backward f g) (forward f g) := by
  rintro ⟨x,h⟩
  simp [forward, backward]

theorem right_inverse {G : Type*} [AddGroup G] (f g : G → G) :
    Function.RightInverse (backward f g) (forward f g) := by
  rintro ⟨x,h⟩
  simp [forward, backward]

-- A nonzero loop sum excludes a scalar-potential representation.
theorem no_potential (a b c : ℝ) :
    (b-a)+(c-b)+(a-c) = 0 := by ring

theorem example_circulation : ((3:ℤ)-11)-(7-5) = -10 := by norm_num

-- First-law identity for two jumps and one protocol switch.
theorem driven_balance (s a a' d : ℝ) :
    (a-s + (d-a')) + (a'-a) = d-s := by ring
end PFCTemporal
