---
id: cd4_t_ccr8_treg
type: cell_identity
granularity: cell_state
title: CCR8+ Activated Regulatory T Cell (CCR8+ Treg, TNFRSF4/18hi)
aliases:
- CCR8+ Treg
- CD4T_CCR8_Treg
- CCR8+ activated Treg
- CCR8-positive Treg
- TNFRSF4+ TNFRSF18+ Treg
- CCR8+ FOXP3+ Treg
cl_id: CL:0000815
parent: cd4_treg
confused_with:
- cd4_treg
- cd4_treg_tnfrsf9
- cd4_t_treg_proliferating
- cd4_t_cxcl13_th1_tfh_mixed
core_signature:
  rna:
    pos:
    - CCR8
    - TNFRSF4
    - TNFRSF18
    - FOXP3
    - IL2RA
    - CTLA4
    lo:
    - IL7R
    neg:
    - CD8A
    - MKI67
---

# CCR8+ Activated Regulatory T Cell (CCR8+ Treg, TNFRSF4/18hi)

> The most strongly immunosuppressive Treg state of the neoadjuvant NSCLC landscape: `CCR8+` with `TNFRSF4`(OX40)/`TNFRSF18`(GITR)-high and `FOXP3`/`IL2RA`/`CTLA4`-high; clonally expanded, enriched in the worst-prognosis TIME archetype (TIME-Treg), and the anchor of the **anti-CCR8 + anti-PD-1** combination rationale.

## Contexts

### Homo sapiens · Lung (NSCLC / neoadjuvant anti-PD-1 + platinum chemotherapy)
- **RNA** (`10x 5' scRNA + paired scTCR-seq`, 234 NSCLC patients, 1,254,749 CD45+ immune cells, 51 immune subtypes): +CCR8[r1], +TNFRSF4[r1], +TNFRSF18[r1], hi:FOXP3[r1], hi:IL2RA[r1], hi:CTLA4[r1], -CD8A[r1], -MKI67[r1]
- **Three-way Treg split of the cohort** (this page is the most activated pole):
  - **`CCR8⁻` Treg** — higher in **TIME-Teff**; medium `FOXP3`/`IL2RA`/`CTLA4`/`TNFRSF9` → the resting/less-activated comparator arm[r1]
  - **`CCR8⁺` Treg** (this page) — higher in **TIME-Treg**; `CCR8` + `TNFRSF4` + `TNFRSF18` + `FOXP3^hi`/`IL2RA^hi`/`CTLA4^hi` → **highest immunosuppressive potential** of the three[r1]
  - **[[cd4_t_treg_proliferating]]** — `MKI67^hi STMN1^hi` with `TNFRSF4/18` and `CCR8` only **medium**; also enriched in TIME-Treg[r1]
- **Sub-state heterogeneity**: a **`CXCR3+` Th1-like Treg** subset overlaps this cluster — i.e. `CCR8+` Tregs are not uniformly Th2-like; the `CXCR3+` fraction co-occurs with the `CXCR3+` Th1-like conventional CD4 state ([[cd4_t_cxcl13_th1_tfh_mixed]] in this cohort is `PDCD1^hi IFNG^hi DUSP4^hi`)[r1]
- **TIME-subtype distribution**: enriched in **TIME-Treg** (NMF rank=5 archetypes; n=31; **MPR 6.5%** — the lowest of the five; **worst RFS**) — see [[time_subtype_classification_nmf5]][r1]
  - TIME-Treg is additionally high for Tex and Th1-like CD4 — i.e. CCR8+ Treg abundance marks an archetype in which the CD8 arm is simultaneously exhausted[r1]
- **Clonal expansion**: **1,672 expanded `CCR8+` Treg clonotypes** across the 214 patients with high-quality TCR data (expansion = ≥3 cells per identical TCRα+β clonotype); clonotype numbers and degree of expansion are both higher in TIME-Treg — see [[ccr8_treg_clonal_expansion_risk]]; method: [[scrna_tcr_10x_5p_paired]][r1]
- **Prognostic association**:
  - **Univariate Cox (RFS, n=159, median follow-up 19.48 mo)**: the **number of expanded `CCR8+` Treg clonotypes** — not the number of Tex-relevant clonotypes — is associated with **increased recurrence risk**; cutoff **≥9 expanded clonotypes** (upper quartile) splits Treg-hi vs Treg-low non-MPR patients (42 vs 51)[r1]
  - **Proportion of `CCR8+` Tregs within all Tregs** is likewise a recurrence risk factor[r1]
  - Contrast the strongest *protective* metric of the same cohort: `Texp%` of Tex-relevant CD8+ cells, **HR 0.49 per 10% increase** — see [[texp_fraction_prognostic_axis]][r1]
