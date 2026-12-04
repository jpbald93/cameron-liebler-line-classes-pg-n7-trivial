import PaperCLN7.Basic

/-!
# The algebra of Lemma 4.1 and the q = 7 polynomial

Lemma 4.1 of the paper evaluates
`Q_{a,b}(c) = Σ_{T ∋ P} (x_T - a)(x_T - b)`,
where the solid parameters `x_T` satisfy the two moment identities (4). This file records the
algebraic content: the sum-to-moments identity, the `θ`-identity behind the leading coefficient,
the leading coefficient itself, and the fully expanded q = 7 polynomial printed in the paper.
-/

namespace PaperCLN7

/-- Sum of `(x-a)(x-b)` over a finite set, in terms of the first two moments and the cardinality.
This is the step that turns the moment identities (4) into the quadratic `Q_{a,b}`. -/
theorem sum_quadratic {ι : Type*} (s : Finset ι) (x : ι → ℤ) (a b : ℤ) :
    s.sum (fun i => (x i - a) * (x i - b))
      = s.sum (fun i => (x i) ^ 2) - (a + b) * s.sum (fun i => x i)
        + (s.card : ℤ) * a * b := by
  calc s.sum (fun i => (x i - a) * (x i - b))
      = s.sum (fun i => ((x i) ^ 2 - (a + b) * (x i) + a * b)) := by
        refine Finset.sum_congr rfl ?_
        intro i _
        ring
    _ = s.sum (fun i => (x i) ^ 2) - s.sum (fun i => (a + b) * (x i)) + s.sum (fun _ => a * b) := by
        rw [Finset.sum_add_distrib, Finset.sum_sub_distrib]
    _ = s.sum (fun i => (x i) ^ 2) - (a + b) * s.sum (fun i => x i) + (s.card : ℤ) * a * b := by
        rw [← Finset.mul_sum, Finset.sum_const, nsmul_eq_mul]
        ring

/-- `(q+1)θ₃ - θ₂² = -q²` — the identity that produces the leading coefficient of `Q_{a,b}`. -/
theorem theta_identity (q : ℤ) :
    (q + 1) * th3 q - (th2 q) ^ 2 = -q ^ 2 := by
  simp only [th3, th2]
  ring

/-- Lemma 4.1: the coefficient of `c²` in `Q_{a,b}` is `q²(q+1)((q+1)θ₃ - θ₂²) = -q⁴(q+1)`,
in particular it is nonzero. -/
theorem lead_coeff (q : ℤ) :
    q ^ 2 * (q + 1) * ((q + 1) * th3 q - (th2 q) ^ 2) = -q ^ 4 * (q + 1) := by
  rw [theta_identity]
  ring

/-- Lemma 4.1 at q = 7, in full. With the moments
`S₁ = 57k - 400h` and `S₂ = 8k(k-1) + 57k - 2·57·h·k + 400h²`, `k = 399c + C`, `h = 56c`,
the sum `S₂ - (a+b)S₁ + 400ab` is the polynomial printed in the paper. -/
theorem Q7_expansion (a b C c : ℤ) :
    (8 * (399 * c + C) * ((399 * c + C) - 1) + (399 * c + C) * 57
        - 2 * (56 * c) * (399 * c + C) * 57 + 400 * (56 * c) ^ 2)
      - (a + b) * ((399 * c + C) * 57 - 400 * (56 * c)) + 400 * a * b
    = -19208 * c ^ 2 + (19551 - 343 * (a + b)) * c + 8 * C ^ 2
        + (49 - 57 * (a + b)) * C + 400 * a * b := by
  ring

end PaperCLN7
