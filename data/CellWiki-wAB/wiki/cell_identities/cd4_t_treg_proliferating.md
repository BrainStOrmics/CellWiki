---
id: cd4_t_treg_proliferating
type: cell_identity
granularity: cell_state
title: Proliferating Regulatory T Cell (MKI67hi STMN1hi, CCR8-medium)
aliases:
- Proliferating Treg
- CD4T_Treg_Proliferating
- cycling Treg
- MKI67+ Treg
- STMN1+ Treg
cl_id: CL:0000815
parent: cd4_treg
confused_with:
- cd4_treg
- cd4_t_ccr8_treg
- cd4_treg_tnfrsf9
core_signature:
  rna:
    pos:
    - MKI67
    - STMN1
    - FOXP3
    - IL2RA
    - CTLA4
    lo:
    - CCR8
    neg:
    - CD8A
---

# Proliferating Regulatory T Cell (MKI67hi STMN1hi, CCR8-medium)

> Actively cycling Treg state of the neoadjuvant NSCLC landscape: `MKI67`/`STMN1`-high on a Treg backbone, with only **medium** `TNFRSF4`/`TNFRSF18` and **medium** `CCR8` — the proliferative compartment rather than the maximally immunosuppressive one.

## Contexts

### Homo sapiens · Lung (NSCLC / neoadjuvant anti-PD-1 + platinum chemotherapy)
- **RNA** (`10x 5' scRNA + paired scTCR-seq`, 234 NSCLC patients, 1,254,749 CD45+ immune cells, 51 immune subtypes): hi:MKI67[r1], hi:STMN1[r1], +FOXP3[r1], +IL2RA[r1], +CTLA4[r1], lo:CCR8[r1], -CD8A[r1]
- **Activation profile**: `TNFRSF4`(OX40)/`TNFRSF18`(GITR) and `CCR8` are **medium** — explicitly intermediate between the resting `CCR8⁻` Treg arm and the maximal [[cd4_t_ccr8_treg]] arm[r1]
- **`CXCR3+`**: this state carries `CXCR3`, placing it with the Th1-like-skewed Treg fraction rather than a purely Th2-like one[r1]
- **Cluster label**: `CD4T_Treg_Proliferating`; the identity `id` drops the cluster prefix, the original label is kept in `aliases`[r1]
- **TIME-subtype distribution**: enriched in **TIME-Treg** (NMF rank=5 patient archetypes; n=31; **MPR 6.5%**, worst RFS) alongside [[cd4_t_ccr8_treg]] — see [[time_subtype_classification_nmf5]][r1]
  - TIME-Treg is simultaneously high for Tex/terminal Tex and for the `CXCL13+` Th1-like conventional CD4 state ([[cd4_t_cxcl13_th1_tfh_mixed]])[r1]
- **Relationship to the Treg clonal-expansion axis**: cycling Treg-frequency enrichment in TIME-Treg is reported alongside the expanded `CCR8+` Treg clonotype finding (**1,672 clonotypes** in 214 patients with high-quality TCR) and the Treg-hi non-MPR stratum — see [[ccr8_treg_clonal_expansion_risk]][r1]
  - Note the separate denominator argument: **proportion of `CCR8+` Tregs in all Tregs** is the reported recurrence risk factor, not the cycling fraction itself[r1]
- **No dedicated prognostic metric**: no Cox/RFS or ROC association is reported for this state individually; the reported recurrence predictors are `Texp%` of Tex-relevant CD8+ cells ([[texp_fraction_prognostic_axis]]) and the `CCR8+` Treg clonotype/ratio metrics[r1]
- **In situ status**: the mIF panel (`CD21 / DC-LAMP / FOXP3 / CCR8` + CD8) and the IHC panel (`CD8 / PD-L1 / CD20 / CD68 / CCR8 / cytokeratin / α-SMA`) do **not** resolve a proliferation marker (no Ki-67 staining reported), so this state has **no protein-level validation** in the cohort[r1]
- **Cohort caveats**: post-treatment resections only; EGFR-mutant/ALK-rearranged LUAD excluded; from Feb 2023 only LUAD was sequenced[r1]

## Distinguishing

