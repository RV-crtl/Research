# P02 Stage 2 — prior art and hardware check (29 November 2026)

- Julrat, Chongcheawchamnan, Khaoraphapong and Robertson, Analysis and design of a differential sampled-line six-port reflectometer (published online December 2012; IEEE TMTT 61(1), 244–255; DOI 10.1109/TMTT.2012.2227788), https://eprints.whiterose.ac.uk/id/eprint/82385/ — direct precedent for differential reflectometry and common-mode rejection. Author names, DOI and pagination verified against the university repository; full-text comparison outstanding.
- Keysight, Measurement Errors, https://helpfiles.keysight.com/csg/m9485a/s3_cals/errors.htm — reference/test receiver ratio and path variation.
- Keysight, Applying Error Correction to Vector Network Analyzer Measurements, https://www.keysight.com/th/en/assets/7018-06761/application-notes/5965-7709.pdf — random, systematic, drift error and recalibration.
- GNSS-R microwave interferometric reflectometer: hardware, calibration and validation, https://pmc.ncbi.nlm.nih.gov/articles/PMC6427221/ — direct/reflected channel calibration with USRP.
- NASA, Radiometric Calibration Techniques for Signal-of-Opportunity Reflectometers, https://ntrs.nasa.gov/citations/20140016560 — onboard electronic references, loopbacks and stabilization.
- METAS VNA Tools mathematical reference v2.9.0, https://www.rhf.admin.ch/dam/metas/en/data/fachbereiche/hochfrequenz/vna-tools/vnatools_v2_9_0/vnatools_math_v2.9.0-e.pdf.download.pdf/vnatools_math_v2.9.0-e.pdf — established comprehensive uncertainty propagation.
- Assessment of Measurement Uncertainty for S-Parameter Measurement Based on Covariance Matrix, https://doi.org/10.3390/s24113668 — covariance propagation.
- Ettus UHD B2x0 manual, https://files.ettus.com/manual/page_usrp_b200.html — both B210 receive frontends share RX LO but each has separate calibration data; cannot assume perfect common-mode additive drift.
- Angle of arrival estimation in a multi-antenna software defined radio system: impact of hardware and radio environment, https://doi.org/10.1007/s11276-022-03010-z — B210 calibration, crosstalk and phase concerns.

These results support a cautious hold. Neither full-text novelty clearance nor an exhaustive latest literature search has been completed. No claim that the exact algebraic bound is published or unpublished; prior art shows the broader measurement mechanisms are established. No current journal impact-factor or fee verification in this stage.
