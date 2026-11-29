# Zindi AMD v8 Live 0.77282 (All 9 RMSEs Improved) & UCup v10 Live 2,325,652

- **Category**: `live-submissions`
- **Type**: `breakthrough`
- **Recorded**: `2026-11-30 07:11:58`
- **Metric**: Zindi 0.77282 / UCup 2,325,652
- **Artifact Ref**: `20261130-0708-zindi-amd-vision-v8-live.result.json`

## Summary

Direct solo engineering upgrades: (1) Zindi AMD vision_v8_multiframe.py (8 workers, damped-max track fusion + horizon-tapered 3s blending + corridor closing-depth fallback across 2,043/2,160 rows) scored LIVE as n7r97T37 -> 0.7728233 (+0.03324 vs grouped), strictly lowering all 9 RMSEs vs v7; (2) UCup breakthrough-v10 (precision SNR+rate-gated TREE_PROFILES on c4d<0.02 info_cdeg=2) cut 36-case official errors 30,105->30,069 (0 regressions, max 9.22s) and scored LIVE 2,325,652 Accepted (12/12, 6b0cb08c7ff479a0c9f0c9ed). Also diagnosed FrontierOR 4278335e large_2 collapse (0.8477) and verified wave10 6/6 tiny checks ready for 08:00 UTC reset.
