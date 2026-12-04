# STATEMENT SHEET — Paper CLN7

Every numbered statement of the paper, against what the Lean tree at `lean/` (pin `e443f12`) actually
carries. "Full" means the tree states and proves the statement itself; "narrower" means it proves a named
part of it and the paper says which part is prose; "none" means the tree carries nothing of it.

The tree has **no definition of a projective space, a line, a line class, a point weight or a solid**. Every
geometric hypothesis in the paper is therefore prose, and no theorem below that depends on one can be "full".

| # | statement | verdict | what the tree carries |
|---|---|---|---|
| — | Theorem A: every CL line class of PG(n,7), n ≥ 4, is trivial | **none** | nothing geometric. The tree proves the algebra used in its proof (Lemma 4.1 and Theorem C's step) and the q = 7 tables, not the theorem |
| — | Corollary 1.1: every Boolean degree one function on J₇(n,k), n ≥ 5, 2 ≤ k ≤ n−2, is trivial | **none** | nothing; it rests on Theorem A and on Filmus's propagation, both prose |
| — | Theorem B: in PG(4,q) all planes carry the same number of class lines mod q+1 | **narrower** | `residue_step` (`PaperCLN7/Residue.lean:14`): if `(q+1) ∣ q(m−m′)` then `(q+1) ∣ (m−m′)`. The derivation of identity (3) from the point weights is prose |
| — | Lemma 4.1: Q_{a,b} is a quadratic in c with leading coefficient −q⁴(q+1), coefficients depending only on q,a,b,C | **narrower** | `sum_quadratic` turns the two moments into the quadratic; `theta_identity` proves `(q+1)θ₃ − θ₂² = −q²`; `lead_coeff` proves the coefficient is `q²(q+1)((q+1)θ₃ − θ₂²) = −q⁴(q+1)`; `Q7_expansion` proves the printed q = 7 polynomial. The moment identities (4) themselves are hypotheses, not derived |
| — | Theorem C: two solid parameters force at most two point weights; hence trivial unless q is an odd square and the class is a secant set of a set of type (m, m+√q) | **narrower** | `quadratic_no_three_roots` (`PaperCLN7/Quadratic.lean:14`): a nonzero quadratic over ℤ has no three distinct roots. The passage from two solid parameters to the quadratic vanishing at every weight, the level-set argument, and the appeal to Tallini Scafati (R5) are prose |
| — | Remark 4.2: the n-secants of a set of type (m,n) form a CL class | **none** | prose only; the converse identity added in this revision is a hand calculation |
| — | Lemma 2.1: restriction to a subspace is a class with weights c|_U; the three counts | **none** | prose only |
| — | Lemma 2.2: residues of the trivial classes in PG(3,q) | **none** | prose only |
| — | (R1) Cameron–Liebler/Penttila; (R2) Gavrilyuk–Metsch; (R3) Metsch + Gavrilyuk–Matkin; (R4) Drudge; (R5) Tallini Scafati | **none** | cited results. (R3) has a computer-assisted part that the paper does not re-run |
| — | Proposition 6.1 | **none** | prose only |
| — | Remark 5.1 (the six exclusions are needed) | **none** in the tree; the residue lists it quotes are in the tree | `table1_row` and `x_sq_version` cover the arithmetic; the non-existence claims are cited |
| — | Remark 5.2 (Bruen–Drudge plane counts) | **none** | the supplement's `bd_plane_counts.py` computes them; it was not re-run here (no OR-Tools) |
| — | Remark 6.2 (q = 3, q = 4 reproved) | **none** | the residue sets for q = 3, 4 are recomputed by `identities.py`; nothing in Lean |
| — | Table 1 (residues per parameter at q = 7) | **full** (arithmetic) | `table1_row` (`PaperCLN7/Table.lean:15`), all thirteen rows, by `decide` |
| — | (R3) list at q = 7 (the admissible parameters 8..25) | **full** (arithmetic) | `admissible_7` (`PaperCLN7/Table.lean:24`) |
| — | The residue classes X_r of §5 | **full** (arithmetic) | `residue_classes_7` (`PaperCLN7/Table.lean:31`), all eight rows |
| — | Table 2 (parameters left at q = 8, 9, 11) | **none** | recomputed by `identities.py`, not formalised |

## The one number that matters

Of the four numbered results the abstract advertises — Theorem A, Corollary 1.1, Theorem B, Theorem C — the
tree carries **no part of A or Corollary 1.1**, a named arithmetic step of B, and a named algebraic step of C.
The paper says this in §1.2, §7 and §10, and the hand-back repeats it.

## Declaration count at the pin

```
$ grep -rn "^theorem" PaperCLN7/*.lean | wc -l
11
$ grep -rn "^def" PaperCLN7/*.lean | wc -l
7
```

No private declarations. Every theorem's axioms are listed in `VERIFICATION.md`; all are the three standard
axioms.
