# MetaField — research workstream

Status: preliminary computational feasibility, 2026-12-09.

The private R01 package contains a geometry reconstruction, geometry audit, and pilot full-wave solver input. The original source files are unavailable. The geometric checks were executed; full-wave simulation and convergence have not yet been verified. No experimental or antenna performance claims are made.

## Reproducible Windows solver environment

For an existing openEMS 0.37.0 / CSXCAD 0.7.0 Windows x64 installation with CPython 3.14 wheels, use a dedicated environment. The available wheels do not support CPython 3.15.

```powershell
py -3.14 -m venv "$env:USERPROFILE\openems-env"
$PY = "$env:USERPROFILE\openems-env\Scripts\python.exe"
$env:OPENEMS_INSTALL_PATH = "C:\openEMS"
$env:CSXCAD_INSTALL_PATH = "C:\openEMS"
$env:Path = "C:\openEMS;$env:Path"
& $PY -m pip install --upgrade pip
& $PY -m pip install --only-binary=:all: numpy scipy h5py matplotlib shapely
& $PY -m pip install "C:\openEMS\python\csxcad-0.7.0-cp314-cp314-win_amd64.whl"
& $PY -m pip install "C:\openEMS\python\openems-0.37.0-cp314-cp314-win_amd64.whl"
& $PY -c "from openEMS import openEMS; from CSXCAD import ContinuousStructure; print(openEMS()); print(ContinuousStructure()); print('Solver imports OK')"
& $PY -m pip check
```

From the extracted private R01 package, after imports pass:
```powershell
& $PY run_openems.py --prepare-only
& $PY run_openems.py
```

Preserve RETURN_METAFIELD.zip and console diagnostics privately. Check solver convergence and normalization before interpreting any results.

## Release gates

- [x] Preliminary feasibility plan and geometry audit
- [ ] Solver dependency verification
- [ ] Full-wave pilot and mesh convergence
- [ ] Controlled comparisons and uncertainty analysis
- [ ] Novelty, authorship and intellectual-property clearance
- [ ] Manuscript preparation and review

This public repository contains only the status and generic setup instructions pending release clearance. The source report, derived geometry, pilot scripts, unpublished data and personal logs are not included. This is not a journal submission or a public release of the research package.
