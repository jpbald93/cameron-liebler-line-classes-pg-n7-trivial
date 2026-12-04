#!/usr/bin/env bash
# Build the PaperCLN7 Lean tree.
#
# Toolchain: Lean 4.33.1, Mathlib 0df444a360 (see lean-toolchain, lakefile.toml, lake-manifest.json).
# Mathlib oleans must be present at that pin. On the build host they were reused from a prebuilt
# checkout (the machine had no space for a fresh `lake exe cache get`):
#
#   ln -sfn /path/to/lean/project/.lake .lake     # that project's mathlib must be at 0df444a360
#   export PATH="$HOME/.elan/bin:$PATH"
#   lake build
#
# A cold build on a machine with the Mathlib cache is:
#   lake exe cache get && lake build
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
lake build
lake env lean checks/Axioms.lean | tee AXIOMS.log
