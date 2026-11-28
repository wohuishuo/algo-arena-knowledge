# Playbook 02: Heuristic & Combinatorial Search

1. **Multi-Seed Evaluation Harness**: Never tune heuristics on a single instance or seed; track mean, median, and P95 across >= 10 seeds under the exact competition time limit.
2. **Portfolio Strategy**:
   - **Simulated Annealing (SA)** with time-normalized exponential cooling and incremental `O(1)` delta evaluation.
   - **Beam Search** with diversity-preserving state hashing when constructive order matters.
   - **ALNS (Adaptive Large Neighborhood Search)** for routing/scheduling (destroy + repair operator weights updated by recent improvement).
3. **Time-Budget Discipline**: Poll wall-clock time every `2^k` iterations (e.g. every 256 steps) to avoid syscall overhead while guaranteeing zero TLEs.
