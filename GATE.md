---
paper: PaperCLN7
gate_version: 1
claims_frozen_at: 2026-12-04T16:55:00Z
prior_art_started_at: 2026-12-04T16:20:00Z
prior_art_finished_at: 2026-12-04T16:52:00Z
formalization_started_at: null
decision: GO
---

# GATE — PaperCLN7: prior-art gate before formalization

Timing: **pre-formalization**. The claim sheet below was frozen at `claims_frozen_at`; at that moment the
directory `lean/` contained only `lakefile.toml`, `lake-manifest.json` and `lean-toolchain` (a Mathlib
clone and no `.lean` file at all — the placeholder created during setup was deleted at 16:49Z, before this
freeze). Disclosure: the literature search (`SCOUT.md` §0) ran 16:20–16:50Z, i.e. **before** the freeze, so
the order search → freeze → gate verdicts is the one the skill asks for; what the gate adds after the freeze
is the per-declaration claim sheet, a verdict row for each claim, and the decision.

Scope note. The paper's headline results (Theorem A, Corollary 1.1, Theorem B, Theorem C, Proposition 6.1)
are geometric statements about classes of PG(n,q). **None of them will be stated in Lean**, and no gate row
is claimed for them; the statement sheet records them as "none" and says why. What the Lean tree carries is
the algebraic and arithmetic core: the moment-to-quadratic identity behind Lemma 4.1, the leading
coefficient, the q = 7 polynomial, the divisibility step inside Theorem B, the "a nonzero quadratic has at
most two roots" step inside Theorem C, and the q = 7 residue tables. Rows below are per declaration.

## Claim sheet (frozen at `claims_frozen_at`)

Standing notation in the Lean tree: `th2 q = q^2+q+1`, `th3 q = q^3+q^2+q+1`, `k = q*th2*c + C`,
`h = q*(q+1)*c`, all over `ℤ`.

| id | claim (with hypotheses) | lean name | relies on |
|---|---|---|---|
| F1 | For a finite index set and `x a b`, `Σ (x i − a)(x i − b) = Σ x² − (a+b) Σ x + card · a · b` — the step that turns the two moment identities into `Q_{a,b}` | `PaperCLN7.sum_quadratic` | `Finset` algebra |
| F2 | `(q+1)·θ3 − θ2² = −q²` for every `q ∈ ℤ` — the content of the leading-coefficient computation | `PaperCLN7.theta_identity` | `ring` |
| F3 | `q²(q+1)·((q+1)θ3 − θ2²) = −q⁴(q+1)` — Lemma 4.1's stated leading coefficient, from F2 | `PaperCLN7.lead_coeff` | F2 |
| F4 | **Lemma 4.1 at q = 7.** With `k = 399c + C`, `h = 56c`, `S2 − (a+b)S1 + 400ab` equals the printed polynomial `−19208c² + (19551 − 343(a+b))c + 8C² + (49 − 57(a+b))C + 400ab` | `PaperCLN7.Q7_expansion` | F1, `ring` |
| F5 | **Theorem B, arithmetic step.** If `(q+1) ∣ q·(m − m′)` then `(q+1) ∣ (m − m′)` (coprimality of consecutive integers) | `PaperCLN7.residue_step` | `IsCoprime` |
| F6 | **Theorem C, algebraic step.** A nonzero quadratic over `ℤ` has no three distinct roots, so the weights take at most two values | `PaperCLN7.quadratic_no_three_roots` | integral domain |
| F7 | **(R2) at q = 7, single parameter.** For each `x ∈ {0,1,2,18,21,24,25,26,29,32,48,49,50}` the set of `m ∈ {0,…,7}` with `C(x,2) + m(m−x) ≡ 0 (mod 8)` is exactly the row of Table 1 | `PaperCLN7.table1_row` | `decide` |
| F8 | **(R3) at q = 7.** The parameters `x ∈ [8,25]` admissible under (R2) are exactly `{8,9,10,13,16,17,18,21,24,25}` | `PaperCLN7.admissible_7` | F7's predicate, `decide` |
| F9 | **The residue classes of §5.** For each `r ∈ {0,…,7}`, the feasible parameters whose residue set contains `r` are the entries of the displayed table | `PaperCLN7.residue_classes_7` | F7, F8, `decide` |
| F10 | **(misprint check)** With `x²` in place of `C(x,2)` the q = 7 admissibility list becomes `{0,4,8,…,48}`, not (R3): the printed equality cannot be the one Table 1 uses | `PaperCLN7.x_sq_version` | `decide` |

Claims that are **not** Lean targets (recorded here so the sheet is complete, and as "none" in
`STATEMENT_SHEET.md`): Theorem A, Corollary 1.1, Theorem B's geometric content, Theorem C's geometric
content, the converse Remark 4.2, Proposition 6.1, Remarks 5.1, 5.2, 6.2, and the contents of Tables 1 and 2
beyond their arithmetic (F7–F9 cover the arithmetic).

## Prior-art verdicts (per declaration, after the freeze)

| id | verdict | evidence |
|---|---|---|
| F1 | `EXISTS-FULL` (as elementary algebra) | `ring`-level; Mathlib has finite-sum identities, this is a packaged instance |
| F2, F3 | `NONE-FOUND` as a stated identity; `EXISTS-FULL` as arithmetic | the identity `(q+1)(q³+q²+q+1) − (q²+q+1)² = −q²` is the paper's own line; no source states it as a lemma |
| F4 | `NONE-FOUND` | the q = 7 polynomial is the paper's; verified symbolically by `identities.py` and here |
| F5 | `EXISTS-FULL` (Euclid's lemma) | Mathlib `IsCoprime.dvd_of_dvd_mul_left`; the paper's use is an instance |
| F6 | `EXISTS-FULL` (roots of a polynomial) | Mathlib has `Polynomial.card_roots`; the four-line proof over ℤ is new only as packaging |
| F7, F8, F9 | arithmetic; `NONE-FOUND` as a table | recomputed by the supplement (`identities.py`) and independently in this pipeline; no published table |
| F10 | `NONE-FOUND` | this is the misprint check; the finding is recorded in `REVIEW_TRIAGE.md` F1 and `CHANGE_LOG.md` |

**Decision: GO.** The paper's new content (Theorem A for q = 7 and all n ≥ 4; Corollary 1.1; Theorem C's
forcing step) is not in the literature searched; the borrowed content is identified and cited by the paper
itself. The Lean tree may proceed on rows F1–F10 only, and the paper may not describe the tree as proving
Theorem A, B or C.

**Signature.** Claim sheet frozen 2026-12-04T16:55Z by Genspark; the first `.lean` file is written after this line.
