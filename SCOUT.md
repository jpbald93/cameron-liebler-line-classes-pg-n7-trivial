# SCOUT — Cameron–Liebler line classes of PG(n, 7), n ≥ 4, are trivial

**Date:** 2026-12-04 · **Paper:** `incoming/cln7-paper-revised.pdf` (8 pp, revised 4 December 2026), supplement
`incoming/cln7-revised.zip` · **Tools:** arXiv API (`export.arxiv.org`), zbMATH Open (web index, 51 records),
Zenodo API, hexagonmath.org search, GitHub code search (authenticated as `jpbald93`; `language:Lean` and all
languages), atlas-lean `WantedExt` full tree, Filmus arXiv:2606.23465 and his repo `YuvalFilmus/grassmann-degree-one`,
Ihringer's survey arXiv:2411.16288 (local PDF), Gavrilyuk–Matkin arXiv:1803.10442 (local PDF), Mathlib at pin
`0df444a360` (local clone, see §0 row 12) · **Classification:** see the verdict table ·
**Timing:** **before** any Lean file, any framing and any drafting in this pipeline. The paper is Josh's and
already written; this scout is the gate for what we may claim about it and for what the Lean tree and the
review must treat as borrowed.

## 0. Dated log (order the checks ran)

| # | what | command / URL | result |
|---|------|---------------|--------|
| 1 | arXiv, all fields, `Cameron-Liebler`, newest first | `export.arxiv.org/api/query?search_query=all:%22Cameron-Liebler%22&max_results=40&sortBy=submittedDate` | 32 entries; newest relevant 2503.08260 (CL sets of generators in Q⁺(5,q), 2025-03); the 2026-08 hit (2608.11993, contextuality) is a false positive. **Nothing on PG(n,7), n ≥ 4, or on q = 7 triviality.** |
| 2 | arXiv, `Boolean degree one` | same API, `all:%22Boolean+degree+one%22`, newest first | 4 entries only. The 2026 one is **2606.23465, Filmus, "Boolean degree one functions on the Grassmann scheme"** (v1 22 Jun 2026, v2 4 Aug 2026): a self-contained exposition of Ihringer's theorem for n large, formalised in Lean, no small-q case. |
| 3 | arXiv, the two cited inputs read in full | `arxiv.org/abs/2312.03975`, `arxiv.org/abs/2606.23465` | Ihringer 2312.03975 (Proc. AMS 152, 2024): classification for n ≥ n₀(k,q), tower-type bound. Filmus: exposition + formalisation of the same, **no explicit bound and no q = 7 case**. |
| 4 | Ihringer survey, full text | local PDF of arXiv:2411.16288 (Survey of Cameron–Liebler sets, 2024) | Theorem 5.1: q ∈ {2,3,4,5} classified — non-trivial only in J_q(4,2). Theorem 5.2: the n large result with c(q), c(3)=c(4)=c(5)=1. **Theorem 5.3(3) states the modular equality as C(x,2) + ℓ(ℓ−x) ≡ 0 (mod q+1)** — the form the supplement's `identities.py` uses; see §5, item N1. §5.2 lists q = 7 as open. |
| 5 | zbMATH Open, `Cameron-Liebler` | `zbmath.org/?q=Cameron-Liebler` (51 records, one page) | full list read. Newest: D'haeseleer–Mannaert–Storme, Klein quadric Q⁺(5,q) (Discrete Math. 2026); two non-existence results (DCC 2025); regular sets/ovoids (2025); Johnson-scheme degree (2025); Ihringer's classification (Proc. AMS 2024) and survey (2024). **No record on PG(n,7), on q = 7, or on two solid parameters.** |
| 6 | Zenodo | `zenodo.org/api/records?q=%22Cameron-Liebler%22` | **2 records**, both Josh's own: CL7 (PG(3,7), x = 18, 21, 24, 2026-12-04) and Paper B (x = (q²−1)/2, 2026-12-03). No competing deposit. |
| 7 | hexagonmath.org | `hexagonmath.org/search?q=Cameron-Liebler` | **0 works** ("No works match those fields"). |
| 8 | GitHub code search, `language:Lean` | `gh api -X GET search/code -f q='Cameron-Liebler language:Lean'` etc. | **0 hits** for `language:Lean`; `CameronLiebler` and `cameron_liebler` each 1 hit, both bibliographies/data (`averkij/top_papers`, a summer-school index). No formalisation. |
| 9 | GitHub code search, all languages | `q='"Cameron-Liebler"'` | 55 hits, all bibliographies, RSS dumps, course pages or paper databases. No competing proof, no q = 7 computation. |
| 10 | atlas-lean `WantedExt` | full tree of `facebookresearch/atlas-lean` (55 978 paths), `grep -i 'grassmann\|liebler\|degree.one'` | two Grassmann *wanted* files, both algebraic geometry (`WittLatticeGrassmannianWanted`, `PseudorandomGrassmannWanted`); **no Cameron–Liebler or Grassmann-graph statement**. |
| 11 | Filmus's formalisation repo | `api.github.com/repos/YuvalFilmus/grassmann-degree-one/git/trees/HEAD?recursive=1` | 112 files, a full Lean development of **Ihringer's n-large theorem** (Ramsey machinery, affine charts, `BinaryMainTheorem`, …). It is not a finite-q computation and contains no q = 7 case. |
| 12 | Mathlib at the series pin | `0df444a360`, local clone in `lean/.lake/packages/mathlib` | projective geometry exists as `LinearAlgebra/Projectivization`; **no line classes, no Grassmann graph scheme, no incidence-matrix rank results**. Nothing to import; the Lean tree must carry its own definitions. |
| 13 | Gavrilyuk–Matkin, PG(3,5) (arXiv:1803.10442), §5 "Concluding remarks" | local PDF | In PG(3,7): modular equality solvable for x ∈ {8,9,10,13,16,17,18,21,24,25}; no admissible patterns for 8,9,10,13; no non-negative integer solution for 16,17; x = 18 has 5 solutions ("smallest open case"); 21,24,25 underdetermined (138/45, 178/58, 190/62). **Exactly the six exclusions Theorem A uses, and they are remarks, not numbered theorems.** |
| 14 | Josh's own earlier papers, checked for restatement | `AFM/PaperCL7/`, Zenodo record, `AFM/PaperB_new/`, `AFM/PaperA/` | CL7: PG(3,7), x = 18, 21, 24 have trivial stabiliser — a *rigidity* statement in PG(3,7), not a non-existence statement in PG(n,7). Paper B: x = (q²−1)/2 for q ≡ 1 (mod 4); q = 7 is 3 mod 4, so it does not touch q = 7. Paper A: two-intersection sets in AG(2,q). **No overlap.** The new paper cites [1] = CL7 only for the Bruen–Drudge plane-count data of Remark 5.2. |
| 15 | Marshall, type (2,5) in PG(3,9) | repo `LeeMarshall1113/pg39-type25` (read in this workspace before, 2026-12-04) | Not an input to Theorem A. The paper uses it only in §6, for the q = 9 exception of Theorem C, and says so with the "not refereed" caveat. |

