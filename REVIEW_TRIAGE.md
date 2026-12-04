# REVIEW TRIAGE — Paper CLN7

Three independent reviews (Astra, Opus, and — in round 3, after the hand-back — Argon), then a triage of
every finding with a disposition, the fixes applied to `PAPER.md`, and a re-review (Astra with its own
report, plus a fresh model with no sight of round 1). Neon was requested and returned no text; see "Model
availability". The raw reports are `reviews/REVIEW_*_raw.md`.

## Round 1

### Astra — 6 findings, no blockers

| id | finding | severity | disposition |
|---|---|---|---|
| A1 | "Differences and unions of classes are classes" is false without qualifications — the union of two distinct point-stars is not a class | MINOR | **fixed.** §2.3 now says *nested* differences and *disjoint* unions, and states the union parameter |
| A2 | The converse (Remark 4.2) proves the secants form a class but not that they satisfy the **two-solid-parameter** hypothesis, which is what the "exception cannot be removed" claim needs | MINOR | **fixed.** Remark 4.2 now carries the missing identity: summing `(|ℓ∩A|−m)(|ℓ∩A|−n) = 0` over the lines of a solid gives `u(u−1) − (m+n−1)θ₂u + mn(q²+1)θ₂ = 0`, so `u` takes at most two values and `x_T` is affine in `u` |
| A3 | Remark 5.1 confuses *allowed* with *realized* residues; "all six are needed" is justified only for the candidate-list argument | MINOR | **fixed.** "its residues would be" → "the residues allowed by (R2) would be", and the claim is scoped to the residue count |
| A4 | End of Corollary 1.1 mixes the two senses of `n` (vector vs projective dimension) | NIT | **fixed.** The proof now uses `N = a′+b′+1` for the vector dimension and states `N ≥ 6` is `n ≥ 5` |
| A5 | §6's q = 9 reduction does not follow by substituting q = 9 in (R5); it needs complementation and an argument that the two counts do not collapse on a solid | MINOR | **fixed.** §6 now says the reduction uses (R5) up to complementation, and a set of type (5,8) is the complement of one of type (2,5) |
| A6 | "The only computational input is (R3)" is true of the q = 7 deduction, not of the whole paper (the q = 9 aside uses Marshall) | MINOR | **fixed.** The verification section scopes the sentence and lists what was not re-run |

Astra's own checks confirm: the rank argument and the point-weight identities, identity (3) and the
coprimality step, the two moments in (4) with no missing factor 2, the leading coefficient and every printed
coefficient of the q = 7 polynomial including the cancellation of `Cc`, the level-set argument, Table 1,
Table 2, Proposition 6.1 (including that `F_q` need not be closed under complementation), and the
propagation from `J_7(3;2)` and `J_7(2;3)`. Verdict: **no blocker**.

### F1 — the misprint in (R2) (found in the pipeline, not by a reviewer)

| id | finding | severity | disposition |
|---|---|---|---|
| F1 | (R2) is printed as `x² + m(m−x) ≡ 0 (mod q+1)`. The equality that Table 1, (R3), Remark 5.1 and Proposition 6.1 use is `C(x,2) + m(m−x) ≡ 0 (mod q+1)`. With `x²` the statement is false for the plane class: `x = 1`, `m = 1` gives `1 ≢ 0 (mod 8)`, and the admissible list becomes `0,4,8,…,48` instead of (R3) | **MAJOR** | **fixed** in §2.3, Table 1 stands, and the wrong form is recorded as a Lean theorem (`x_sq_version`, `x_sq_fails_for_plane_class`) and in `CHANGE_LOG.md` |

How it was found and confirmed, three ways: (i) substituting `x²` into the congruence for `q = 7` gives
`{0,4,8,12,…}`, which contradicts (R3) and Table 1; (ii) Ihringer's survey states the equality as
`C(x,2) + ℓ(ℓ−x) ≡ 0 (mod q+1)` (Theorem 5.3(3)); (iii) the draft's own `supplement/identities.py`
computes with `x*(x-1)//2`. The Bruen–Drudge class at `x = 25` is a fourth check: its plane counts
`21, 29, 53` all give `0` under the binomial form and `5` under the printed one, and the paper's Remark 5.2
records the residue `5`. Astra's report used the binomial form without remarking on the discrepancy; this is
exactly the kind of slip a reviewer re-deriving the arithmetic silently repairs.

