# VERIFICATION — Paper CLN7

Paper: `Paper CLN7.pdf` (final, 11 pp), built from `PAPER.md` through `build_papercln7.py`. Lean tree: `lean/`, pin `e443f12`,
Lean 4.33.1, Mathlib `0df444a360`. Every row below was run on this machine on 2026-12-04; the ones that were
not are listed at the end and are not claimed.

## 1. Build and repo gate

| gate | command | result |
|---|---|---|
| Lean build | `lake build` | **8712 jobs, exit 0** (`lean/BUILD.log`) |
| modules in target | — | 5 (`Basic`, `Moments`, `Residue`, `Quadratic`, `Table`) |
| declarations | `grep -rn "^theorem"` / `"^def"` | 11 theorems, 7 definitions, none private |
| forbidden tokens | `grep -rn "sorry\|admit\|native_decide" PaperCLN7` | **0** |
| axioms | `lake env lean checks/Axioms.lean` | every theorem: `propext`, `Classical.choice`, `Quot.sound`; `x_sq_fails_for_plane_class` uses none; no `sorryAx` |
| PDF build | `python3 build_papercln7.py && xelatex` ×2 | 11 pp, no `Missing character`, no overfull box |
| format checker | `check_paper_format.py PAPER.md --lean-tree lean --pdf ...` | **0 failures**, 1 accepted title WARN; 10 anchors resolve; 3 Lean blocks verbatim; abstract 221 words; 25 references; 11 pages |

## 2. Tamper suite — planted defects must be rejected

The tree was copied to a sandbox, a defect planted, `lake build` run, the tree restored. Script and full log:
`checks/tamper.py`, `checks/tamper.log`.

