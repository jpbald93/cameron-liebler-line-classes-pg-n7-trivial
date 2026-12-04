import Mathlib

/-!
# Paper CLN7 — notation for the algebraic core

Paper: "Cameron–Liebler line classes of PG(n, 7), n ≥ 4, are trivial", by Josh Bald.

This module fixes the notation used by Lemma 4.1, Theorem B and the tables of Section 5:
`th2 q = q^2 + q + 1` (points of a plane), `th3 q = q^3 + q^2 + q + 1` (points of a solid),
the residue predicate (R2) at q = 7, and the parameter sets of Section 5.
-/

namespace PaperCLN7

/-- `th2 q = q ^ 2 + q + 1`, the number of points of a plane. -/
def th2 (q : ℤ) : ℤ := q ^ 2 + q + 1

/-- `th3 q = q ^ 3 + q ^ 2 + q + 1`, the number of points of a solid. -/
def th3 (q : ℤ) : ℤ := q ^ 3 + q ^ 2 + q + 1

/-- The residues `m mod 8` allowed for a parameter `x` by the modular equality (R2) at `q = 7`,
namely `C(x,2) + m(m - x) ≡ 0 (mod 8)`, where `C(x,2) = x(x-1)/2` is computed before reduction. -/
def res7 (x : ℕ) : Finset ℕ :=
  (Finset.range 8).filter
    (fun m => ((x : ℤ) * ((x : ℤ) - 1) / 2 + (m : ℤ) * ((m : ℤ) - (x : ℤ))) % 8 = 0)

/-- The same predicate with `x ^ 2` in place of `C(x,2)`, used only to record the misprint. -/
def res7sq (x : ℕ) : Finset ℕ :=
  (Finset.range 8).filter
    (fun m => ((x : ℤ) * (x : ℤ) + (m : ℤ) * ((m : ℤ) - (x : ℤ))) % 8 = 0)

/-- The parameters whose rows appear in Table 1 of the paper. -/
def table1xs : Finset ℕ := {0, 1, 2, 18, 21, 24, 25, 26, 29, 32, 48, 49, 50}

/-- The non-trivial parameters left by (R3) for PG(3,7). -/
def feasible7 : Finset ℕ := {18, 21, 24, 25, 26, 29, 32}

/-- The set `X_r` of Section 5: the feasible parameters whose residue set contains `r`, together
with the trivial parameters of residue `0` (`∅` and the complement of a plane class) and `1`
(a plane class and the full class). -/
def Xr (r : ℕ) : Finset ℕ :=
  (feasible7.filter (fun x => r ∈ res7 x)) ∪
    (if r = 0 then ({0, 49} : Finset ℕ) else ∅) ∪
    (if r = 1 then ({1, 50} : Finset ℕ) else ∅)

end PaperCLN7