- **In situ validation (mIF)**: 3 TIME-Teff vs 3 TIME-Treg patients × 5 regions, 6-colour mIF (`CD21 / DC-LAMP / FOXP3 / CCR8` + CD8) → **↑ `FOXP3+CCR8+` cell density** and **↑ `FOXP3+CCR8+/total FOXP3+` ratio** in TIME-Treg; quantified with HALO[r1]
- **In situ validation (IHC)**: `CCR8` IHC in n=29 → higher `CCR8+` cells per lymphocyte ratio in **non-MPR patients with high Treg infiltration** (Treg-hi non-MPR)[r1]
- **Paired pre-treatment biopsy (FFPE, n=20)**: the **highest pre-treatment `CCR8+` Treg** signal is found in **Treg-hi non-MPR** patients — the only pre-treatment sequencing-free window into this state in the cohort (no routine pre-treatment scRNA biopsies)[r1]
- **Architectural framing**: Treg-hi non-MPR spans **all five** TIME subtypes, not only TIME-Treg, and has the **lowest `Texp%`** of all strata; both non-MPR groups converge on reduced `Texp%` — see [[ccr8_treg_clonal_expansion_risk]][r1]
- **Therapeutic rationale (stated, not tested)**: because `CCR8+` Tregs are the dominant immunosuppressive arm and are clonally expanded, the authors propose **anti-CCR8 + anti-PD-1** combination therapy; no in vivo depletion or blocking experiment was performed in this study[r1]

## Distinguishing

- **vs [[cd4_treg]] (resting/lineage level)**: the lineage anchor is `+FOXP3/+IL2RA/+CTLA4` with `lo:IL7R/CD127`; this page adds the activation/chemokine-receptor axis **`+CCR8 / +TNFRSF4 / +TNFRSF18`**, which is what separates the activated tumour pole from the `CCR8⁻` Treg arm of the same cohort[r1].
- **vs [[cd4_treg_tnfrsf9]]**: both are activated tumour-Treg states with `FOXP3/IL2RA/CTLA4`-high and tumour enrichment, but the CRC/LARC `TNFRSF9`(4-1BB)+ state is defined by `TNFRSF9` and is `lo:KLRB1/lo:IL7R`; in the NSCLC atlas the discriminative axis among Treg subtypes is **`CCR8`**, and `TNFRSF9` is reported as *medium* in the `CCR8⁻` arm rather than as the subtype anchor — the two are homologous activated Treg poles anchored on different markers, so always report which marker defines the call[r1].
- **vs [[cd4_t_treg_proliferating]]**: the proliferating Treg is `MKI67^hi STMN1^hi` with only medium `CCR8`/`TNFRSF4`/`TNFRSF18`; this page excludes cycling cells (`-MKI67`) by signature and is defined by maximal `CCR8`/`TNFRSF4/18`[r1].
- **vs `CCR8⁻` Treg (same cohort)**: `CCR8⁻` is higher in TIME-Teff with medium `FOXP3/IL2RA/CTLA4/TNFRSF9`; the `CCR8+` arm is higher in TIME-Treg with `FOXP3^hi/IL2RA^hi/CTLA4^hi`[r1].
- **vs [[cd4_t_cxcl13_th1_tfh_mixed]]**: `CXCR3+` Th1-like Treg overlaps this cluster, but the Th1-like *conventional* CD4 state is `FOXP3-`, `PDCD1^hi IFNG^hi DUSP4^hi` — gate on `FOXP3` before invoking the Th1-like label[r1].
- **vs [[cd8_t_exhausted_layn]]**: `CTLA4`/`TIGIT` are shared between activated Tregs and exhausted CD8 cells; the split is `+FOXP3/+CD4` versus `+CD8A/+CD8B/+CXCL13`[r1].

## Annotation Pitfalls

