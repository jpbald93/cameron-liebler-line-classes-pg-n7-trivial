# Cameron–Liebler line classes of PG(n, 7), n ≥ 4, are trivial

Lean 4 / Mathlib development, verification record and prior-art search accompanying the paper
`papercln7.pdf` (LaTeX source `papercln7.tex`, markdown source `PAPER.md`).

**v1.0.0 (2026-12-04).** The paper proves that every Cameron–Liebler line class of PG(n, 7) with n ≥ 4 is
trivial, so every Boolean degree one function on the Grassmann graph J₇(n, k) with n ≥ 5 and 2 ≤ k ≤ n−2 is
trivial. The proof combines a known residue property in PG(4, q) with a new observation: if the restrictions
of the class to the solids of PG(4, q) take at most two parameters, then the point weights take at most two
values, so the class is the secant set of a two-intersection set, and Tallini Scafati's theorem makes it
trivial unless q is an odd square. At q = 7 the residue condition and the known non-existence results for
PG(3, 7) leave at most two parameters in every case.

What is formalised in Lean is the algebraic and arithmetic core, not the geometry: the moment-to-quadratic
identity, the θ identity and the −q⁴(q+1) leading coefficient of Lemma 4.1, the full q = 7 polynomial,
Theorem B's divisibility step, Theorem C's "a nonzero quadratic has at most two roots", and the q = 7
arithmetic — Table 1's thirteen rows, the admissible list (R3) and the eight residue classes X_r, together
with a record that the printed x² form would give 8, 12, 16, 20, 24. The tree is 206 lines in five modules:
7 definitions and 11 theorems, none private, with no `sorry`, `admit` or `native_decide` and only the three
standard axioms. **No geometric theorem is formalised in full**: there is no projective space, line or line
class in the tree, and `STATEMENT_SHEET.md` marks Theorems A and Corollary 1.1 "none", Theorem B,
Lemma 4.1 and Theorem C "narrower" with the exact step carried, and three arithmetic statements (Table 1,
(R3), the residue classes X_r) "full".

## Layout

| path | what it is |
|---|---|
| `PaperCLN7/` | the development: `Basic`, `Moments`, `Residue`, `Quadratic`, `Table` — 206 lines, 7 definitions, 11 theorems |
| `PaperCLN7.lean` | the default build target |
| `checks/Axioms.lean` | the axiom print for all 11 theorems |
| `gate.sh` | builds, prints the axioms, requires standard axioms only, and rejects `sorry`/`admit`/`native_decide` |
| `checks/tamper.py`, `checks/tamper.log` | the planted-defect suite (T1–T4 rejected, restored tree accepted) |
| `checks/run_layer13.py`, `checks/LAYER13_RAW.md` | the blind re-statement instrument and its raw output |
| `reviews/` | the raw reports: Astra, Opus (two passes), Argon, the fresh-model re-review, and the prompts |
| `PIN.md` | toolchain, Mathlib revision, job count, axiom line, pin |
| `REPORT_COMPLETION.md` | completion receipt with the SHA-256 of every Lean source file at the pin |
| `SCOUT.md` | the prior-art record, run before any Lean work |
| `GATE.md` | the frozen claim sheet and the prior-art verdict table |
| `STATEMENT_SHEET.md` | a formalisability verdict for every numbered statement |
| `LAYER13_COMPARISON.md` | the blind re-statement and its comparison with the tree |
| `REVIEW_TRIAGE.md` | every finding of the three review rounds, with its disposition |
| `CHANGE_LOG.md` | what changed from the author's revised draft |
| `VERIFICATION.md` | the full verification record: every gate, its command and its observed output |
| `PAPER.md`, `papercln7.tex`, `papercln7.pdf` | the paper's source and typeset form |
| `build_papercln7.py` | the build of record: `PAPER.md` → `papercln7.tex` → `xelatex` twice |

## Build and check

Requires [elan](https://github.com/leanprover/elan) with `leanprover/lean4:v4.33.1` and a Mathlib checkout
at `0df444a360` (see `PIN.md`).

```
lake exe cache get && lake build
./gate.sh
```

On the build host the Mathlib oleans were reused from a prebuilt checkout at the same pin (the machine had
no room for a second copy); `build.sh` records that route. A cold build with the cache is the two commands
above.

## Status

Final paper, tag `v1.0.0`. The Lean pin cited in the paper is `e443f12`; the later commits of this repository
add the paper, the records and the review reports and do not change any Lean file listed in
`REPORT_COMPLETION.md`. The paper is licensed CC BY 4.0; the Lean code is licensed under the Apache License
2.0.
