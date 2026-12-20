---
id: cd8_t_gzmk_tex_transitional
type: cell_identity
granularity: cell_state
title: GZMK+ Transitional Exhausted CD8+ T Cell (GZMK+ Tex, dominant bridge to terminal Tex)
aliases:
- CD8.c11
- GZMK+ Tex
- GZMK Tex
- transitional Tex
- GZMK+ exhausted CD8 T cell
- bridge Tex
- C5_CD8-GZMK
cl_id: CL:0002056
parent: cd8_t_cell
confused_with:
- cd8_t_exhausted_layn
- cd8_t_precursor_exhausted_texp
- cd8_t_tcf7_stem_like_tex
- cd8_t_tm_gpr183
core_signature:
  rna:
    pos:
    - GZMK
    - PDCD1
    - CXCL13
    - TOX
    - TIGIT
    - TNFRSF9
    lo:
    - ENTPD1
    - LAYN
    - TCF7
    neg:
    - CD4
---

# GZMK+ Transitional Exhausted CD8+ T Cell (GZMK+ Tex, dominant bridge to terminal Tex)

> The **quantitatively dominant bridge** into terminal exhaustion in the pan-cancer T cell atlas (`CD8.c11`): a `GZMK`-retaining, `PDCD1`/`CXCL13`/`TOX`-positive transitional state with the highest STARTRAC pTrans into [[cd8_t_exhausted_layn]] (0.32).

## Contexts

### Homo sapiens · Pan-cancer (tumor / adjacent normal / blood)
- **RNA** (`scRNA`, 397,810 T cells, 316 donors, 21 cancer types; minicluster + Harmony): +GZMK[r1], +PDCD1[r1], +CXCL13[r1], +TOX[r1], +TIGIT[r1], +TNFRSF9[r1], lo:ENTPD1[r1], lo:LAYN[r1], lo:TCF7[r1], -CD4[r1]
- **Cluster label**: `CD8.c11` within the 17 CD8+ metaclusters of the pan-cancer vocabulary; the identity `id` drops the cluster prefix, the original label stays in `aliases`[r1]
- **Pan-cancer frequency**: **~0.02** of CD8+ T cells — one of three rare Tex states (with OXPHOS− Tex and TCF7+ Tex, 0.02 each)[r1]
- **Tissue preference**: **tumor-enriched (OR > 1.5)**, as are all four CD8+ Tex groups and ISG+ CD8+ T[r1]
- **Dominant-bridge quantification** (STARTRAC pTrans, index of transition preference): **0.32 to terminal Tex**, versus **0.15** for `ZNF683+CXCR6+` Trm ([[cd8_t_trm_znf683]]), **0.09** for `GZMK+` early Tem, **0.08** for [[cd8_t_oxphos_low_tex]] and **0.055** for [[cd8_t_tcf7_stem_like_tex]] — a ~2× lead over the P2 Trm route[r1]
- **Pathway assignment**: this state is the penultimate node of **P1** — `Tn → IL7R+ Tm → GZMK+ early Tem → GZMK+ Tem → GZMK+ Tex → terminal Tex`; P1 and P2 (`ZNF683+CXCR6+` Trm → terminal Tex) co-occur within individual tumors but with **cancer-type preference** in path usage — see [[cd8_exhaustion_two_path_trajectory]][r1]
- **Path-distinct TFs**: the late-P1 regulons are `BHLHE40` and `ZBTB32`, against `STAT1`/`IKZF3` for late P2; `TOX`/`RBPJ`/`ETV1` are shared by both paths[r1]
- **Clonotype bookkeeping**: in 11 of 12 strongly TCR-sharing cancer types, terminal Tex shows pTrans with members of both P1 and P2 — i.e. the bridge is corroborated by **clonotype sharing**, not only by trajectory inference[r1]
- **Tumor-reactivity**: GZMK+ Tex is a **pTRT-represented** state (below terminal Tex and TNFRSF9+ Treg, above the ISG+ states); pTRT clonotype ancestry traces to `ZNF683+` Trm and GZMK+ Tex clonotypes — see [[potentially_tumor_reactive_t_cell_ptrt_definition]][r1]
- **ISG+ bridge**: [[cd8_t_isg15]] (`ISG+` CD8) lies between non-exhausted and exhausted cells (pTrans ~0.10 with terminal Tex) and **shares clonotypes** across `ZNF683+CXCR6+` Trm / GZMK+ Tex, ISG+ T and terminal Tex[r1]
- **Expansion / proliferation**: intermediate on the expansion axis and **below 2% tumor proliferation** for the GZMK-memory arm — the proliferative outlier of the CD8 compartment is [[cd8_t_nme1_hyperproliferative]] (~0.48)[r1]
- **Module correlations**: GZMK+ Tex sits in the four-Tex + [[cd4_t_tfh_ifng_th1]] + [[cd4_t_treg_tnfrsf9_activated_hivep1]] correlated module and is **negatively correlated** with `ZNF683+` Trm and GZMK+ Tem; shared TF/gene module is catalogued in [[exhaustion_shared_module_tf_igf_niche]][r1]
- **Immunotyping context**: Tex^hi Trm^lo tumors (C1–C2; nearly half of ESCA and NPC tumors in C1, >half of melanomas in C2) are the composition types in which the Tex arm — including this bridge — dominates — see [[t_cell_immunotype_c1_c8_tex_trm_axis]][r1]

