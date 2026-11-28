# Playbook 06: Anti-Cheating & Reproducible Benchmarks

1. **Isolate Exploration vs Acceptance Sets**: Tuning parameters on the acceptance benchmark produces illusory speedups. Keep a locked held-out test suite.
2. **Avoid Microbenchmark Traps**: Ensure proper JVM/JIT warmup, prevent Dead-Code Elimination (return/consume checksums), and avoid timing setup/allocation outside the loop unless end-to-end is measured.
3. **Resource & Core Pinning**: Bind heavy single-thread benchmarks to an idle CPU core with controlled thread env vars (`OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`) to reduce noisy-neighbor variance.
4. **Honest Reporting**: If a candidate ties or loses on unseen seeds, retain the baseline and record the negative result in `failures/`.
