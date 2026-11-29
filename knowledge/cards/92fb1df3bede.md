# UCup UC26WC1 Live #426 -> #102 (2,317,377) Breakthrough & High-SNR Saturation Pitfall

- **Category**: `ldpc-qaia`
- **Type**: `breakthrough`
- **Recorded**: `2026-11-30 01:04:15`
- **Metric**: Live +496,954 pts (#426 -> #102)
- **Artifact Ref**: `breakthrough-v3/Main.java`

## Summary

breakthrough-v3 jumped live Hydro score from 1,820,423 (#426) to 2,317,377 (#102, +496,954 pts) using joint 16-QAM 2-body Ising fields + 50-layer parallel Bethe-NMFA. Live per-case scores: #1=154449, #2=187611, #3=186682, #4=194304, #5=192519, #6=185253, #7=205155, #8=195775, #9=186849, #10=245237, #11=195964, #12=187579 (gap 200,486 to #1 haminh109=2,517,863). Error taxonomy on publish_20261125.zip proves gt<pred=0 on all converged frames while 90%-99.4% of errors come from unconverged frames (12.in 99/100, 08.in 98/100, 11.in 78/100) where EXP_CLIP=18 saturates |LLR|>28 (high-rate SNR=9.6-11.0dB has |LLR|<=40.8) and degree-2 cycles stall. Meanwhile naive systematic-eliminated direct-product HUBO attenuates at check degree 7 (SUM_7=973,803); non-saturating log-domain / soft-barrier strict QAIA (LQA/bSB/SimCIM) + per-(N,R) Deep Unfolding is required.