- **`CCR8` is low-abundance in droplet data**: `CCR8` is a 7-transmembrane receptor transcript with weak capture in 10x 5′ libraries; the `CCR8+`/`CCR8⁻` Treg boundary was resolved at the subtype level and corroborated by **protein** (mIF/IHC), so a single `CCR8-` transcript call should not demote a cell — require the co-panel `+TNFRSF4/+TNFRSF18/+FOXP3^hi/+IL2RA^hi/+CTLA4^hi` (see [[scrna_10x_5p]]).
- **Transcript–protein concordance is the point here, and it is protein-anchored**: the `FOXP3+CCR8+` mIF result and the `CCR8` IHC result are the primary in situ evidence; the mIF subset is small (3 vs 3 patients × 5 regions), and the IHC cohort is n=29.
- **Pre-treatment inference has a single window**: only **20 paired pre-treatment FFPE** biopsies were available, for `CCR8` IHC alone; there is **no pre-treatment scRNA-seq**, so "pre-treatment CCR8+ Tregs are highest in Treg-hi non-MPR" rests on IHC, not on transcriptomes.
- **The clonotype cutoff is data-derived and post hoc**: `≥9` expanded `CCR8+` Treg clonotypes is the **upper quartile** of the cohort, chosen on the same data used for the Cox association; it is not an externally validated threshold.
- **Clonal expansion count depends on TCR capture depth**: the 214-patient TCR subset (of 334 followed) is a filtered subset, and "≥3 cells/identical TCRα+β clonotype" is sensitive to sequencing depth and to the number of T cells recovered per sample (see [[scrna_tcr_10x_5p_paired]]).
- **Univariate-only**: `# expanded CCR8+ Treg clonotypes` and `proportion of CCR8+ Treg in Tregs` are reported as **univariate** Cox associations; the reported multivariate model establishes `Texp%` and pathological response rate as independent, not the Treg metrics.
- **TIME-subtype proportions are NMF compositions**, not absolute densities: enrichment of `CCR8+` Treg in TIME-Treg comes from a rank=5 NMF on immune-subtype proportion vectors over 222 patients with ≥500 immune cells — small subtypes carry disproportionate weight (see [[time_subtype_classification_nmf5]]).
- **Anti-CCR8 rationale is inferred, not tested**: no anti-CCR8 depletion/blocking experiment, no mouse model, no survival benefit demonstration; the claim is that the state is (i) the most immunosuppressive transcriptionally and (ii) clonally expanded and risk-associated.
- **`CCR8` is not exclusively Treg-restricted at protein level**: `CCR8` can be expressed by some activated conventional CD4/CD8 T cells and by tumour cells in other settings — the mIF gate here is explicitly `FOXP3+CCR8+`, so `CCR8+` alone must never be used as a Treg gate.
- **Histologic and temporal composition of the cohort**: EGFR-mutant/ALK-rearranged LUAD excluded; from Feb 2023 only LUAD was sequenced; LUSC mainly contributes response-rate documentation; 245 LUSC vs 89 LUAD in the followed cohort — Treg-high strata may be unevenly distributed across histology.
- **Treatment confound**: all sequencing is post-treatment (2–4 cycles anti-PD-1 + platinum, surgery 4–12 wk after last dose); whether `CCR8+` Treg expansion is treatment-induced, treatment-selected or pre-existing cannot be separated without pre-treatment sequencing.
- **Small strata**: TIME-Treg n=31 with only 6.5% MPR; Treg-hi vs Treg-low non-MPR splits 42 vs 51 patients — subgroup survival estimates are under-powered.

## References

- [r1] Liu, Z., et al. (2025). A single-cell atlas reveals immune heterogeneity in anti-PD-1-treated non-small cell lung cancer. Cell. 10.1016/j.cell.2025.03.018 | year: 2025 | if: 45.5 | weight: 45

## Notes

- Child state of [[cd4_treg]]; the activated pole of the three-way Treg split (`CCR8⁻` Treg / `CCR8⁺` Treg / [[cd4_t_treg_proliferating]]) of [[nsclc_neoadjuvant_anti_pd1_atlas_liu2025]].
- Defined the **TIME-Treg** archetype (lowest MPR 6.5%, worst RFS) of [[time_subtype_classification_nmf5]]; the risk axis built on this state is [[ccr8_treg_clonal_expansion_risk]], and its protective counterweight is [[texp_fraction_prognostic_axis]].
- **Therapeutic anchor**: stated rationale for anti-CCR8 + anti-PD-1 combination — `CCR8` is proposed as the most selective surface target on tumour-infiltrating activated Tregs; no experimental validation in this study.
- Clonality/TCR methodology: [[scrna_tcr_10x_5p_paired]].
- Cross-cohort partner reading: the CRC/LARC `TNFRSF9`(4-1BB)+ activated Treg [[cd4_treg_tnfrsf9]] and the CRLM `c27_CD4_Treg-CTLA4` (`+CCR8/+CTLA4/+LAYN/+TIGIT`) state describe the *same activated tumour-Treg pole* on different anchor markers — merge on the marker panel, not on the cluster name.