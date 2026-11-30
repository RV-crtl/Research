# Independent electrical engineering research

Independent research programme. The three manuscripts listed below have been submitted (author-reported); none is confirmed accepted. Early project records contain simulations, while later StateWeave and RFTrust records include author-performed physical experiments. Novelty, generalisability and scientific claims remain subject to review.

## Current status — 30 November 2026

| Paper | Project | Status |
|---|---|---|
| 1 | P02 RFRef | Submitted — Measurement Science and Technology |
| 2 | P05 CircuitCert | Submitted — Journal of Electronic Testing |
| 3 | P03 StateWeave | Submitted — Journal of Signal Processing Systems; physical STM32 measurements |
| 4 | [RFTrust](Paper04-RFTrust/README.md) | V6 physical validation complete; Rev4 full Paper candidate; focused prospective confirmation recommended; deposit pending |

Paper numbering is separate from original project IDs; P04 PiezoWeave remains on hold.

## Historical project stages (retained for provenance)

| Project | Stage | Decision |
|---|---|---|
| P03 StateWeave DSP | 2–3 | Hold: hybrid replay outperformed event-log architecture |
| P04 PiezoWeave | 1 | Hold: close prior art; no consistent advantage from passive termination diversity |
| P05 CircuitCert | 1–4 | Hold: conventional mixed-port designs outperformed robust selector |
| P02 RFRef | Paper 1 | Manuscript development: finite-error uncertainty enclosure; instrument concept remains on hold |
| P01, P06 | Proposed/reserve | No completed experimental package |

See [FINDINGS.md](FINDINGS.md) for the main results and negative findings.

## Archive status

The `readable-copies/` directory contains 62 retrieved research notes, source files, verification records, summaries and datasets. These are inspection copies, not byte-verified originals. Parsed CSV retrieval can add columns, round values or omit rows. Files named `*.retrieved.csv` may be incomplete. See [IMPORT_MANIFEST.json](IMPORT_MANIFEST.json) and [DATA_RETRIEVAL_MANIFEST.json](DATA_RETRIEVAL_MANIFEST.json) for coverage and limitations.

**The complete original archive has not yet been uploaded.** The consolidated local ZIP contains 281 files including six original stage ZIPs, all extracted source, data, figures, SPICE decks and a 280-entry SHA-256 manifest. Its SHA-256 is `d8ae1c6d2dc10dd526153f814347c0d71499e4d25870aa43865a86f51e3160a2`. The owner can run the supplied local upload package to import the exact originals into `canonical/`, without replacing the inspection copies. Until then, reproduction must use the original local archive.

## Research integrity

External SPICE validation, physical experiments, and full-text originality review remain outstanding where indicated by the stage notes. Do not treat solver convergence, numerical simulation or conditional certification as field validation. No open-source license has been selected. This repository is public.

## P02 Stage 1 (new, direct import)
[RFRef research package](P02-RFRef/stage1/README.md): simulation source, full generated CSV data, mathematical derivations, prior-art assessment and verification. Unlike earlier retrieved copies, P02 data were generated and committed directly; no file-reading truncation. The legacy canonical archive remains separately pending unless subsequently imported.

## P02 Stage 2 — final feasibility gate
[RFRef Stage 2](P02-RFRef/stage2/README.md): 800 independent specimens, 2,400 timing evaluations, 3,200 pilot scenario evaluations, 144 nominal design scores, mathematical derivations and verified full text datasets. Hold as a publication candidate; P01 is next proposed investigation.

## Paper 1 — publication-focused manuscript
[Manuscript and verification package](P02-RFRef/paper1/README.md). 3,300 numerical evaluations, 26,400 checked witnesses, integer arithmetic and a complete draft manuscript. Candidate for Measurement Science and Technology, subject to independent author review and targeted novelty verification. P01 exploration deferred.
