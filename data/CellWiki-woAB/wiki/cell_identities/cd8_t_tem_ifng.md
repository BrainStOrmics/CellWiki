---
id: cd8_t_tem_ifng
type: cell_identity
granularity: cell_state
title: IFNG+ Effector Memory CD8+ T Cell (CD8-Tem-IFNG)
aliases: [CD8-Tem-IFNG, IFNG+ CD8 Tem, IFNG-high effector memory CD8 T cell, IFNgamma+ CD8+ T cell]
cl_id: CL:0000908
parent: cd8_t_cell
confused_with: [cd8_t_temra_cx3cr1, cd8_t_exhausted_layn, cd4_treg_klrb1]
core_signature:
  rna:
    pos: [IFNG, CD69, GZMH, GZMK, HLA-DRA, CD8A, CD3D]
    lo: [CCR7, TCF7]
    neg: [LAYN]
  protein:
    pos: [CD8, IFNG, CD69]
---

# IFNG+ Effector Memory CD8+ T Cell (CD8-Tem-IFNG)

> Tumor-infiltrating `IFNG`-high effector-memory CD8+ T cell arrested in an activated, AP-1 (`JUN/JUNB/FOS`)-driven effector state; the **effector apex** of the LARC CD8+ trajectory and the leading cell of the effector/pro-inflammatory TME module [[tme_program_effector_module_cm2]].

## Contexts

### Homo sapiens · Rectum (LARC / treatment-naive → nCT, nRT, TNT)
- **RNA** (`10x 5' scRNA + scTCR-seq`, 619,635 cells, paired pre/post): hi:IFNG[r1], +CD69[r1], +GZMH[r1], +GZMK[r1], +HLA-DRA[r1], +CD8A[r1], +CD3D[r1], lo:CCR7[r1], lo:TCF7[r1], -LAYN[r1]
- **Transcription factors**: +JUNB[r1], +FOS[r1]; **active regulons** `JUN` / `JUNB` / `FOS` correlated with `IFNG` expression — AP-1 axis as the activity driver[r1]
- **Tissue distribution**: tumor-infiltrating (TME) rather than peripheral blood[r1]
- **Treatment dynamics**: **↓ post-nRT**, **↑ post-TNT** (unchanged/suppressed after nCT); the rebound mirrors the total CD8+ T compartment and is interpreted as **recruitment/retention**, not local expansion, because proliferation signatures fell globally post-therapy[r1]
- **Response association**: higher frequency in **CR vs non-CR** post-TNT; frequency **positively correlated with tumor shrinkage**[r1]
- **Longitudinal (paired Pre / nRT / TNT, n=4)**: dips post-nRT, then rebounds **above baseline** post-TNT[r1]
- **Differentiation (scVelo 'dynamical' velocity)**: **arises from [[cd4_t_tem_cxcr4]]** (`CD8-Tem-CXCR4`) and **differentiates toward [[cd8_t_exhausted_layn]]** (`CD8-Tex-CXCL13`) — an effector state on the road to exhaustion[r1]
- **Recruitment source (TCR sharing)**: shares clones with blood **[[cd8_t_temra_cx3cr1]]**, **[[cd8_t_tm_gpr183]]** and **[[cd8_nk_like_tyrobp]]**; shared clone number/size **↓ post-nRT** (radiation lymphodepletion) and **↑ post-TNT**, with the highest proportion of *newly emergent* IFNG+CD8+Tem-related clones post-TNT[r1]
- **Module membership**: leading cell of [[tme_program_effector_module_cm2]] (effector/pro-inflammatory, with cDC1-CLEC9A); down post-nCT, up post-TNT, higher module score → better CRC survival (TCGA)[r1]
- **Spatial** (`Stereo-seq`; `mIF` CD8 / CD31 / DARC-ACKR1 / IFNG / CD69): IFNG+CD8+ density ↑ post-TNT and in CR; **shortened ACKR1+CD31+EC–IFNγ+CD8+ distance** post-TNT with more IFNγ+CD8+ T inside the 20 µm interaction window (vs 100–150 µm control)[r1]
- **Niche**: receptor–ligand analysis places [[endothelial_ackr1_hev_like]] as its strongest interaction partner, feeding the [[ifng_endothelial_feedforward_antigen_presentation]] loop[r1]

