# Verified Counterexamples & Engineering Pitfalls

## 1. Hot-State Speedup Reversing on Unseen Seeds (Sparse Matrix Layout)
- **Observation**: A CSR optimization passed bit-exact checks across thousands of states and looked faster on the initial seed, but its hot-state runtime **reversed** across two unseen input distributions.
- **Root Cause**: Uniform row degree across all 36 public matrices meant CSR indirection overhead exceeded gain on alternating distributions, whereas fixed-stride ELL aligns cleanly with uniform row degrees.
- **Rule**: Never adopt a kernel optimization based on a single seed or synthetic workload; require consistent wins across held-out seeds and inspect row-degree uniformity first.

## 2. Single-Core Contention Causing Spurious Compile Timeouts
- **Observation**: A `javac` build timed out at 90s when pinned to Core 0 (100% busy) while Cores 12–13 were completely idle.
- **Rule**: Always inspect per-core idle fractions before pinning a build/benchmark and pick the idlest logical core.

## 3. Global CPU Gate Starving Multi-Core Build Queues
- **Observation**: A hard `cpu >= 80%` threshold blocked all queued builds indefinitely on a 14-core machine even with plenty of free RAM and idle cores.
- **Rule**: Gate builds on `free_memory >= threshold AND (avg_cpu < ceiling OR idle_cores >= 2)` and defer blocked jobs (`next_try_at`) to prevent head-of-line blocking.

## 4. Stale-Lead Audit Waste (2022–2024 Dead Listings)
- **Observation**: Asking an autonomous worker to check payout feasibility without a freshness cutoff led to full-turn audits of 2022 $0 listings and multi-paragraph "0 earned" summaries.
- **Rule**: Enforce a hard 30-day freshness and funding filter at Tier 0 before dispatching any LLM turn.
