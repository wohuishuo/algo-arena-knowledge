# Playbook 05: Formal Verification with Lean 4

1. **Spec-to-Algorithm Derivation**: Express invariants, termination measures, and equivalence theorems in Lean 4 before optimizing low-level loops.
2. **Zero-Axiom Hygiene**: Ban `sorry`, `admit`, and `sorryAx`. Audit every target theorem with `#print axioms` and verify via `lake build`.
3. **Model-to-Runtime Gap**: A Lean proof over mathematical integers `Int`/`Nat` does NOT automatically prove safety against 32-bit/64-bit signed overflow, IEEE-754 rounding/NaN, or concurrent mutation in JVM/C++. Bridge the gap with differential fuzzing (`templates/adversarial_fuzzer.py`).
