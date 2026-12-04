import PaperCLN7.Basic

/-!
# The q = 7 residue tables of Section 5

Table 1 (residues allowed by (R2) for each feasible parameter), the admissible list (R3), the sets
`X_r` of Section 5, and the record of the misprint: with `x²` in place of `C(x,2)` the admissible
list is not (R3).
-/

namespace PaperCLN7

/-- **Table 1.** The residues `m mod 8` allowed by (R2) for each parameter that occurs in the
table. -/
theorem table1_row :
    res7 0 = ({0, 4} : Finset ℕ) ∧ res7 1 = {0, 1} ∧ res7 2 = {1, 5} ∧
    res7 18 = {1, 5} ∧ res7 21 = {6, 7} ∧ res7 24 = {2, 6} ∧ res7 25 = {4, 5} ∧
    res7 26 = {3, 7} ∧ res7 29 = {2, 3} ∧ res7 32 = {0, 4} ∧ res7 48 = {0, 4} ∧
    res7 49 = {0, 1} ∧ res7 50 = {1, 5} := by
  decide

/-- **(R3).** The parameters `x` with `8 ≤ x ≤ 25` admissible under (R2) are exactly
`8, 9, 10, 13, 16, 17, 18, 21, 24, 25`. -/
theorem admissible_7 :
    ((Finset.Icc 8 25).filter (fun x => (res7 x).card ≠ 0))
      = ({8, 9, 10, 13, 16, 17, 18, 21, 24, 25} : Finset ℕ) := by
  decide

/-- **The residue classes of Section 5.** For each residue `r`, `X_r` is the entry of the table
in the proof of Theorem A. -/
theorem residue_classes_7 :
    Xr 0 = ({0, 32, 49} : Finset ℕ) ∧ Xr 1 = {1, 18, 50} ∧ Xr 2 = {24, 29} ∧
    Xr 3 = {26, 29} ∧ Xr 4 = {25, 32} ∧ Xr 5 = {18, 25} ∧ Xr 6 = {21, 24} ∧
    Xr 7 = {21, 26} := by
  decide

/-- The same admissibility computation with `x ^ 2` in place of `C(x,2)` gives
`8, 12, 16, 20, 24`, which is not (R3): the printed equality `x² + m(m-x) ≡ 0` cannot be the
one behind Table 1. -/
theorem x_sq_version :
    ((Finset.Icc 8 25).filter (fun x => (res7sq x).card ≠ 0))
      = ({8, 12, 16, 20, 24} : Finset ℕ) := by
  decide

/-- A concrete refutation of the printed form: for the plane class `line(H)` (`x = 1`, `m = 1`)
the congruence with `x ^ 2` fails. -/
theorem x_sq_fails_for_plane_class : (1 * 1 + 1 * (1 - 1)) % 8 ≠ 0 := by
  decide

end PaperCLN7
