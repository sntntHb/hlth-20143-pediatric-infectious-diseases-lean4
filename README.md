# HLTH-20143: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20143: Pediatric Infectious Diseases, Vaccine Protection, Rapid Diagnostics Antibiotic Sparing, and Neonatal Sepsis

[![Verify Lean 4](https://github.com/sntntHb/hlth-20143-pediatric-infectious-diseases-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20143-pediatric-infectious-diseases-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25491087.svg)](https://doi.org/10.5281/zenodo.25491087)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20143** (Philippe Lepage and Sophie Blumental, *"Specialty Grand Challenge In Pediatric Infectious Diseases"*, *Frontiers in Pediatrics*, 2017, `doi:10.3389/fped.2017.00185`).

## Verification
```bash
lean -o PediatricInfectiousDiseasesResolution.olean PediatricInfectiousDiseasesResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25491087`](https://doi.org/10.5281/zenodo.25491087)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25491086`](https://doi.org/10.5281/zenodo.25491086)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.
