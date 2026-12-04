import PaperCLN7.Basic

/-!
# The algebraic step of Theorem C

Theorem C: `Q_{a,b}` is a nonzero quadratic, so the point weights `c_P` — all roots of `Q_{a,b}`
— take at most two values. This file proves the contrapositive core: a nonzero quadratic over `ℤ`
cannot vanish at three distinct points.
-/

namespace PaperCLN7

/-- A nonzero quadratic `A c² + B c + D` has no three distinct integer roots. -/
theorem quadratic_no_three_roots (A B D c1 c2 c3 : ℤ) (hA : A ≠ 0)
    (h12 : c1 ≠ c2) (h13 : c1 ≠ c3) (h23 : c2 ≠ c3)
    (h1 : A * c1 ^ 2 + B * c1 + D = 0)
    (h2 : A * c2 ^ 2 + B * c2 + D = 0)
    (h3 : A * c3 ^ 2 + B * c3 + D = 0) : False := by
  have e12 : (c1 - c2) * (A * (c1 + c2) + B) = 0 := by linear_combination h1 - h2
  have e13 : (c1 - c3) * (A * (c1 + c3) + B) = 0 := by linear_combination h1 - h3
  have f12 : A * (c1 + c2) + B = 0 := by
    rcases mul_eq_zero.mp e12 with h | h
    · exact absurd (sub_eq_zero.mp h) h12
    · exact h
  have f13 : A * (c1 + c3) + B = 0 := by
    rcases mul_eq_zero.mp e13 with h | h
    · exact absurd (sub_eq_zero.mp h) h13
    · exact h
  have h23' : A * (c2 - c3) = 0 := by linear_combination f12 - f13
  have hzero : c2 - c3 = 0 := by
    rcases mul_eq_zero.mp h23' with h | h
    · exact absurd h hA
    · exact h
  exact h23 (sub_eq_zero.mp hzero)

end PaperCLN7