### Nebulous point found while checking (kept as a note, no change)

| id | note | disposition |
|---|---|---|
| N1 | The abstract and §1 say the theorem depends on Gavrilyuk–Matkin's exclusions; §7 of the original said "the only computational input is (R3)". These agree once (R3) is read as including the exclusions, which is how the paper defines it | no change beyond the §8 scoping of A6 |

## Round 2 (re-review)

### Astra, round 2 — its own report on the revised text

Astra was given the revised passages (the changed text only, not the whole paper) and asked whether each of its seven
findings was answered. Its answer: the class-operation sentence (A1) and the extended Remark 4.2 (A2) are "correct and
sufficient"; the residue wording (A3), Corollary 1.1's notation (A4), the q = 9 complementation (A5) and the
verification scope (A6) are answered as described. On (R2) it said the corrected form is present and correct, with the
residue pairs for x = 18, 21, 24, 25, 26, 29, 32 confirmed as {1,5}, {6,7}, {2,6}, {4,5}, {3,7}, {2,3}, {0,4}; when the
first round-2 prompt omitted the (R2) statement itself, it correctly refused to certify it from the residue pairs alone,
and the statement was supplied in the second round. Verdict: **no blocker; no new error in the revised passages.**

### Fresh model, no sight of round 1

The intended fresh reviewer — a model of a different vendor with no sight of round 1 — could not be obtained: see
"Model availability" below. What was run instead is a full independent pass by Opus on the revised text, which is
recorded here in full because it found the one further error this pipeline fixed.

Its findings, and their dispositions:

| id | finding | disposition |
|---|---|---|
| O1 | (R2) as printed is false; must be C(x,2) + m(m−x) | **agrees with F1**; already fixed in the version it read, and it re-derived the admissible list |
| O2 | The intermediate line of Lemma 4.1's coefficient computation drops a factor q² in two of the three terms (`2(q+1)θ₂²` and `(q+1)²θ₃` should be `2q²(q+1)θ₂²` and `q²(q+1)²θ₃`) | **MAJOR, accepted and fixed.** The final value −q⁴(q+1) and the q = 7 polynomial were right, and the Lean `lead_coeff` proves the correct identity, but the displayed derivation did not add up as printed. Corrected in §4.2; `CHANGE_LOG.md` item 15 |
| O3 | The pair {a,b} must be stated independent of P | **accepted, one clause added** ("the pair is fixed by hypothesis") |
| O4 | The r = 0 and r = 1 cases were not in the excerpt it saw | supplied in the next pass; no finding |
| O5 | Table 1's row "0, 32, 48" is wrong because 48 is not a feasible parameter | **rejected.** The complement parameter is q²+1−x = 50−x, so 2's complement is 48; 48 is feasible and its residue 0 is correct. The reviewer used 50−2 = 48 correctly in one place and then treated 48 as a typo for 50 |
| O6 | Rows 21 and 29 are not complementary in their residues | **rejected.** Complementation sends residue r to 1−r (Lemma 2.2), not to −r. Row 21 = {6,7} maps to {3,2} = row 29 |
| O7 | In the r = 1 case, subtracting line(π) from an 18-class gives 18 − 57 < 0 | **rejected.** line(π) has *parameter* 1 (it is 57 = 1·θ₂ lines); parameters subtract, so 18 − 1 = 17. The reviewer subtracted the line count |
| O8 | The r = 0 case adds 57 lines to a 32-class, exceeding 50 | **rejected**, same confusion: the added set has parameter 1, so 32 + 1 = 33 |
| O9 | Theorem C does not cover the case \|X\| = 1 | **rejected.** "At most two values" includes one |

## Residual disagreements

Two disagreements are kept as they stand rather than smoothed away.

1. **Whether (R2) as printed was caught by a reviewer.** Astra's round-1 report says "(R2) as printed gives Table 1"
   and then uses the binomial form; Opus (round 2) and the pipeline's own arithmetic both say the printed form is false.
   The paper follows the arithmetic: the printed form is corrected, and the disagreement is recorded here because a
   reader comparing the old draft with the new one will see a statement changed without a reviewer having demanded it.
