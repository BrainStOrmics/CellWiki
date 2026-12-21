---
id: cd8_fabp5_crtam_nerve_enriched_t_cell
type: cell_identity
granularity: cell_state
title: FABP5+ / CRTAM+ CD8+ T Cell (Nerve-Enriched, Tumor-Infiltrating)
aliases: [CD8_FABP5, CD8_CRTAM, CD8_FABP5/CRTAM, FABP5+ CD8 T cell, CRTAM+ CD8 T cell, VS nerve-enriched CD8 T cell]
cl_id: CL:0000625
parent: cd8_t_cell
confused_with: [cd8_t_exhausted_layn, cd8_t_precursor_exhausted_texp, cd8_t_cell, cd8_temra]
core_signature:
  rna:
    pos: [CD8A, CD8B, CD3D, FABP5, CRTAM, NKG7, GZMA, GZMB, GZMK]
    lo: [LAG3, PDCD1, HAVCR2]
    neg: [FOXP3, CD4, MS4A1]
  protein:
    pos: [CD8, CD3]
    neg: [CD4]
---

# FABP5+ / CRTAM+ CD8+ T Cell (Nerve-Enriched, Tumor-Infiltrating)

> The **only** cytotoxic T-cell state significantly **enriched in vestibular schwannoma (VS) versus normal nerve** — `CD8_FABP5` and `CD8_CRTAM` both sit at **~0% in normal nerves**[r1]. Unlike the exhausted CD8 states annotated in other tumors, these VS cytotoxic cells are **NKG7/GZMA/GZMB/GZMK-high but LAG3-low, PDCD1-low, HAVCR2-low**: a **non-exhausted** cytotoxic pool[r1].

## Contexts

### Homo sapiens · Nerve / Cerebellopontine Angle (Vestibular Schwannoma)
- **RNA** (`10x Genomics Chromium 3' scRNA-seq`, 7 sporadic VS + 2 normal great auricular nerves; 83,611 cells; **13,197 T cells, 11 subgroups**): +CD8A[r1], +CD8B[r1], +CD3D[r1], +FABP5[r1], +CRTAM[r1], +NKG7[r1], +GZMA[r1], +GZMB[r1], +GZMK[r1], lo:LAG3[r1], lo:PDCD1[r1], lo:HAVCR2[r1], -FOXP3[r1], -CD4[r1]
- **T-cell panel structure** (11 subgroups): 1 CD4 (`CD4_CD40LG_RMRP`), 7 CD8 (`CD8_CD52`, `CD8_CRTAM`, `CD8_FABP5`, `CD8_GZMK_CD74`, `CD8_GZMK_PACS1`, `CD8_PTGER4`, `CD8_IL7R`), 2 γδ (`Gamma-delta T cell_ZBTB16`, `Gamma-delta T cell_FCER1G`), 1 Treg (`FOXP3/IKZF2/IL2RA/TNFRSF9/ICOS/CD28`, `CTLA4/TIGIT/LAYN`), 1 proliferating (`MKI67/STMN1/HMGB2`)[r1]
- **Enrichment result**: **only `CD8_FABP5` and `CD8_CRTAM` are significantly enriched in VS vs normal nerve** (both ~0% in normal nerves); **no other T subgroup differs** (normal vs VS, or fast vs slow)[r1]
- **Growth axis**: **no T-cell subtype correlates with growth rate**[r1]
- **Checkpoint context**: **PD-L1 is rarely detected on immunocytes** in this cohort, and no correlation of growth with PD-L1 was found[r1]
- **Cytotoxic phenotype**: high `NKG7/GZMA/GZMB/GZMK`, **low** `LAG3/PDCD1/HAVCR2` — i.e. effector-skewed rather than exhausted[r1]
- **Protein**: no protein-level validation for this subset; the mIF arm covered VEGFA/HIF-1α/S100B/SOX9/DPT (see [[mihc_codex]])[r1]

### Homo sapiens · Nerve (normal great auricular nerve)
- **RNA** (`10x scRNA-seq`, N1/N2): *inherits Vestibular Schwannoma* — `CD8_FABP5` and `CD8_CRTAM` are **~0%** of nerve T cells, i.e. essentially absent from the normal nerve baseline[r1]

## Distinguishing