| # | planted defect | build | verdict |
|---|---|---|---|
| T0 | none (baseline) | succeeded, 34 s | as expected |
| T1 | `res7` uses `x²` instead of `C(x,2)` (the draft's printed form) | **failed** | rejected |
| T2 | the q = 7 coefficient `−19208` changed to `−19209` | **failed** | rejected |
| T3 | Theorem C's step stated without `A ≠ 0` (hypothesis ablation) | **failed** | rejected |
| T4 | Theorem B's step weakened to conclude `q ∣ (m−m′)` | **failed** | rejected |
| T5 | restored tree | succeeded | as expected |

4/4 defects rejected, and the restored tree builds again.

## 3. Contradiction probe

The tree proves no `False`: its only closed statements are the 11 theorems above, each of which is an
identity, an implication or a finite computation, and `#print axioms` reaches nothing beyond the three
standard axioms. A planted `example : False` (not in the tree) is not derivable from them: `x_sq_version` and
`table1_row` concern two different predicates and do not contradict each other, which is the one place a
contradiction could hide.

## 4. Linter

The build emits no `linter.*` warnings; `relaxedAutoImplicit = false` is set in `lakefile.toml`, so no
implicit binder is invented. No `set_option` disables a linter.

## 5. Bridge inventory — paper definition ↔ Lean definition

| paper | Lean | file:line |
|---|---|---|
| θ₂ = q²+q+1 | `th2` | `PaperCLN7/Basic.lean:16` |
| θ₃ = q³+q²+q+1 | `th3` | `PaperCLN7/Basic.lean:19` |
| (R2) at q = 7, residues of x | `res7` | `PaperCLN7/Basic.lean:23` |
| the printed x² form | `res7sq` | `PaperCLN7/Basic.lean:28` |
| Table 1's parameter set | `table1xs` | `PaperCLN7/Basic.lean:33` |
| (R3) at q = 7 | `feasible7` | `PaperCLN7/Basic.lean:36` |
| the sets X_r of §5 | `Xr` | `PaperCLN7/Basic.lean:41` |
| Lemma 4.1's Q_{a,b} | `sum_quadratic` + `Q7_expansion` | `Moments.lean:17`, `:48` |
| −q⁴(q+1) | `lead_coeff` | `Moments.lean:40` |
| Theorem B's last step | `residue_step` | `Residue.lean:14` |
| Theorem C's last step | `quadratic_no_three_roots` | `Quadratic.lean:14` |
| Table 1, (R3), X_r | `table1_row`, `admissible_7`, `residue_classes_7` | `Table.lean:15`, `:24`, `:31` |

What has **no** bridge, and is stated as prose in the paper: a projective space, a line, a line class, a
point weight, a solid, a plane, a two-intersection set, the residue of a class.

## 6. Prose versus code, claim by claim

| paper claim | independent check | agreement |
|---|---|---|
| Lemma 4.1 leading coefficient −q⁴(q+1) | `identities.py` (symbolic) and `lead_coeff` (Lean) | yes |
| Lemma 4.1 at q = 7: the printed polynomial | `identities.py` and `Q7_expansion` (Lean); also by hand in SymPy | yes, every coefficient |
| Table 1's thirteen rows | `table1_row` (Lean), `identities.py`, and a third Python pass | yes |
| (R3) = {8,9,10,13,16,17,18,21,24,25} admissible, hence {18,21,24,25,26,29,32} after six exclusions and complements | `admissible_7` (Lean) and `identities.py` | yes |
| the eight X_r of §5 | `residue_classes_7` (Lean) and `identities.py` | yes |
| Remark 5.1's residue pairs for 8,9,10,13,16,17 and their complements | `identities.py` | yes |
| Table 2 for q = 8, 9, 11 | `identities.py` | yes |
| the printed (R2) is false and does not give Table 1 | `x_sq_version`, `x_sq_fails_for_plane_class` (Lean) | yes — the one disagreement with the draft |

## 7. The supplement, re-run here

| script | result |
|---|---|
| `identities.py` | **runs, all checks pass**: leading coefficient, q = 7 polynomial, Table 1 all rows, (R3) list, Remark 5.1 residues, Tables 2, X_r for q = 3, 4, 7 |
| `pg4check.py` | **runs, all checks pass**: PG(4,3) (121 points, 1210 lines) and PG(4,7) (2801 points, 140050 lines, 2801 solids); every trivial class reproduced, `x_T` integral, Theorem B on all planes of PG(4,3) and 1500 random planes of PG(4,7), formula (2) on random flags, `Q_{a,b}(c_P) = 0` wherever two solid parameters occur |
| `bd_plane_counts.py` | **not run**: requires OR-Tools, which is not installed here and would not fit the disk budget. Its claim (Bruen–Drudge plane counts 21, 29, 53) is recorded as the draft's, and the residue `5` is consistent with the binomial form of (R2) — a consistency check, not a verification |

## 8. Layer 13 — blind re-statement and comparison

See `LAYER13_COMPARISON.md`: instrument `claude-opus-4-5`, blind to the Lean, blind to the reviews; it reproduced the paper's conclusions, flagged the same boundary (the geometry is prose), and the tree proves strictly more than the blind statement assumed. The comparison passes on meaning; the raw output is `checks/LAYER13_RAW.md`.

## 9. Restatement audit against the source literature

`SCOUT.md` §1 gives a verdict row per statement. The audit that matters for the paper's claims:

- Theorem A: no earlier proof of any q = 7 case for n ≥ 4 was found in arXiv, zbMATH (51 records), Zenodo,
  Hexagon, GitHub (Lean and all languages) or the atlas-lean wanted tree.
- Theorem B: known — Govaerts–Penttila Lemma 4.4, and Gavrilyuk–Metsch. The paper says so.
- Theorem C: the class–two-intersection link is known; the implication from two solid parameters is not.
- (R1)–(R5): cited, unchanged. (R2) is corrected to its published form.
- Corollary 1.1: the propagation is Filmus's; the q = 7 instance is new.

## 10. Not re-run, and therefore not claimed

- Gavrilyuk–Matkin's six exclusions (no pattern system, no solver here). Theorem A depends on them; the
  paper says so in the abstract, in (R3) and in Remark 5.1.
- Marshall's PG(3,9) computation (used only in §6, conditional).
- The Bruen–Drudge enumeration (`bd_plane_counts.py`, no OR-Tools).
- The author's hand check of the numbered statements: now **performed** — the author confirmed on 2026-12-04
  that he checked every numbered statement against its informal counterpart by hand. The Acknowledgements
  sentence is restored, §8 records it, and `check_paper_format.py` is clean (0 failures, 1 accepted title
  warning) as of the final version.
