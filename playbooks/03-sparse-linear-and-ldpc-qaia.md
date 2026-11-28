# Playbook 03: Sparse Linear Layouts, LDPC Decoding & QAIA

1. **Matrix Layout Choice**:
   - **CSR**: Compact for irregular degrees, but row-pointer indirection hurts hot loops and vectorization.
   - **Fixed-Stride ELL**: When all or most rows share uniform degree `k`, storing fixed-width columns eliminates pointer chasing and unlocks predictable memory strides. Always provide a clean fallback for overflow rows.
2. **Iterative Decoding / Ising / QAIA / Deep Unfolding**:
   - Evaluate strictly per `(code_length, rate, SNR)` slice and track exact Bit Error Rate (BER) and iteration count.
   - Use paired/antithetic initialization seeds when testing damping or step-size schedules so variance doesn't masquerade as signal.
3. **Unseen-Seed Guard**: Never promote a layout or schedule change based only on one seed or synthetic distribution; require consistent gains on held-out public-format instances.
