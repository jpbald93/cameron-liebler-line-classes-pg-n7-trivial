# CHANGE LOG — Paper CLN7

Changes from the author's revised draft (`incoming/cln7-paper-revised.pdf`, 8 pp, 4 December 2026, with
`incoming/cln7-revised.zip`) to the house-format build `Paper CLN7 draft v1.0.pdf`.

## Mathematical and editorial corrections

1. **(R2) corrected.** The draft printed `x² + m(m−x) ≡ 0 (mod q+1)`. The equality is
   `C(x,2) + m(m−x) ≡ 0 (mod q+1)`. With `x²` the statement fails for the plane class (`x = 1`, `m = 1`,
   `1 ≢ 0 mod 8`) and Table 1, (R3), Remark 5.1 and Proposition 6.1 do not follow. Ihringer's survey states
   it with the binomial coefficient (Thm 5.3(3)), and the draft's own `identities.py` computes it that way.
   Corrected in §2.3; the wrong form is recorded in Lean (`x_sq_version`, `x_sq_fails_for_plane_class`).
2. **§2.3, elementary facts.** "Differences and unions of classes are classes" now says *nested* differences
   and *disjoint* unions, with the union parameter stated. (Astra A1)
3. **Remark 4.2 extended.** The converse now carries the identity that shows a two-intersection set has at
   most two solid parameters — which is what the "the exception cannot be removed" statement needs. (Astra A2)
4. **Remark 5.1 reworded.** "its residues would be" → "the residues allowed by (R2) would be", and "all six
   are needed" scoped to the candidate-list argument. (Astra A3)
5. **Corollary 1.1 bookkeeping.** The proof now uses `n = a′+b′` for the vector-space dimension and `k = b′`
   and states that the `k = 2` case is Theorem A with projective dimension `n−1 ≥ 4`. (Astra A4; the earlier
   `N = a′+b′+1` wording carried the off-by-one further and is corrected per Argon G1.)
6. **§6, q = 9.** The reduction to type (2,5) is made up to complementation, with the reason. (Astra A5)
7. **§8 scope.** "The only computational input is (R3)" scoped to the q = 7 deduction; the q = 9 aside uses
   Marshall, and the section lists what was not re-run. (Astra A6)

## House format (afm-paper-format)

8. Title block, the numbered spine (Abstract, 1–10), British spelling, Unicode/LaTeX mathematics in running
   text, pipe tables, house reference style, and the frozen pandoc/xelatex build
   (`SOURCE_DATE_EPOCH` fixed; DejaVu Serif 10 pt; 2.2 cm margins).
9. New §1.2 and §1.3: what is formalised and what is not; §7 "What the Lean tree checks"; §8 Verification;
   §9 Prior art and what is new; §10 Limits.
10. The two tables are rebuilt as pipe tables from the draft's floats; the eight-row residue table and the
    three-row Table 2 are unchanged in content.
11. **AI paragraph.** The house paragraph is used with the hand-check clause removed, because the author has
    not yet checked this rebuilt draft's numbered statements by hand. The clause is restored — and the
    format checker then passes §7 — when the author confirms he has done so. (Recorded as the one deliberate
    `check_paper_format.py` failure: see `VERIFICATION.md`.)

## New material

12. **Lean tree** (`lean/`, pin `e443f12`): 5 modules, 11 theorems, 7 definitions, 8712 jobs, three standard
    axioms, no `sorry`/`admit`/`native_decide`. It carries the Lemma 4.1 algebra, Theorem B's divisibility
    step, Theorem C's quadratic step and the q = 7 tables; it does not carry the geometry.
13. **Verification battery** (`VERIFICATION.md`): build, tamper (4 planted defects, all rejected),
    hypothesis ablation, contradiction probe, anchors, prose-versus-code, supplement re-runs, layer 13.
14. **Prior-art record** (`SCOUT.md`, `GATE.md`): arXiv, zbMATH, Zenodo, Hexagon, GitHub, atlas-lean, at the
    dates and counts recorded there.

## Revision v1.1 (same day, after the hand-back)

15. **Lemma 4.1's displayed coefficient line.** The printed intermediate dropped a factor q² in two of its
    three terms (`2(q+1)θ₂²` and `(q+1)²θ₃` for `2q²(q+1)θ₂²` and `q²(q+1)²θ₃`). The final value −q⁴(q+1) and
    the q = 7 polynomial were right; the derivation is now printed correctly. (Opus O2, confirmed by Argon)
16. **Acknowledgements.** The author confirmed on 4 December 2026 that he has checked every numbered statement
    against its informal counterpart by hand; the house paragraph's hand-check sentence is restored verbatim
    and §8 records the check. `check_paper_format.py` is now clean.
17. **Bibliography and tag fixes** from the third review: `\tag{1}` added to the defining point-weight identity
    (so the "(1)" reference resolves and numbering runs (1)–(4)), and Remark 5.1's "argument below" corrected
    to "argument above". (Argon G3, G4)
18. **Third independent review recorded** (`gemini-4-argon`, round 3 in `REVIEW_TRIAGE.md`); it independently
    re-computed (R2) and Lemma 4.1 and found only G1 above. (Argon G1)

## Not changed

The mathematics of Theorems A, B and C, of Corollary 1.1, of Proposition 6.1, of Lemmas 2.1, 2.2 and 4.1 and
of Remarks 5.1, 5.2 and 6.2 — apart from the (R2) correction, which changes a printed hypothesis, not an
argument: every use of (R2) in the draft already had the binomial form. No table entry, no count and no
citation changed except as listed above.

## Revision v1.2 (same day, typesetting only)

19. **Rebuilt in the LaTeX look of the papers before it.** The house format allows the Paper L/M variant —
    Latin Modern 11 pt, 1 in margins, a title page with the author block, ORCID and date, the licence in a
    title-page footnote — and that is the look of Papers B and C. `build_papercln7.py` reproduces it from
    `PAPER.md` (adapted from `AFM/PaperCS/build_paperc.py`), and the PDF is now 11 pp on letter paper.
    No statement, number, table, count or citation changed. The source edits are typographical only: three
    `\quad` spacings in the §6 display of `X_r` became `\;` (the line overflowed the 11 pt measure by 9.6 pt),
    and the two Tallini Scafati entries set `S_{r,q}` in math so the subscript prints. The references now
    start on their own page.

## Final version (2026-12-04)

20. **Approved as final.** The title block now reads `Final version, 2026-12-04` with the Lean pin and the
    repository URL; the paper text is unchanged from v1.2. The PDF is `Paper CLN7.pdf` (11 pp) and the
    repository is https://github.com/jpbald93/cameron-liebler-line-classes-pg-n7-trivial.