### Homo sapiens · Liver (HCC / treatment-naive, blood vs tumor vs adjacent normal)
- **RNA** (`Smart-Seq2 scRNA + paired scTCR-seq` via TraCeR, 6 treatment-naive HCC patients — 5/6 HBV+; 4,128 post-QC cells, 3,792 paired productive αβ TCRs): the cognate cluster is **`C5_CD8-GZMK`** — +GZMK[r2], +PDCD1[r2], +DUSP4[r2], +TIGIT (modest)[r2], lo:GZMB[r2], lo:GNLY[r2], lo:KLRG1[r2] (cytotoxic-granule genes lower than the effector cluster `C2_CD8-CX3CR1`)[r2]
- **Abundance**: **mean 35.17% of tumor CD8⁺ T cells** — the second largest tumor CD8 fraction after [[cd8_t_exhausted_layn]] (`C4_CD8-LAYN`, 42.6%) and far above the effector-memory cluster (`C2_CD8-CX3CR1`, 7.75%)[r2]
- **TCR-sharing hub (the "dominant bridge" in this cohort too)**: of **61 cross-cluster clone pairs** among CD8 clusters, **30 are `C2`↔`C5`** and **20 are `C5`↔`C4`**, with ≤5 in all other pairings combined → this cluster is the **hub of cross-cluster TCR sharing**, linking the effector-memory entry state to the terminal exhausted state[r2]
- **Pseudotime position**: intermediate between `C2_CD8-CX3CR1` (effector-memory, [[cd8_t_emra_cx3cr1_blood_restricted]]) and `C4_CD8-LAYN` ([[cd8_t_exhausted_layn]]) on the `Monocle 2` trajectory whose origin pole is `C1_CD8-LEF1` ([[t_cd8_naive_lef1]]) — i.e. `C1 → C2 → C5 (this page) → C4`; the ordering is corroborated by `EMBEDDR`, `SCORPIUS` and `TSCAN`[r2]
- **Contrast with the pan-cancer P1 path** [r1]: the path is the same shape (`Tn → GZMK+ memory → GZMK+ Tex → terminal Tex`) but the HCC cohort places the **entry node** at `CX3CR1+` effectors, whereas [r1] enters via `IL7R+` memory/`GZMK+` early Tem — see `contradictions.md`
- **Cohort**: `hcc_infiltrating_t_cell_smartseq2_zheng2017`; `Smart-Seq2` full-length counting (see [[smartseq2_scRNA_seq]])[r2]

## Distinguishing

- **vs [[cd8_t_exhausted_layn]]**: the terminal state is `ENTPD1`-high with `MYO1E/MYO7A` and retained `IFNG`/`GZMB`, and is the pTrans sink (0.32 from here); GZMK+ Tex retains `GZMK` with `lo:ENTPD1/LAYN` — the two form a precursor→endpoint pair rather than parallel subtypes[r1].
- **vs [[cd8_t_precursor_exhausted_texp]]**: the NSCLC/CRC Texp page is `GZMK+ NR4A2+` with **minimal exhaustion** and post-treatment reinforcement; GZMK+ Tex is already `+TOX/+TIGIT/+TNFRSF9/+CXCL13` — i.e. the same GZMK arm placed *downstream*, past the exhaustion commitment. Cohort-context differs (Zheng is treatment-naive pan-cancer)[r1].
- **vs [[cd8_t_tcf7_stem_like_tex]]**: the rare TCF7+ Tex keeps `+TCF7/+CCR7/+SELL` with `lo:HAVCR2/LAG3` and is the stem-like proliferative reserve; GZMK+ Tex is `lo:TCF7` and is the quantitative bridge[r1].
- **vs [[cd8_t_oxphos_low_tex]]**: OXPHOS− Tex is a metabolic-lesion state feeding terminal Tex only weakly (0.08); GZMK+ Tex is transcriptionally `GZMK`-anchored and dominant (0.32)[r1].
- **vs `GZMK+` early Tem / `GZMK+` Tem**: those states are `TNFRSF9`-low and not tumor-enriched; the discriminator is `+PDCD1/+CXCL13/+TOX/+TIGIT/lo:ENTPD1` with tumor enrichment (OR > 1.5)[r1].
- **vs [[cd8_t_cxcl13_exhausted_effector]]**: the TNBC `CXCL13+` exhausted-effector is also `GZMK`-near-100%-positive with a `LAG3/PDCD1/TIGIT/CTLA4/TOX` co-expression core, but it is de-exhaustable under PD-L1 blockade and positively response-associated; GZMK+ Tex is upstream of a terminal sink in treatment-naive pan-cancer data[r1].
- **vs [[cd8_t_exhausted_layn]]**: `LAYN`/`ENTPD1`-high terminal states; this page is `lo:LAYN/ENTPD1` by definition[r1]. In the HCC cohort the pair is directly resolved as `C5_CD8-GZMK` (`-GZMK`-negative counterpart is `C4`) with 20 shared clone pairs and 31% of `C4` clones shared with `C5`[r2].
- **vs [[cd8_t_emra_cx3cr1_blood_restricted]] (HCC, `C2_CD8-CX3CR1`)**: `C2` is `CX3CR1/FCGR3A/FGFBP2`-high with the **highest cytotoxic-granule genes** (`GZMB/GNLY/KLRG1`), while `C5` is `GZMK`-high with `lo:GZMB/lo:GNLY/lo:KLRG1`; they are TCR-sharing partners (30 clone pairs) and sit consecutively on the HCC pseudotime[r2].
- **vs `C1_CD8-LEF1` naive ([[t_cd8_naive_lef1]])**: `C1` is `LEF1/CCR7`-high and blood-dominant with `-GZMK/-PDCD1`; `C5` is tumor-dominant, `+PDCD1/+DUSP4`, and `lo:LEF1`[r2].

