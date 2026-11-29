# StateWeave P03 — finite-precision replay gate

29 November 2026. Numerical/host C validation completed. No physical MCU validation or journal submission.

- 2,480 paired synthetic events (1,860 prior events; 620 new).
- 14,880 compiled C evaluations, exact rational audit of all recorded selector sums; 9,920 optimized baseline selector decisions and bounds agree; 24 independent 80-digit reference checks across 12 filters.
- Five of twelve binary32 modes have conservative roundoff allowance alone above 0.001. Binary64 has higher certificate coverage, but its target cost is unknown.
- Fresh-event certification counts (620 each): global/coarse128/fine32: 246/269/273 binary32, 355/391/401 binary64. Reference is exact real arithmetic on binary32-deployed coefficients and samples, not original design coefficients.
- No observed bound violations (double reference comparison tolerance 1e-10) or observed target failures among certified successes.
- Optimized host timing shows no speed advantage for the fine method. Fine uses less replay but selector overhead dominates on this host. No MCU or WCET claims.
- Streaming ring implementation passed 320 snapshots, wraparound, eviction and sample order checks. MCU DWT benchmark source supplied in full download; arm-none-eabi-gcc and physical board unavailable. Recorded audio download failed in prior stage; current inputs remain synthetic.

## Archive
P03_StateWeave_Finite_Precision_and_MCU_Benchmark.zip, 701111 bytes, 34 entries, SHA-256 1fcbc8c86b902315face757ea18ff809ba94d6b14702874cb4c46008521cf7ac. Complete ZIP (source, proof, tables, all raw evidence, host/STM32 benchmark and original pilot) is retained in the downloadable research package, not uploaded to this GitHub commit. Retrieved summary CSVs are text copies. 

## Next gate
Physical Cortex-M4/M7 DWT measurements, board/compiler/clock/ABI details, complete switch and history costs, independently maintained baseline summaries, full bank/fixed replay, recorded audio, deadline misses, map-file RAM/flash. No paper submission before evidence supports a distinct contribution. Tentative target Journal of Signal Processing Systems; revisit novelty and scope with actual data.
