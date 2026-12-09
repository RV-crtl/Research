# R04 audit — 2026-12-09
All 14 solves (12 screen, two finalists) reached the requested -40 dB energy criterion and returned exit code 0. 7014 impedance samples and eight far-field exports. Complex S11 and impedance agree within 7e-16; port-power identity is algebraic, not independent conservation. No positive S11 dB in this archive.

E07: full matched band 3.633129874–3.816685650 GHz (183.5558 MHz), clipped target-band width 166.8701 MHz. F07: 3.633424071–3.816558817 GHz (183.1347 MHz), peak realised gain 7.1784 dBi and simulated radiation efficiency 95.2936% at 3.72 GHz. Best conventional screen E03 has 126.8579 MHz within target, F03 repeat 127.2613 MHz around 3.46 GHz. F07 gain at 3.55 GHz is 5.7394 dBi; F03 6.2838 dBi. Bandwidth improvement over screened conventional patch is 31.54% when both clipped to target band; no fair globally optimised baseline comparison yet. No mesh convergence or robustness proof.

Feed position is critical; E07 feed y=-8.2 mm versus earlier S04 -2.5 mm. This is not evidence of a novel antenna mechanism. R05 must distinguish ordinary U-slot performance from stepped-slot robustness; 500 MHz goal remains unmet. PEC and ideal lumped feed, no measurements.

Source RETURN_R04.zip SHA256 7e757a1b833ac782cd84f5a47069ba69b3af25087f697238f31dce9bd0bf27c5. Selected numerical audit tables below; full data and R05 scripts retained in downloadable local package, not uploaded in this commit.
