# Playbook 01: Problem Modeling & Lower Bounds

1. **Strip Implementation Assumptions**: Write the mathematical input domain, output contract, exact error tolerance, and invariants before reading existing code.
2. **Brute-Force Reference Oracle First**: Implement a tiny, slow, obviously-correct oracle on `N <= 12` to generate truth tables and catch subtle off-by-one or tie-break bugs.
3. **Structure Hunt**:
   - Algebraic identities (prefix sums, moment formulas `n*sum(x^2) - (sum(x))^2`, linearity, XOR basis).
   - Monotonicity / convexity / submodularity / quadrangle inequality (turns `O(N^2)` DP into `O(N log N)` or `O(N)`).
   - Sufficient statistics & equivalence classes (compress history without losing future distinguishability).
4. **Lower Bounds**: Identify unavoidable I/O or bit-entropy bounds so optimization stops chasing impossible constant factors when an algorithmic family change is required.