## 1. Verdict rows — one per statement we intend to claim

Numbering follows the paper (revised 4 December 2026).

| # | statement | verdict | evidence / locator |
|---|-----------|---------|--------------------|
| S1 | **Theorem A.** Every CL line class of PG(n,7), n ≥ 4, is trivial | `NONE-FOUND` | rows 1–11: no arXiv, zbMATH, Zenodo, Hexagon or GitHub item proves any q = 7 case for n ≥ 4; Ihringer §5.2 and Filmus list q ≤ 5 as the known range and q = 7 as open |
| S2 | **Corollary 1.1.** Every Boolean degree one function on J₇(n,k), n ≥ 5, 2 ≤ k ≤ n−2, is trivial | `NONE-FOUND` as a corollary | follows from S1 and Filmus's propagation [11, Prop. 4.1, Lemma 4.2, Cor. 4.3], which is `EXISTS-FULL` as a tool. The q = 7 instance is new |
| S3 | **Theorem B (residues).** In PG(4,q) all planes carry the same number of class lines mod q+1 | `EXISTS-FULL` | Govaerts–Penttila 2005, Lemma 4.4 (all planes equal mod q+1 in PG(3,q)); two solids meet in a plane, so it is immediate. Gavrilyuk–Metsch 2014 and De Beule–Mannaert 2022 (odd n) are the general forms. **The paper says this in the abstract and §1; it must keep saying it** |
| S4 | **Theorem C (two parameters).** If the solid parameters of a class of PG(4,q) take ≤ 2 values, the point weights take ≤ 2 values; hence trivial unless q is an odd square and the class is a secant set of a set of type (m, m+√q) | `NONE-FOUND` (the forcing step) / `EXISTS-PARTIAL` (the CL ↔ two-intersection link) | the link "n-secants of a set of type (m,n) form a CL class" is known (Ihringer survey §5.2; Gavrilyuk–Matkin's (2,5) observation in PG(3,9)); the *implication from two solid parameters to two point weights* is the paper's Lemma 4.1 + Theorem C and was not found anywhere |
| S5 | **Lemma 4.1.** Q_{a,b}(c_P) is a quadratic in c_P with leading coefficient −q⁴(q+1); the q = 7 form printed there | `NONE-FOUND` as a published identity | it is an algebraic consequence of the two moment identities (4); verified symbolically by the supplement and again in this pipeline (`VERIFICATION.md`, and in Lean) |
| S6 | **(R2) the modular equality** | `EXISTS-FULL` | Gavrilyuk–Metsch, JCTA 127 (2014); stated in Ihringer's survey as C(x,2) + ℓ(ℓ−x) ≡ 0 (mod q+1). **The paper prints x² + m(m−x)** — that is a transcription error, corrected in this pipeline; see §5 item N1 |
| S7 | **(R3) the feasible parameters at q = 7** | `EXISTS-FULL`, computer-assisted in part | Metsch 2010 (3 ≤ x ≤ 7), Gavrilyuk–Matkin 2018 §5 (8,9,10,13 by patterns, 16,17 by integer infeasibility). All six are remarks there; the paper attributes them that way |
| S8 | **(R4) Drudge's solid lemmas** | `EXISTS-FULL` | Drudge thesis 1998, Lemmas 6.1 and 6.3; restated in Gavrilyuk–Mogilnykh 2014 |
| S9 | **(R5) Tallini Scafati** | `EXISTS-FULL` | Tallini Scafati 1972/1976; Calderbank–Kantor Thm 12.5 |
| S10 | **Proposition 6.1** (general criterion) and **Remark 6.2** (q = 3, 4 reproved) | `NONE-FOUND` as a criterion; the q = 3 and q = 4 *results* are `EXISTS-FULL` | Drudge 1999 (q = 3), Gavrilyuk–Mogilnykh 2014 (q = 4). The paper presents 6.2 as a reproof, which is the correct framing |
| S11 | **Tables 1 and 2** (residues at q = 7; surviving parameters at q = 8, 9, 11) | arithmetic, `NONE-FOUND` as a table | recomputed independently in this pipeline; Table 1 confirmed against the correct modular equality, Table 2 against Metsch's bound |

## 2. Competitor sources read in detail

1. **Ihringer, survey (arXiv:2411.16288).** §5.1–5.2 is the current map: q ≤ 5 done (Thm 5.1), n large done with a
   non-explicit c(q) (Thm 5.2), and the small-n restrictions (Thm 5.3): x ≥ q+1, x > q³√(q/2) − 2q/3, and the
   modular equality **C(x,2) + ℓ(ℓ−x) ≡ 0 (mod q+1)**. It records the two-intersection-set connection and says the
   first open two-intersection case is (n,m,q) = (4,2,9). It does **not** contain anything at q = 7 for n ≥ 4, and
   nothing resembling Theorem C.
2. **Gavrilyuk–Matkin (arXiv:1803.10442), §5.** The six exclusions are there, as prose remarks, with the solver
   (Gurobi) and the CPU times for x = 18 and x = 20 at q = 8. x = 18 is called "the smallest open case". This is the
   only computer-assisted input to Theorem A, and the paper's Remark 5.1 says so and lists the residues that make
   each exclusion necessary.

## 3. The published mathematics this paper builds on (not its own)

- Cameron–Liebler 1982, Penttila 1991, Drudge 1998/1999, Bruen–Drudge 1999 (definitions, parameters, small q).
- Govaerts–Penttila 2005, Lemma 4.4; Gavrilyuk–Metsch 2014; De Beule–Mannaert 2022 (residues, modular equality).
- Metsch 2010/2014 (bounds); Gavrilyuk–Matkin 2018 (q = 5 classification and the q = 7 exclusions);
  Gavrilyuk–Mogilnykh 2014 (q = 4).
- Tallini Scafati 1972/1976; Calderbank–Kantor 1986 (two-intersection sets).
- Filmus–Ihringer 2019; Ihringer 2024; Filmus 2026 (Boolean degree one; propagation and duality).

## 4. Gaps of this search

- zbMATH was read through the web index, not the API (the API returned a 502 through this proxy): the 51 records
  are complete for the query `Cameron-Liebler`, but a search on "two-intersection set" alone might surface a
  classification claim not indexed under CL.
- GitHub code search was run on the four spellings above; a formalisation under an unrelated name (e.g. "Grassmann
  graph degree one") would not be caught.
- No access to MathSciNet; zbMATH and the arXiv cover the same authors for this subject.
- The n-large literature is a citation chain (Ihringer → Filmus), read at abstract/theorem level, not compiled.
- The six Gavrilyuk–Matkin exclusions were **read, not re-run**: we do not have their pattern system or Gurobi
  output. Theorem A inherits them; the paper says so twice (abstract, Remark 5.1).

## 5. What the paper may claim, and what it may not

**May claim.** Theorem A for q = 7 and every n ≥ 4 is new (S1), as is Corollary 1.1 (S2). Theorem C's
"two solid parameters ⇒ two point weights" is new (S4); Theorem B and the CL ↔ two-intersection link are not (S3,
S4), and the paper already says so. Prop 6.1 is a new criterion; the q = 3, 4 instances are reproofs (S10).

**Must not claim.** (i) Theorem B as new — it is a one-line consequence of Govaerts–Penttila. (ii) The modular
equality or the Tallini Scafati theorem. (iii) Independence of computation: Theorem A depends on six unpublished
proofs-by-computer in [13]; Remark 5.1 is the honest statement and must stay. (iv) Anything about q = 9 beyond the
conditional sentence already in §6 (Marshall's result is unrefereed).

**N1 — the one transcription error this scout found.** (R2) is printed as `x² + m(m−x) ≡ 0 (mod q+1)`. The published
equality, the supplement's `identities.py` (`x*(x-1)//2 + m*(m-x)`), Table 1, and the Bruen–Drudge data of Remark 5.2
all use `C(x,2) + m(m−x) ≡ 0 (mod q+1)`. With `x²` the equality is false for every trivial class (line(H): x = 1,
m = 1 gives 1 ≠ 0 mod 8) and Table 1 does not follow. Dot: corrected in the rebuilt paper; recorded in
`REVIEW_TRIAGE.md` as F1 and in `CHANGE_LOG.md`.

**N2 — a second, smaller point for the triage.** The abstract's phrase "Those non-existence results include
computer-assisted exclusions of Gavrilyuk and Matkin, on which our theorem depends" is accurate but appears after
"the known non-existence results for PG(3,7)"; §1 states the same thing more precisely. No change needed beyond
keeping both.
