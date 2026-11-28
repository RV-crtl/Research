# Independent electrical engineering research

Unpublished exploratory research; not peer reviewed. All archived numerical results are simulations, not physical measurements. No claim of established novelty or publication readiness is made.

| Project | Stage | Decision |
|---|---|---|
| P03 StateWeave DSP | 2–3 | Hold: hybrid replay outperformed event-log architecture |
| P04 PiezoWeave | 1 | Hold: close prior art; no consistent advantage from passive termination diversity |
| P05 CircuitCert | 1–4 | Hold: conventional mixed-port designs outperformed robust selector |
| P01, P02, P06 | Proposed/reserve | No completed experimental package |

See [FINDINGS.md](FINDINGS.md) for the main results and negative findings.

## Archive status

The `readable-copies/` directory contains 62 retrieved research notes, source files, verification records, summaries and datasets. These are inspection copies, not byte-verified originals. Parsed CSV retrieval can add columns, round values or omit rows. Files named `*.retrieved.csv` may be incomplete. See [IMPORT_MANIFEST.json](IMPORT_MANIFEST.json) and [DATA_RETRIEVAL_MANIFEST.json](DATA_RETRIEVAL_MANIFEST.json) for coverage and limitations.

**The complete original archive has not yet been uploaded.** The consolidated local ZIP contains 281 files including six original stage ZIPs, all extracted source, data, figures, SPICE decks and a 280-entry SHA-256 manifest. Its SHA-256 is `d8ae1c6d2dc10dd526153f814347c0d71499e4d25870aa43865a86f51e3160a2`. The owner can run the supplied local upload package to import the exact originals into `canonical/`, without replacing the inspection copies. Until then, reproduction must use the original local archive.

## Research integrity

External SPICE validation, physical experiments, and full-text originality review remain outstanding where indicated by the stage notes. Do not treat solver convergence, numerical simulation or conditional certification as field validation. No open-source license has been selected. This repository is public.
