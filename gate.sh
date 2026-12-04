#!/bin/bash
# gate.sh — battery entry point (layer 1) for Paper CLN7 (PG(n,7) triviality, `PaperCLN7`).
#   1. `lake build` of the default target must exit 0;
#   2. `lake env lean checks/Axioms.lean` must print one
#        '<name>' depends on axioms: [...]   or   '<name>' does not depend on any axioms
#      line for each of the 11 theorems and nothing else, each set inside the three standard axioms;
#   3. no `sorry`, `admit` or `native_decide` anywhere in the library.
# Final line: `PASS (11 declarations, standard axioms only)` and exit 0, or `FAIL: <reason>` exit 1.
export PATH="$HOME/.elan/bin:$PATH"
cd "$(dirname "$0")" || exit 1
fail() { echo "FAIL: $*"; exit 1; }

build=$(lake build 2>&1); bst=$?
printf '%s\n' "$build" | tail -1
[ "$bst" -eq 0 ] || { printf '%s\n' "$build" | grep -E 'error' | head -20; fail "build (lake build exit $bst)"; }

ax=$(lake env lean checks/Axioms.lean 2>&1); ast=$?
printf '%s\n' "$ax"
[ "$ast" -eq 0 ] || fail "axiom print (exit $ast)"
printf '%s\n' "$ax" | grep -qE '(^|:)[[:space:]]*error' && fail "Lean reported an error in checks/Axioms.lean"
n=$(printf '%s\n' "$ax" | grep -cE "^'PaperCLN7\..*(depends on|does not depend)")
[ "$n" -eq 11 ] || fail "expected 11 axiom reports, found $n"
bad=$(printf '%s\n' "$ax" | grep -E "depends on axioms" | grep -vF '[propext, Classical.choice, Quot.sound]' \
      | grep -vF '[propext]' | grep -vF '[Quot.sound]' | grep -vF '[propext, Quot.sound]' \
      | grep -vF '[propext, Classical.choice]' | head -5)
[ -z "$bad" ] || fail "nonstandard axioms: $bad"

hits=$(grep -rn --include='*.lean' -E '\b(sorry|admit)\b|native_decide' PaperCLN7/ PaperCLN7.lean || true)
[ -z "$hits" ] || { printf '%s\n' "$hits"; fail "forbidden construct"; }
echo "PASS ($n declarations, standard axioms only)"