### Homo sapiens · Peripheral Blood (LARC / TNT, systemic readout)
- **RNA** (`PBL 5' scRNA` + in-house `PBMC bulk RNA-seq`): IFNG signaling elevated in PBL immune cells post-TNT, especially CR vs pre; see [[peripheral_blood_ifng_signature_baseline]][r1]
- **External validation**: GSE94104 LARC pre/post TNT reproduces the IFNG-pathway increase[r1]

## Distinguishing

- **vs [[cd8_t_temra_cx3cr1]]**: the Temra subset is `CX3CR1+` terminally differentiated and **blood-resident**, and is the clonal *partner* of this cell, not the same state; CD8-Tem-IFNG is tumor-infiltrating, `CD69+`, and `IFNG`-dominated[r1].
- **vs [[cd8_t_exhausted_layn]]**: `CD8-Tex-CXCL13` is the **downstream** state on the same scVelo trajectory with `+LAYN/+CXCL13/+PDCD1` and `lo:IFNG`; CD8-Tem-IFNG is `hi:IFNG` and `-LAYN`. Exhaustion marker expression in tumor CD8+ T cells **falls post-TNT**, i.e. the axis can be pushed either way[r1].
- **vs [[cd4_t_tem_cxcr4]]**: the velocity **predecessor**; `CXCR4+` Tem lacking the `IFNG`-high/`CD69`/`GZMH` effector apex[r1].
- **vs [[cd4_treg_klrb1]]**: the `KLRB1+` Treg context — its expansion tracks the opposite treatment arms (↓ post-TNT) and it is `+FOXP3`, `-CD8A`[r1].
- **vs cDC1-CLEC9A**: module partner in [[tme_program_effector_module_cm2]] but a myeloid antigen-presenting cell, not a T cell[r1].

## Annotation Pitfalls

- **`IFNG` is a short-lived transcript** with high dropout in 10x 5' scRNA-seq; gate on the collective effector panel (`CD69`/`GZMH`/`GZMK`/`HLA-DRA`) plus `IFNG` rather than on `IFNG` alone[r1].
- **`CD69` is not a residency-exclusive marker here**: in this cohort it marks recent activation and co-occurs with blood-shared TCR clones; do not infer tissue-residency from `CD69` alone[r1].
- **`GZMK` overlaps the precursor-exhausted state** (`GZMK+/NR4A2+`): `HLA-DRA`+`IFNG`-hi with `-LAYN` separates this state from Tex-precursor CD8+ cells[r1].
- **Direction of "increase" is not proliferation**: post-TNT increases are attributed to recruitment/retention because proliferation fell across cell types; a spatial snapshot cannot by itself separate the two[r1].
- **Associational coupling**: the CD8-Tem-IFNG ↔ ACKR1+EC interaction is receptor–ligand and spatial proximity evidence with limited experimental depth; causality is supported only indirectly via HUVEC / SVEC4-10 models (see [[ifng_endothelial_feedforward_antigen_presentation]])[r1].
- **Small response strata**: CR vs non-CR post-TNT comparison rests on a small number of patients; treat the shrinkage correlation as hypothesis-generating[r1].
- **Cluster label reuse**: labels such as `CD8-Tem-IFNG` are cohort-internal names — the identity `id` must stay marker-based (`cd8_t_tem_ifng`)[r1].

## References

- [r1] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3

## Notes

- Child state of [[cd8_t_cell]]; sits on the trajectory [[cd4_t_tem_cxcr4]] → **cd8_t_tem_ifng** → [[cd8_t_exhausted_layn]].
- Leading member of [[tme_program_effector_module_cm2]]; the T-cell side of the [[ifng_endothelial_feedforward_antigen_presentation]] loop together with [[endothelial_ackr1_hev_like]].
- Its peripheral readout is summarized in [[peripheral_blood_ifng_signature_baseline]]; the Treg counterweight is [[cd4_treg_tnfrsf9]] via [[cd8_treg_ratio_tnt_response_axis]].
- Cohort frame and treatment arms: [[larc_total_neoadjuvant_therapy_gao2025]].