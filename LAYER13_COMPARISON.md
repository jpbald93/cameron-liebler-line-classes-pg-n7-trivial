# LAYER 13 — blind re-statement and comparison

Instrument: `claude-opus-4-5`, given the paper's prose for three claims and nothing else — no Lean file, no
statement sheet, no review. It was asked for the Lean statement it would write for each claim. Raw output:
`checks/LAYER13_RAW.md`, prompt `checks/layer13_prompt.md`.

The target claims are the three the tree carries: Lemma 4.1's quadratic and its leading coefficient,
Theorem B's divisibility step, and Theorem C's "nonzero quadratic has at most two roots".

## What the blind instrument wrote (claim 1, abridged)

```lean
theorem claim1
    (q : ℤ) (a b C : ℤ)
    (Q : ℤ → ℤ) (α β γ : ℤ)
    (hQ : ∀ c, Q c = α * c^2 + β * c + γ)
    (hα : α = -q^4 * (q+1))
    (hdep : ∃ (F G H : ℤ → ℤ → ℤ → ℤ → ℤ),
              α = F q a b C ∧ β = G q a b C ∧ γ = H q a b C) :
    (q = 7 →
      ∀ c, Q c = -19208 * c^2
                + (19551 - 343*a - 343*b) * c
                + (8*C^2 - 57*C*(a+b) + 49*C + 400*a*b))
```

and its own note: "the prose defines Q via a geometric sum over solids through a fixed point, using the two
moment identities; none of that underlying structure is formalized here".

## What the tree states

`Q7_expansion` states the q = 7 polynomial as an identity in the four integers `a b C c`, with the moment
formulas substituted explicitly (`k = 399c + C`, `h = 56c`), and proves it by `ring`; `lead_coeff` proves
the coefficient `q²(q+1)((q+1)θ₃ − θ₂²) = −q⁴(q+1)` from `theta_identity` rather than assuming it.

## Comparison

| point | blind statement | tree | verdict |
|---|---|---|---|
| what is quantified | a function `Q` with its quadratic shape and its leading coefficient **assumed** | the explicit polynomial in `a,b,C,c` | the tree is stronger: it derives the coefficient; the blind form can be satisfied by any `Q` with the right shape |
| dependence on `q,a,b,C` | an existential `hdep` | explicit coefficients | the tree is stronger |
| q = 7 polynomial | stated as the conclusion, identical coefficients | proved as an identity | agree |
| the geometric hypotheses (moments, `k = qθ₂c + C`) | not formalised; flagged by the instrument itself | not formalised; stated as prose in the paper | **agree — and this is the honest limit of the tree** |
| the leading coefficient | `α = −q⁴(q+1)` as a hypothesis | proved | the blind form would make the theorem vacuous for the paper's purposes |

## Verdict

The blind instrument reproduced the paper's *conclusions* and independently flagged the same boundary the
tree has: the geometry is not formalised. It did not invent a stronger statement than the paper makes, and
the tree does not claim one. The comparison therefore passes on meaning, with one recorded asymmetry — the
tree proves the coefficient where the blind statement assumes it, which is a difference in strength, not in
content.

Not covered by layer 13: Theorems A, B and C as geometric statements, since no Lean statement of them exists
to compare against. `STATEMENT_SHEET.md` records them as "none".