## Annotation Pitfalls

- **`GZMK` is not exhaustion-specific**: `GZMK` is the dominant gene of non-exhausted early Tem and Tem memory; without `+PDCD1/+CXCL13/+TOX/+TIGIT` a `GZMK+` cell is a memory/effector-memory cell, not a Tex bridge[r1].
- **pTrans is a STARTRAC transition-preference index, not a velocity measurement**: the 0.32 vs 0.15 ranking comes from clonotype/tissue-transition statistics across a cross-sectional atlas; "bridge" is an inferred role — no lineage tracing or chromatin evidence[r1].
- **Bridge + path usage are confounded with cancer type**: P1 and P2 usage shows cancer-type preference, so an apparent absence of one route in a given tumor can be a cohort-composition effect[r1].
- **Rare-population noise**: at ~0.02 pan-cancer frequency this metacluster is thin in individual samples; per-cancer frequency estimates inherit the sample-size noise that the ANOVA PVE (13.1% for cancer type) describes[r1].
- **Metacluster assignment is shared across ≥80% of cancer types** — the state is a common vocabulary item, not a tumor-specific cluster; conversely, cluster labels `CD8.c11` are internal to Zheng 2021 and must not be used as a cross-cohort identifier[r1].
- **`CXCL13` dropout** in droplet data can move cells between GZMK+ Tex and GZMK+ Tem annotations; call the state on the collective inhibitory-receptor panel[r1].
- **ISG+ and GZMK+ Tex clonotype sharing does not order them**: shared clonotypes across Trm / GZMK+ Tex / ISG+ / terminal Tex indicate relatedness, not a shared pathway order[r1].
- **pTRT membership is a proxy for tumor-reactivity** (clonotype sharing with expanded TILs + high TCR signaling/proliferation); no in vitro antigen validation[r1].
- **The shared TF/gene module is co-variation** (325 genes, 18 TFs across four Tex + TFH/Th1 + TNFRSF9+ Treg), not demonstrated co-regulation; see [[exhaustion_shared_module_tf_igf_niche]][r1].

## References

- [r1] Zheng, L., Qin, S., Si, W., Wang, A., Xing, B., Gao, R., ... & Zhang, Z. (2021). Pan-cancer single-cell landscape of tumor-infiltrating T cells. Science, 374(6574), abe6474. 10.1126/science.abe6474 | year: 2021 | if: 44.7 | weight: 42.2
- [r2] Zheng, C., Zheng, L., Yoo, J.-K., Guo, H., Zhang, Y., Guo, X., ... & Zhang, Z. (2017). Landscape of infiltrating T cells in liver cancer revealed by single-cell sequencing. Cell, 169(7), 1342-1356. 10.1016/j.cell.2017.05.035 | year: 2017 | if: 45.5 | weight: 41

## Notes

- Child state of [[cd8_t_cell]]; **P1 bridge** of [[cd8_exhaustion_two_path_trajectory]] into [[cd8_t_exhausted_layn]].
- Sibling Tex states of the same atlas: [[cd8_t_oxphos_low_tex]], [[cd8_t_tcf7_stem_like_tex]]; the P2 counterpart is [[cd8_t_trm_znf683]]; the ISG+ pre-exhaustion bridge is [[cd8_t_isg15]].
- Cross-cohort homologues: [[cd8_t_precursor_exhausted_texp]] (GZMK+/NR4A2+ precursor pole) and [[cd8_t_cxcl13_exhausted_effector]] (TNBC `CXCL13+` exhausted-effector, de-exhaustable).
- Atlas frame: [[pan_cancer_t_cell_atlas_zheng2021]]; module: [[exhaustion_shared_module_tf_igf_niche]]; pTRT: [[potentially_tumor_reactive_t_cell_ptrt_definition]].
- Method: [[harmony_minicluster_batch_integration]].