# HLTH-20143: Pure Lean 4 Formal Resolution of HLTH-20143: Pediatric Infectious Diseases, Vaccine Protection, Rapid Diagnostics Antibiotic Sparing, and Neonatal Sepsis

[![Verify Lean 4](https://github.com/sntntHb/hlth-20143-pediatric-infectious-diseases-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20143-pediatric-infectious-diseases-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25491087.svg)](https://doi.org/10.5281/zenodo.25491087)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20143** (Philippe Lepage and Sophie Blumental, *"Specialty Grand Challenge In Pediatric Infectious Diseases"*, *Frontiers in Pediatrics*, 2017, `doi:10.3389/fped.2017.00185`).

## Verification
```bash
lean -o PediatricInfectiousDiseasesResolution.olean PediatricInfectiousDiseasesResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25491087`](https://doi.org/10.5281/zenodo.25491087)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25491086`](https://doi.org/10.5281/zenodo.25491086)
