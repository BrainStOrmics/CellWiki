---
id: cholangiocyte_cxcl8_mmp7_subset
type: cell_identity
granularity: cell_state
title: TROP2high KRT19high Cholangiocyte Subsets — CXCL8+ (c8) and MMP7+ (c4, c13)
aliases: [CXCL8+ cholangiocyte, MMP7+ cholangiocyte, cluster 8 cholangiocyte, clusters 4 and 13 cholangiocyte, TROP2high terminal pole]
cl_id: CL:0000068
parent: cholangiocyte_epcam_krt19_high
confused_with: [cholangiocyte_epcam_krt19_high, epcam_trop2int_bipotent_progenitor, epcam_trop2low_hepatocyte_biased]
core_signature:
  rna:
    pos: [EPCAM, KRT19, TACSTD2, CXCL8, MMP7, CFTR]
    neg: [ALB, ASGR1]
  protein:
    pos: [EPCAM, KRT19, TROP2]
---

# TROP2high KRT19high Cholangiocyte Subsets — CXCL8+ (c8) and MMP7+ (c4, c13)

> The **cholangiocyte-biased terminal pole** of the EPCAM+ TROP2 continuum, resolved into a `+CXCL8` cluster (8) and `+MMP7` clusters (4, 13); `EPCAM+ KRT19hi TROP2hi`, `-ALB`[r1].

## Contexts

### Homo sapiens · Liver (non-diseased resection margin)
- **RNA** (`mCEL-Seq2`, enrichment-sorted EPCAM+): +EPCAM[r1], hi:KRT19[r1], hi:TACSTD2/TROP2[r1], +CFTR[r1], +CXCL8 (cluster 8)[r1], +MMP7 (clusters 4, 13)[r1], -ALB[r1]
- **Position**: terminal, cholangiocyte-biased end of the TROP2 gradient; identical pole position as [[cholangiocyte_epcam_krt19_high]] but with resolved intra-pole sub-structure[r1]
- **Spatial** (`IHC`): TROP2 signal is confined to bile ducts / ductules, consistent with this ductal assignment[r1]

### Homo sapiens · Liver-derived organoids (validation arm)
- **Organoid-forming capacity**: **smaller and lower-frequency** organoids than the TROP2^int progenitor; nonzero but clearly weaker[r1]
- **Caveat**: organoids up-regulate `MKI67`/`AGR2`/`MUC5AC`/`MUC5B` + WNT and down-regulate `ALB`/`AQP1`/`SFRP5`; the `KRT19high` organoid subset is the cholangiocyte-biased counterpart[r1]

## Distinguishing

- **vs [[cholangiocyte_epcam_krt19_high]]**: that page is the parent pole-level identity (`EPCAM+ KRT19hi CFTRhi CD24+ TROP2hi`); this page adds the `+CXCL8` / `+MMP7` sub-structure. Establish the pole first, then apply `CXCL8`/`MMP7` to sub-assign[r1]
- **vs [[epcam_trop2int_bipotent_progenitor]]**: the progenitor is `TROP2int`, `+HES1 +PROX1 +SFRP5 +FGFR2/+FGFR3` and organoid-competent; here TROP2 is high and organoid output is weak[r1]
- **vs [[epcam_trop2low_hepatocyte_biased]]**: `+ALB +HP +HNF4A +ASGR1` and `TROP2low/−` marks the opposite (hepatocyte-biased) pole[r1]
- **`CXCL8`/`MMP7` are sub-polarity, not lineage**: both genes are reported as markers of *subsets within* the TROP2high KRT19high pole; `MMP7+` should not be read as a distinct cell type[r1]

## References

- [r1] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., ... & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. 10.1038/s41586-019-1373-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Granularity**: annotated `cell_state` and hung under `cholangiocyte_epcam_krt19_high` — these are sub-states of the mature cholangiocyte pole, not separate types[r1]
- **Cluster labels retained as aliases** for cross-paper traceability: `c8` (CXCL8+), `c4`/`c13` (MMP7+)[r1]
- **Isolation bias**: mature ductal cells need harsh digestion, so this pole is likely **under-sampled**; the recovered EPCAM+ pool is enriched for `TROP2int KRT19low/−` cells instead[r1]
- **No proliferation marker**: `MKI67`/`PCNA` only stochastic across the EPCAM+ compartment; `-AFP`[r1]
- **`CXCL8`/`MMP7` interpretation caveat**: these are reported as cluster markers from plate-based mCEL-Seq2 at ~150–200k reads/cell; protein-level confirmation for these two genes is not reported (unlike `TACSTD2`/`FGFR2`/`TM4SF4`/`CLDN1`/`ANXA4`/`WWTR1`, which are IHC-validated)[r1]