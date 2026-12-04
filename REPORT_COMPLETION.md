# PaperCLN7 Lean development — completion receipt

Tree `e443f12` (sources `cc1166b`, then this pin and the build receipt). Lean 4.33.1
(`leanprover/lean4:v4.33.1`), Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`.

Result: the algebraic and arithmetic core of the paper, in Lean 4 with Mathlib, with no
`sorry`/`admit`/`native_decide` under `PaperCLN7/`.

- `lake build`: `Build completed successfully (8712 jobs).`
- `lake env lean checks/Axioms.lean`: all eleven theorems on subsets of
  `[propext, Classical.choice, Quot.sound]`; `x_sq_fails_for_plane_class` uses none.
- modules: five files under `PaperCLN7/` plus the root `PaperCLN7.lean`, 206 lines, 7 definitions and
  11 theorems, none private.

## sha256 of the tree at the pin `e443f12`

```
ce7c4d29b2377e6a8e0a2caaed2c68131ea90d3699e98aa2966a26c1fd01a7a4  BUILD.log
9f33a88d8609ade5d810876136a7f61aab8b4fce008ea644f47135cbb423ff53  PaperCLN7.lean
7ff77dec9c4181caeb601111e523b16ff6e6319558b4f25a6b8f827855aed42a  PaperCLN7/Basic.lean
d1a82ec6c6439e560d50689f23b07f3d3e02fab36fa9d26cfbc0fe6d534094a5  PaperCLN7/Moments.lean
d23cd0b5c8bdd61c534b37a8f33259a504160cbf336b227c161e490ec666047a  PaperCLN7/Quadratic.lean
df3f9da7fb5608942c6cb8569ae340321c861cb7a3d6cb60997c0d225d115c08  PaperCLN7/Residue.lean
61620efdc0b51fbdb8809b596b003e2c44e6db7d56ce85a8c84277cb581c4161  PaperCLN7/Table.lean
d4822a15931908bd9349971023d19b525ffa84d149e8c077725def12209c9683  build.sh
6d6828bece24f04a0e8b251242381dfb68cef2c5fdfbf0dc831a2f54aab67825  checks/Axioms.lean
6f6e514e8ebf105f8c103a594edfc0e370412103ddd55bf889f6c2aa0af2d61e  lake-manifest.json
f132e6f9275d9b698e5113afc3f214de75a0795f229f50be6a71deda52283667  lakefile.toml
3aac669c7a910ec2389f4e4f921b605adf6ebf2d1e0c9b9cd0be4d33f3f5db71  lean-toolchain
```

The later commits of this repository add the paper, the verification record, the review reports and the
paper checks; they do not change any file above. `git show e443f12:<path>` reproduces this list for every
file listed. `PIN.md` is documentation, not a source file: the version in this repository records the pin
and therefore differs from the one committed at `e443f12`.

## Axiom print

```
'PaperCLN7.sum_quadratic' depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperCLN7.theta_identity' depends on axioms: [propext]
'PaperCLN7.lead_coeff' depends on axioms: [propext, Quot.sound]
'PaperCLN7.Q7_expansion' depends on axioms: [propext, Quot.sound]
'PaperCLN7.residue_step' depends on axioms: [propext, Quot.sound]
'PaperCLN7.quadratic_no_three_roots' depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperCLN7.table1_row' depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperCLN7.admissible_7' depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperCLN7.residue_classes_7' depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperCLN7.x_sq_version' depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperCLN7.x_sq_fails_for_plane_class' does not depend on any axioms
```