- **vs [[cd4_treg]] (resting/lineage level)**: the lineage gate is `+FOXP3/+IL2RA/+CTLA4` with `lo:IL7R`; this page adds the cell-cycle program **`hi:MKI67 / hi:STMN1`** on that backbone[r1].
- **vs [[cd4_t_ccr8_treg]]**: the activated CCR8+ state is `FOXP3^hi IL2RA^hi CTLA4^hi` with **high** `TNFRSF4`/`TNFRSF18`/`CCR8`; this page has only **medium** `CCR8`/`TNFRSF4`/`TNFRSF18` — gate the two apart on the cell-cycle program versus the activation/chemokine-receptor axis, not on `FOXP3` (both are `FOXP3+`)[r1].
- **vs [[cd4_treg_tnfrsf9]]**: the CRC/LARC 4-1BB+ activated Treg is anchored on `TNFRSF9` (4-1BB) and is tumour-enriched with `lo:KLRB1`; the NSCLC axis separating Treg substates is `CCR8`/`TNFRSF4`/`TNFRSF18`, and cycling cells are a distinct cluster here — different anchor markers for the same lineage, so never map one cluster label onto the other[r1].
- **vs proliferating CD8 states (e.g. proliferating Tex)**: shared `MKI67`/`STMN1` cell-cycle genes; separation is entirely on lineage (`+FOXP3/+IL2RA/+CD4` vs `+CD8A/+CD8B`) and on the exhaustion panel[r1].
- **Cycling ≠ activation**: `MKI67` marks division, not suppressive potency; a `MKI67+` cell here is *not* by definition the most immunosuppressive Treg of the cohort — that claim is made for the `CCR8+`/`TNFRSF4/18`-high state[r1].

## Annotation Pitfalls

- **Cell-cycle genes dominate clustering**: `MKI67`/`STMN1` (and other proliferation genes) can pull cycling Tregs, cycling conventional CD4 and cycling CD8 into a shared "proliferating" neighbourhood in Leiden clustering — always re-gate on the lineage markers before accepting a cycling Treg call (see [[scrna_10x_5p]]).
- **"Medium CCR8" is a relative statement**: the `CCR8` level of this cluster was assigned relative to the `CCR8⁻` and `CCR8⁺` Treg arms within the same atlas; it is not an absolute intensity threshold and is not comparable across cohorts or platforms.
- **No protein validation and no in situ proliferation stain**: neither the 6-colour mIF (`CD21/DC-LAMP/FOXP3/CCR8`+CD8) nor the IHC panel includes Ki-67, so this state remains transcript-level only in the cohort.
- **Small-cluster instability**: proliferating states are inherently rare and are the first to be lost to doublet removal (Scrublet) and to QC filters; a low per-sample cell count makes the TIME-Treg enrichment statement sensitive to the ≥500-cell-per-patient inclusion rule for the NMF.
- **`FOXP3` and `IL2RA` dropout in cycling cells**: elevated transcriptional output in cycling cells can dilute normalisation of individual transcripts; rely on the `+MKI67/+STMN1` plus `+CTLA4`/`+TNFRSF18` combination rather than `FOXP3` intensity alone.
- **No survival association reported**: absence of a reported hazard ratio for this state must not be read as absence of a biological effect — the survival analyses were run on `Texp%`, clonotype counts and Treg-cell proportions, not per-subtype on cycling Tregs.
- **`CXCR3+` does not make it a Th1-like conventional CD4 cell**: `CXCR3` marks a Th1-skewed Treg fraction; gating on `FOXP3` is mandatory before applying the Th1-like label (see [[cd4_t_cxcl13_th1_tfh_mixed]] for the conventional counterpart).
- **Composition versus proliferation**: in a cross-sectional atlas the presence of cycling cells is a snapshot of the cell-cycle state at resection; it cannot establish whether the expansion is local or recruited, and post-treatment timing (surgery 4–12 wk after the last anti-PD-1 dose) is not standardised.

## References

- [r1] Liu, Z., et al. (2025). A single-cell atlas reveals immune heterogeneity in anti-PD-1-treated non-small cell lung cancer. Cell. 10.1016/j.cell.2025.03.018 | year: 2025 | if: 45.5 | weight: 45

## Notes

- Child state of [[cd4_treg]]; the cycling member of the three-way Treg split (`CCR8⁻` Treg / [[cd4_t_ccr8_treg]] / `CD4T_Treg_Proliferating`) of [[nsclc_neoadjuvant_anti_pd1_atlas_liu2025]].
- TIME-Treg-enriched together with [[cd4_t_ccr8_treg]] — see [[time_subtype_classification_nmf5]] for the archetype definitions and the MPR/RFS strata.
- Treg risk axis: [[ccr8_treg_clonal_expansion_risk]]; clonality methodology: [[scrna_tcr_10x_5p_paired]].
- If a cross-cohort proliferating-Treg label is needed, keep the marker panel in the claim: this state is anchored on `hi:MKI67/hi:STMN1` + the Treg backbone, not on `CCR8` or `TNFRSF9`.