2. **The status of Prop 6.1's sufficiency for q = 3.** Astra verified that the criterion applies and that the required
   difference at q = 4 is 6; for q = 3 it notes that x = 5 has residues {2,3} and the criterion needs |X_r| ≤ 2 for
   r ∉ {0,1}, which holds. No disagreement remains, but the check is arithmetic, not formal.

## Round 3 — Argon (`gemini-4-argon`), on draft v1.1

A third independent model review, asked for by the author after the hand-back. It read the whole paper and was told
which two defects had already been fixed, so that it reported only what was still wrong. Verdict: **mathematical
proofs complete and correct**; 0 BLOCKER, 1 MAJOR, 4 NIT. It also independently recomputed (R2) over all
`x ∈ [0,50]` at q = 7 against Table 1, (R3), Remark 5.1, the X_r table and Table 2, and re-expanded Lemma 4.1's
polynomial both symbolically (leading coefficient −q⁴(q+1)) and at q = 7 — both confirmed, which is an independent
confirmation of the F1 and O2 fixes.

| id | finding | severity | disposition |
|---|---|---|---|
| G1 | §5, proof of Corollary 1.1: `with N = a′+b′+1 the vector dimension, N ≥ 6 is n ≥ 5` adds a spurious `+1` — with `J_q(a;b) = J_q(a+b,b)` the vector dimension is `a′+b′`, so the `n = 5` case is disconnected | **MAJOR** | **applied.** Now reads "Corollary 1.1 with n = a′+b′ and k = b′; the case k = 2 is Theorem A, whose projective dimension n−1 ≥ 4." This corrects the earlier A4 wording, which had introduced the off-by-one |
| G2 | §8's hand-check row says "**not yet performed**" while the Acknowledgements (restored in v1.1) claims the author checked the statements — a direct contradiction | MINOR | **applied.** The author confirmed the check; §8 now records it as done (2026-12-04), and the Acknowledgements clause is true |
| G3 | Remark 4.2 cites "of the form (1)" but the defining identity is unnumbered, the numbering starting at (2) | NIT | **applied.** `\tag{1}` added to the defining identity; (1)–(4) now all present |
| G4 | Remark 5.1 says "The argument below", but the n = 4 proof it refers to precedes the remark | NIT | **applied.** "below" → "above" |
| G5 | Bibliography is a bullet list while the text cites `[1]`–`[25]` | NIT | **not applied.** The house format requires a bullet per reference; the entries are alphabetical and the citation numbers follow that order exactly, so every `[n]` resolves to the n-th bullet |

G1 is the one substantive finding of this round, and it is a genuine correction: the sentence was introduced by the
round-1 A4 fix and carried the same vector/projective confusion it was meant to remove, one dimension further on.

## Model availability (the reason the review is not three-for-three)

Three reviews were requested in round 1: Astra, Neon, Opus. Astra's is complete. Opus's is complete, in two passes (§2–4 and §5–6),
because the proxy rejects prompts above roughly 12k characters; the two passes are merged in `REVIEW_OPUS_A.md` and
`REVIEW_OPUS_B.md`. **Neon returned no text at all**: with `thinkingBudget` 2000–16000 and `maxOutputTokens` 4000–20000,
every call ended with `finishReason: MAX_TOKENS` and a completion token count equal to the cap, i.e. it spent the whole
budget on reasoning and emitted nothing. Twelve calls were made across the day. `claude-opus-5` behaves the same way
(3000–8000 completion tokens, all reasoning, empty content); `claude-opus-4-5` works and is what "Opus" means in this
record. `deep-seek-v4-pro` and `kimi-k3` returned empty for every long prompt.

Consequence for the round-1 delivery: the paper had two independent model reviews, not three, and the fresh-model
re-review was a second Opus pass rather than a different vendor. **Round 3 closes the gap**: Argon
(`gemini-4-argon`, a different vendor from both) reviewed the revised text in full, so the final paper carries three
independent model reviews. `VERIFICATION.md` §10 records the hand check; the hand-back says both things.
