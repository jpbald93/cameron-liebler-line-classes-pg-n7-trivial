import PaperCLN7.Basic

/-!
# The arithmetic step of Theorem B

Theorem B's proof (identity (3)) shows that `q/(q+1) · (m_π - m_π')` is an integer for any two
planes. Since consecutive integers are coprime, `q+1` divides `m_π - m_π'`.
-/

namespace PaperCLN7

/-- If `(q+1) ∣ q(m - m')` then `(q+1) ∣ (m - m')`: `q` and `q+1` are coprime, so Euclid's
lemma applies. This is the arithmetic content of the residue theorem. -/
theorem residue_step (q m m' : ℤ) (h : (q + 1) ∣ q * (m - m')) : (q + 1) ∣ (m - m') := by
  have hcop : IsCoprime (q + 1) q := ⟨1, -1, by ring⟩
  exact hcop.dvd_of_dvd_mul_left h

end PaperCLN7