- **vs [[cd8_t_exhausted_layn]]**: exhausted TAM-adjacent CD8 states are `+LAYN/+PDCD1/+HAVCR2/+LAG3` with a terminally exhausted programme; the state here is the opposite pole on those markers (`lo:LAG3`, `lo:PDCD1`, `lo:HAVCR2`) with an intact cytotoxic module[r1].
- **vs [[cd8_t_precursor_exhausted_texp]]**: Texp/progenitor-exhausted cells are defined by `TCF7/PDCD1` co-expression and derive from tumour-specific chronic stimulation; this state carries `FABP5/CRTAM` and lacks the exhaustion markers[r1].
- **vs pan-[[cd8_t_cell]]**: pan-CD8 gating (`CD8A/CD8B/CD3D`, `-CD4/-MS4A1`) is shared; `FABP5`/`CRTAM` plus VS enrichment define the state[r1,r2].
- **vs [[cd8_temra]]**: TEMRA is `CD45RA+`/`-CCR7`/`-SELL`-high; the enrichment axis here is tissue (tumour vs nerve), not differentiation stage — see [[cd45_isoforms]] for why CD45RA calls need protein data[r1].
- **vs [[nk_cell]]**: NK cells lack `CD3D/CD8B`; this state retains `+CD3D`[r1,r2].
- **vs other VS CD8 subgroups** (`CD8_CD52`, `CD8_GZMK_CD74`, `CD8_GZMK_PACS1`, `CD8_PTGER4`, `CD8_IL7R`): these show **no** significant enrichment between normal nerve and VS, and none correlates with growth rate[r1].

## Annotation Pitfalls

- **Enrichment statistics rest on 2 normal nerves**: the "VS-enriched" claim compares 7 tumours against N1/N2 only, and isolated nerve is vulnerable to differential dissociation survivability — a rare nerve-resident CD8 subset could be lost during dissociation rather than absent[r1].
- **`~0%` is a proportion statement**: with 13,197 T cells across 11 subgroups, low-frequency subgroups have few cells; absence in the normal arm is not proof of biological absence[r1].
- **Non-exhausted ≠ non-tumor-reactive**: `lo:PDCD1/lo:HAVCR2/lo:LAG3` argues against the canonical exhaustion module, but no antigen-specificity or functional (killing) assay was performed, and `NKG7/GZMB`-high does not by itself prove an effector state[r1].
- **`FABP5` is not T-cell-exclusive**: FABP5 is a lipid-binding protein expressed in epithelia, endothelia and myeloid cells; `CRTAM` is also an activation-induced adhesion molecule on NK/NKT cells — always gate with `+CD3D/+CD8A/+CD8B` and `-NKG7-only/-CD4`[r1].
- **Do not over-read the checkpoint data**: PD-L1 was rarely detected on immunocytes, so the "non-exhausted" reading is supported by `PDCD1/HAVCR2/LAG3` transcript level alone, not by PD-L1/PD-1 protein staining[r1].
- **No growth-rate signal**: this state must not be used as a growth biomarker — the deconvolution growth model used only Schwann_VEGFA, Schwann_SCN7A and Macrophage_CXCL3_CXCL2_CXCL8 (see [[vs_growth_rate_bulk_deconvolution_signature]])[r1].

## References

- [r1] Huo, Z., et al. (2024). Single-cell transcriptomes reveal the heterogeneity and microenvironment of vestibular schwannoma. Neuro-Oncology, 26(3), 444-457. 10.1093/neuonc/noad201 | year: 2024 | if: 16.4 | weight: 15.4
- [r2] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7

## Notes

- Canonical Cell Ontology anchor: `CL:0000625`. Modelled as a `cell_state` of [[cd8_t_cell]] (`parent: cd8_t_cell`); `CD8_FABP5` and `CD8_CRTAM` are merged here because they are the **only** two VS-enriched CD8 subgroups and share the non-exhausted cytotoxic phenotype. Split if a future source separates them functionally.
- **Synthesis position**: VS tumour-infiltrating CD8 cells are **not** exhausted — the contrasting KB states are [[cd8_t_exhausted_layn]] and [[cd8_t_precursor_exhausted_texp]] from carcinoma contexts; the difference may reflect VS's low PD-L1 expression and slow, non-ulcerated growth.
- **Cohort context**: [[vestibular_schwannoma_sporadic_cohort_huo2024]]; platform [[scrna_10x_3p]]; validation arm [[mihc_codex]].