# Pin — PaperCLN7 Lean tree

| item | value |
|---|---|
| Lean | 4.33.1 (`leanprover/lean4:v4.33.1`, commit `819816b2`) |
| Mathlib | `0df444a360eaa60ab8c11dca51a86af692955474` |
| tree commit | `e443f12` (sources `cc1166b`, then pin and receipt; `git log -1` for the full hash) |
| build | `lake build` — **8712 jobs, completed successfully**, 2026-12-04 |
| axioms | every theorem: `propext`, `Classical.choice`, `Quot.sound` only (no `sorryAx`) |
| forbidden tokens | `grep -rn "sorry\|admit\|native_decide" PaperCLN7` → 0 lines |

## What is in the tree

| module | declarations |
|---|---|
| `PaperCLN7.Basic` | `th2`, `th3`, `res7`, `res7sq`, `table1xs`, `feasible7`, `Xr` (7 definitions) |
| `PaperCLN7.Moments` | `sum_quadratic`, `theta_identity`, `lead_coeff`, `Q7_expansion` |
| `PaperCLN7.Residue` | `residue_step` |
| `PaperCLN7.Quadratic` | `quadratic_no_three_roots` |
| `PaperCLN7.Table` | `table1_row`, `admissible_7`, `residue_classes_7`, `x_sq_version`, `x_sq_fails_for_plane_class` |

11 theorems, 7 definitions, no private declarations.

## How the build was made on this host

The host had no disk space for a fresh Mathlib clone plus its oleans, and Mathlib at the pin was
already built in another project on the same machine. The tree was therefore compiled with
`.lake` symlinked to that prebuilt sandbox (`/tmp/cln7lean/.lake -> <prebuilt>/.lake`), whose
`mathlib` is exactly `0df444a360`. `lake build` re-elaborated only the five files in `PaperCLN7/`;
the 8712 jobs include the Mathlib targets it re-checked as dependencies. `build.sh` records both
the symlink route and the ordinary `lake exe cache get && lake build` route.
