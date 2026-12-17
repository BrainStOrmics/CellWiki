---
id: cd8_t_isg15
type: cell_identity
granularity: cell_state
title: ISG15+ Interferon-Stimulated CD8+ T Cell (CD8T_ISG15)
aliases:
- CD8T_ISG15
- ISG15+ CD8 T cell
- IFN-stimulated CD8 T cell
- ISG-high CD8 T cell
- interferon-responsive CD8 state
- cd8_t_isg_interferon_stimulated_state
- CD8+ IFN-Stimulated (TISG) T Cell State (cluster c5; ISG/IFN-response signature)
- TISG
- CD8 TISG
- CD8.c5
- c5
- interferon-stimulated CD8 T cell state
- ISG+ CD8 T cell (Chu)
- IFN-response CD8 state
cl_id: CL:0000625
parent: cd8_t_cell
confused_with:
- cd8_t_cell
- cd8_t_precursor_exhausted_texp
- cd8_nk_like_fgfbp2_cytotoxic
- cd8_t_tstr_hspa1a_stress_response
- cd8_t_senescent_tsen_state
- cd8_t_exhausted_layn
core_signature:
  rna:
    pos:
    - ISG15
    - IFIT2
    - IFIT3
    - CD8A
    - CD3D
    - IFIT1
    lo:
    - CXCL13
    neg:
    - CD4
---

# ISG15+ Interferon-Stimulated CD8+ T Cell (CD8T_ISG15)

> An **interferon-responsive state** rather than a differentiation stage: CD8+ T cells carrying the type-I IFN transcriptional program (`ISG15`, `IFIT2`, `IFIT3`-high) on a CD8 T-cell backbone, present across the neoadjuvant NSCLC immune landscape.

## Contexts

### Homo sapiens · Lung (NSCLC / neoadjuvant anti-PD-1 + platinum chemotherapy)
- **RNA** (`10x 5' scRNA + paired scTCR-seq`, 234 NSCLC patients, 1,254,749 CD45+ immune cells, 51 immune subtypes): hi:ISG15[r1], hi:IFIT2[r1], hi:IFIT3[r1], +CD8A[r1], +CD3D[r1], -CD4[r1]
- **Cluster label**: `CD8T_ISG15` within the 24 resolved T/NK subtypes; the identity `id` drops the cluster prefix and the original label is kept in `aliases`[r1]
- **`GZMK` is variable in this state**: unlike the `GZMK`-anchored effector-memory and precursor-exhausted clusters, the ISG15+ cluster is not defined by `GZMK` — its identity rests on the IFN-stimulated gene program[r1]
- **Distribution**: the state is present in the TIME landscape but is **not** one of the reported drivers of the NMF rank=5 archetype separation — the reported TIME-Teff/TIME-Treg axes are carried by MAIT ([[cd8_t_mait_klrb1]]), Trm ([[cd8_t_trm_znf683]]), effector-memory `GZMK+NR4A1+`, and the `CXCL13+` Tex continuum — see [[time_subtype_classification_nmf5]][r1]
- **Position relative to the exhaustion axis**: the cohort's exhausted states (Tex, terminal Tex) are defined by `CXCL13` + `PDCD1` + `TOX` + `CTLA4` + `HAVCR2` + `TIGIT` + `LAYN`, with terminal Tex uniquely `ENTPD1+ LAYN^hi`; `ISG15+` is a separate, IFN-driven program that is **not** defined by `CXCL13` — the ISG state and the exhaustion continuum must not be conflated[r1]
- **Position relative to the NK/NK-like cytotoxic arm**: the PDCD1⁻ cytotoxic axis of this atlas comprises [[nk_fgfbp2_cd16hi_cytotoxic]], [[nk_cd56bright_cd16low]] and [[cd8_nk_like_fgfbp2_cytotoxic]] (`PRF1^hi GZMB^hi`, `FGFBP2+`) — a perforin/granzyme-defined lineage, whereas this state is defined by ISGs[r1]
- **Overlap with prior atlases**: the study notes this subtype overlaps the **ISG-high states described in prior tumour atlases** — i.e. the state is a recurrent, cross-cohort IFN-response module rather than a cohort-specific cluster[r1]
- **Cohort caveats**: all sequenced tumours are post-neoadjuvant anti-PD-1 + platinum chemotherapy (2–4 cycles, surgery 4–12 wk post-dose); no pre-treatment sequencing biopsies; EGFR-mutant/ALK-rearranged LUAD excluded[r1]

### Homo sapiens · Pan-cancer (tumor / adjacent normal / blood)
- **RNA** (`scRNA`, minicluster + Harmony integration, 397,810 T cells / 316 donors / 21 cancer types): +ISG15[r2], +CD8A[r2], +CD3D[r2], -CD4[r2]
- **Cluster label**: `ISG+ CD8+ T` (CD8.c15) within the **17 CD8+ metaclusters**; the pan-cancer atlas confirms the identity as a recurrent module rather than a cohort-specific cluster[r2]
- **Frequency**: **~0.05** of CD8+ T cells pan-cancer (Shannon diversity 0.67 across the 17 metaclusters) — mid-abundance, above the rare Tex states (~0.02) and below Trm (0.15)[r2]
- **Tissue preference**: **tumour-enriched (OR>1.5)**, together with the four Tex metaclusters on the CD8 side and TNFRSF9+ Treg / TFH/Th1 on the CD4 side. The three ISG+ states of the atlas (`ISG+ Th`, `ISG+ CD8+ T`, `ISG+ Treg`) are all tumour-preferring[r2]
- **Not an independent lineage — a mixture in an activation state**: the atlas explicitly describes the metacluster as a **mixture of Tem/Trm and other states in an interferon-responsive activation state**, i.e. a program overlay consistent with an activation state rather than a branch[r2]
- **Position on the exhaustion axis**: the state **sits between non-exhausted and exhausted cells**, with **pTrans ~0.10 to terminal Tex** in STARTRAC — smaller than GZMK+ Tex (0.32) and ZNF683+CXCR6+ Trm (0.15) but above several Tex-internal edges[r2]
- **Clonotype sharing**: ISG+ CD8+ T clonotypes are **shared with `ZNF683+CXCR6+` Trm and `GZMK+ Tex`, and with terminal Tex** — the three-way sharing is what positions the ISG+ state as a pre-exhaustion bridge linking both exhaustion routes (P1 GZMK, P2 Trm)[r2]
- **Correlated module**: the **three ISG+ metaclusters** (`ISG+ Th`, `ISG+ CD8+ T`, `ISG+ Treg`) form one of the atlas's correlated modules — so an ISG+ CD8 call should co-vary with ISG+ CD4 states within a tumour[r2]
- **NicheNet ligand**: **type I interferon genes are the top ligand signal** for the ISG+ metaclusters — the interferon axis is the inferred upstream driver of this program[r2]
- **Not in the Tex/Treg shared module**: the 18-TF/325-gene module links the four Tex metaclusters + IFNG+ Tfh/Th1 + TNFRSF9+ Treg; the ISG+ states are not members − they are a separate correlation block[r2]
- **Not a TMB correlate**: the only metacluster strongly associated with TMB is [[cd4_t_tfh_ifng_th1]] (FDR<0.001, PVE>26.3%)[r2]
- **TCR ancestry of pTRTs**: the ISG+ state is one of the states carrying potentially tumour-reactive T-cell clonotypes, and its clonal ancestry traces to `ZNF683+` Trm / `GZMK+ Tex` clonotypes[r2]

<!-- merged from cd8_t_isg_interferon_stimulated_state -->
### Homo sapiens · Pan-cancer (tumor / adjacent normal / blood)
- **RNA** (`scRNA`, 308,048 T cells / 486 samples / 324 individuals / 27 datasets / 16 cancer types + 9 normal tissues; Seurat v4 rPCA + SNN): ISG/IFN-response signature positive[r3], +CD3D[r3], +CD8A[r3], -CD4[r3]
- **Cluster label**: `c5` within the **14-cluster CD8 partition** (TSTR c4, TISG c5, TSEN c9, TCM c6, TRM c12, TEX c1, p-TEX c7, TEFF c2/c8/c10/c11, t-TEFF c0, TN c3/c13); the identity `id` drops the cluster index and the original label is kept in `aliases`[r3]
- **Co-occurrence** (Ro/e): TISG **strongly co-occurs with TSTR** (CD4 and CD8) and does **not** load the `TEX + TREG + TFH` module — see [[tex_treg_tfh_tumor_cooccurrence_module]][r3]
- **Metastatic enrichment**: the state is enriched in **metastases** of HNSC, NSCLC and melanoma — the same metastasis axis that enriches TEX[r3]
- **Bulk genomics** (`CPI1000+`, 1,008 patients / 562 paired genomic + expression + ICB response): clonal TMB positively correlates with the CD8 TISG frequency (alongside CD8 TEX and CD4/CD8 TSTR); the UV signature correlates with TISG; PD-L1 correlates with TISG (urothelial) — see [[cd8_t_tex_tmb_msi_correlation]][r3]
- **Trajectory**: TISG is an IFN-response overlay rather than a node of the `TN → t-TEFF → {TEFF | p-TEX → TEX | TSTR}` Monocle3 backbone[r3]
- **No standalone ICB predictability**: at baseline there was no single-state difference between responders and non-responders across the 6 ICB cohorts; TISG enters only through the aggregate TSTR/TISG correlate block — see [[tstr_state_immunotherapy_resistance_signature]][r3]

## Distinguishing

- **State, not lineage**: this is an **IFN-stimulated state** on a CD8+ T-cell backbone (`+CD8A/+CD3D/-CD4`) — it can in principle be entered by cells of different differentiation stages, so its `granularity` is `cell_state` and it must be read as a program overlay rather than as a branch point[r1].
- **vs [[cd8_t_cell]] (resting/naive-memory)**: naive/memory CD8 cells retain `TCF7`/`IL7R`/`CCR7` without the IFN-stimulated gene set; the discriminator is the `+ISG15/+IFIT2/+IFIT3` program itself[r1].
- **vs [[cd8_t_precursor_exhausted_texp]]**: Texp is `GZMK+ NR4A2+` with `+PDCD1/+CXCL13` and is defined in this atlas as **TCR-sharing with expanded terminal Tex**; the ISG15 state carries no such TCR-sharing definition and is not `CXCL13`-anchored[r1].
- **vs [[cd8_nk_like_fgfbp2_cytotoxic]]**: the NK-like T state is `PRF1^hi GZMB^hi FGFBP2+` with NK receptors (`GNLY`, `KLRD1`) and is `PDCD1⁻`; both are PDCD1-negative but only the NK-like state is defined by the cytotoxicity program, whereas here the ISG program is the anchor[r1].
- **vs type-I IFN-driven `ISG15` in non-T cells (myeloid/NK)**: the same ISG program can appear in myeloid clusters of the same data — lineage must be gated on `CD3D`/`CD8A` before calling this a CD8 state[r1].
- **vs [[cd8_t_trm_znf683]] and [[cd8_t_gzmk_tex_transitional]]**: the pan-cancer atlas confirms the ISG+ state is a **mixture** of Tem/Trm and other states rather than a distinct branch[r2]. Clonotype sharing with `ZNF683+CXCR6+` Trm, `GZMK+ Tex` and terminal Tex means the ISG+ cell you capture is usually *also* one of these; classify the underlying differentiation state separately from the IFN overlay[r2].
- **vs [[cd8_t_exhausted_layn]]**: terminal Tex is `TOX`/`TIGIT`/`CTLA4`/`TNFRSF9`/`ENTPD1+` with retained effector potential; the ISG+ state is not `CXCL13`-anchored and only bridges toward exhaustion (pTrans ~0.10) rather than representing it[r2].
- **vs ISG+ Th / ISG+ Treg (CD4-side)**: the three ISG+ metaclusters co-vary as one correlated module[r2], so an `ISG15+` gate must include the CD4/CD8 lineage markers to assign the correct one of the three[r2].

<!-- merged from cd8_t_isg_interferon_stimulated_state -->
- **vs [[cd8_t_isg15]] (existing KB page, Zheng 2021 `ISG+ CD8+ T`, CD8.c15)**: the two are **parallel pan-cancer TISG clusters** — same biology (CD8+ T cell in an IFN-responsive activation state, present in ≥80% of cancer types in Zheng), different atlas, different cluster string. Read them as the same *program* at two levels of definition: [[cd8_t_isg15]] carries the Zheng metacluster frequency (~0.05 of CD8), the pTrans ~0.10 bridging value, and the clonotype-sharing evidence with `ZNF683+CXCR6+` Trm / `GZMK+ Tex`; this page carries the Chu c5 label, the co-occurrence with TSTR, and the metastasis/CPI1000+ associations. **Cross-atlas reconciliation is an open curation item** — see `contradictions.md`[r3, r2]
- **vs [[cd8_t_tstr_hspa1a_stress_response]] (TSTR, c4)**: both are stress/activation overlays that co-occur; TSTR is `HSPA1A/HSPA1B`-anchored with the highest NF-κB signalling, TISG is ISG-anchored. Do not collapse them into a single "stressed T cell" call — the two programs were resolved as separate clusters[r3].
- **vs [[cd8_t_senescent_tsen_state]] (TSEN, c9)**: TSEN has the highest senescence signature with low `CD27` and low cytotoxicity; TISG is an IFN-response state[r3].
- **vs [[cd8_t_exhausted_layn]] / [[cd8_t_precursor_exhausted_texp]]**: exhaustion states are anchored on the coinhibitory/exhaustion panel (`PDCD1`/`HAVCR2`/`LAG3`/`TIGIT`/`TOX`/`ENTPD1`/`CXCL13`); in the Zheng reading the ISG+ state only *sits between* non-exhausted and exhausted cells (pTrans ~0.10) and is explicitly not `CXCL13`-anchored[r3, r2].
- **vs [[cd8_t_cell]] (naive/resting memory)**: naive/memory CD8 cells carry `TCF7`/`IL7R`/`CCR7` without the ISG program; the discriminator is the ISG signature itself[r3].
- **vs non-T ISG signal (myeloid, NK, stromal)**: `ISG15`/`IFIT*` are expressed across lineages; always gate on `CD3D`/`CD8A` and `-CD4` before calling a TISG cell[r3].

## Annotation Pitfalls

- **The ISG program is shared across lineages and cannot be a lineage gate**: `ISG15`/`IFIT2`/`IFIT3` are expressed by myeloid, NK and stromal cells; always require `+CD3D/+CD8A` and `-CD4` (see [[scrna_10x_5p]]).
- **Not a differentiation terminal**: the state is assigned on a transcriptional program; whether ISG-high cells are also exhausted, resident or effector-memory differs by cell and the program can overlay several of them — do not assume an exhaustion status from `ISG15` positivity.
- **Program-level, not marker-level, calling**: ISG induction is graded and treatment-adjacent (anti-PD-1/chemotherapy); an `IFIT2`-`IFIT3` single-gene gate is unstable under dropout and normalisation choices.
- **Is it treatment-induced?** With only post-treatment sequencing and no pre-treatment biopsies, an ISG-high state cannot be attributed to therapy versus the tumour's baseline IFN tone; interferon-driven states are especially likely to be a response to recent exposure to anti-PD-1 (2–4 cycles, surgery 4–12 wk post-dose) rather than a stable tumour-resident program.
- **No protein-level readout**: the FFPE IHC panel (`CD8 / PD-L1 / CD20 / CD68 / CCR8 / cytokeratin / α-SMA`) and the 6-colour mIF panel (`CD21 / DC-LAMP / FOXP3 / CCR8` + CD8) do not resolve ISG proteins, so this state is transcript-only in this cohort.
- **No dedicated prognostic report**: no per-subtype Cox/RFS association is reported for this cluster; the cohort's reported recurrence predictors are `Texp%` of Tex-relevant CD8+ cells ([[texp_fraction_prognostic_axis]]) and the CCR8+ Treg metrics ([[ccr8_treg_clonal_expansion_risk]]).
- **Label transfer dependency**: subtype labels were mass-assigned with **CellTypist 1.6.3** reference-based transfer over a Scrublet-cleaned, Harmony-integrated atlas — reference-set choice can shift the boundary between an ISG-high state and a neighbouring `GZMK+` effector-memory or Tex state.
- **Reference-atlas overlap is a caution, not a validation**: the authors state the subtype overlaps ISG-high states from prior atlases, which means the label is reproducible across platforms but does not identify a stable cell identity — treat the cluster as a response module.
- **Doublet / QC loss**: ISG transcription is associated with high RNA content and is preferentially lost/merged under aggressive doublet and QC filtering (samples failed QC due to transport/COVID-era collection).
- **Cohort composition**: 245 LUSC vs 89 LUAD in the followed cohort, and only LUAD was sequenced after Feb 2023 — per-histology frequencies of an IFN-driven state should not be compared against unselected NSCLC cohorts.
- **Pan-cancer validation of the "program, not lineage" reading**: the 21-cancer atlas independently resolves `ISG+ CD8+ T` as a metacluster shared by ≥80% of cancer types yet explicitly characterises it as a **mixture of Tem/Trm and other states in an interferon-responsive activation state**[r2]. This is the strongest available support for `granularity: cell_state` on this page — but it also means the cluster's clonal and trajectory readouts are averages over several underlying states[r2].
- **Frequency denominator mismatch between the two cohorts**: ~0.05 of CD8+ T cells in the pan-cancer atlas[r2] and a subtype fraction in the NSCLC atlas[r1] are computed over different denominators and different cohort designs (treatment-naïve pan-cancer vs post-neoadjuvant NSCLC); the numbers are not directly comparable[r1,r2].
- **Tissue preference is tumour-specific, not universal**: the pan-cancer atlas reports `ISG+ CD8+ T` as tumour-enriched (OR>1.5)[r2], whereas the NSCLC cohort cannot test this because all samples are post-treatment tumour resections[r1].

<!-- merged from cd8_t_isg_interferon_stimulated_state -->
- **The ISG program is lineage-shared and cannot be a lineage gate**: `ISG15`/`IFIT` genes appear in myeloid, NK and stromal clusters of the same data; require `+CD3D/+CD8A/-CD4`[r3].
- **Program, not fate**: ISG induction is a graded, treatment-adjacent (anti-PD-1/chemotherapy) overlay; do not read an exhaustion status, a residency status or a differentiation stage out of ISG positivity alone[r3].
- **`ISG15`/`IFIT` single-gene gates are unstable** under dropout and normalisation choices — call the state on the signature, not on one transcript[r3].
- **Interferon tone is entangled with therapy and virus**: in the Chu atlas the ISG program cannot be attributed to tumour-intrinsic IFN versus recent ICB exposure or viral (HPV/EBV) status; the CPI1000+ UV-signature correlate shows the same entanglement at the bulk level[r3].
- **Enrichment is metastasis-specific, not tumour-vs-normal**: "enriched in HNSC/NSCLC/melanoma metastases" is a metastasis-vs-primary contrast, which is a different axis from the tumour-vs-adjacent-normal odds ratios used elsewhere in the KB[r3].
- **Cross-atlas label identity is unproven**: `c5` (Chu) and `ISG+ CD8+ T`/`CD8.c15` (Zheng) are separately defined clusters in separately integrated atlases; no cross-atlas co-embedding was performed, so the equivalence is a biological inference, not a demonstrated identity — see `contradictions.md`[r3, r2].
- **The number of ISG states differs between atlases**: Zheng resolves three ISG+ metaclusters (ISG+ CD8, ISG+ Th, ISG+ Treg) as one correlated module; Chu resolves CD8 TISG (c5) and CD4 TISG (c11) — the CD4/CD8 ISG co-occurrence is reproduced, the third (Treg) ISG state is not separately reported here[r3, r2].
- **No protein-level readout**: the CD8 TISG call is transcript-level; the CosMx panel (NSCLC, HCC) resolved `CD3D+ HSPA1A/HSPA1B+` but not the ISG proteins[r3].
- **Bulk deconvolution of ISG states is confounded** by interferon-responsive cancer and myeloid cells[r3].
- **Cancer-type composition dominates**: condition cross-cancer TISG-fraction comparisons on cancer type[r3].

## References

- [r1] Liu, Z., et al. (2025). A single-cell atlas reveals immune heterogeneity in anti-PD-1-treated non-small cell lung cancer. Cell. 10.1016/j.cell.2025.03.018 | year: 2025 | if: 45.5 | weight: 45
- [r2] Zheng, L., et al. (2021). Pan-cancer single-cell landscape of tumor-infiltrating T cells. Science. 10.1126/science.abe6474 | year: 2021 | if: 44.7 | weight: 42.2
- [r3] Chu, Y., et al. (2023). Pan-cancer T cell atlas links a cellular stress response state to immunotherapy resistance. Nature Medicine. 10.1038/s41591-023-02371-y | year: 2023 | if: 58.7 | weight: 57.2

## Notes

- Child state of [[cd8_t_cell]]; the **IFN-responsive module** of the CD8 compartment of [[nsclc_neoadjuvant_anti_pd1_atlas_liu2025]].
- Companion CD8 states of the same atlas: [[cd8_t_mait_klrb1]], [[cd8_t_trm_znf683]] (both TIME-Teff-enriched), [[cd8_nk_like_fgfbp2_cytotoxic]] (PDCD1⁻ NK-like cytotoxic arm).
- Distinct from both the exhaustion continuum ([[cd8_t_precursor_exhausted_texp]] → [[cd8_t_exhausted_layn]]) and the NK-like cytotoxic arm; read it as a program overlay, not a branch.
- Archetype frame: [[time_subtype_classification_nmf5]]; TCR methodology: [[scrna_tcr_10x_5p_paired]].
- **Second cohort ([r2])**: the pan-cancer T-cell atlas of [[pan_cancer_t_cell_atlas_zheng2021]] resolves `ISG+ CD8+ T` (CD8.c15) as one of its 17 CD8 metaclusters (~0.05 pan-cancer), independently reading it as a mixture in an IFN-responsive activation state shared by ≥80% of cancer types.
- Companion states in the pan-cancer atlas: [[cd8_t_trm_znf683]] (P2 exhaustion origin, clonotype-sharing partner), [[cd8_t_gzmk_tex_transitional]], [[cd8_t_exhausted_layn]], [[cd8_t_nme1_hyperproliferative]], [[cd4_t_tfh_ifng_th1]].
- Related programs: [[cd8_exhaustion_two_path_trajectory]] (ISG+ as the pre-exhaustion bridge), [[exhaustion_shared_module_tf_igf_niche]] (type I IFN as the top NicheNet ligand for ISG+ metaclusters), [[potentially_tumor_reactive_t_cell_ptrt_definition]], [[harmony_minicluster_batch_integration]].

<!-- merged from cd8_t_isg_interferon_stimulated_state -->
- Child state of [[cd8_t_cell]]; cluster **c5** of the 14-cluster CD8 partition of [[pan_cancer_t_cell_atlas_chu2023]].
- **Parallel KB page**: [[cd8_t_isg15]] (`ISG+ CD8+ T`, CD8.c15, Zheng 2021 pan-cancer atlas) — same IFN-response state from a different atlas; both pages are retained and cross-linked (see `contradictions.md`)[r3, r2].
- Companion states: [[cd8_t_tstr_hspa1a_stress_response]] (c4, co-occurring stress state), [[cd8_t_senescent_tsen_state]] (c9), [[cd8_t_tcm_gzmk_ccr7_dkk3]] (c6), [[cd8_t_trm_il7r_prdm1_itga1]] (c12).
- Downstream: [[cd8_t_tex_tmb_msi_correlation]] (clonal-TMB / UV / PD-L1 correlates), [[tstr_state_immunotherapy_resistance_signature]], [[tex_treg_tfh_tumor_cooccurrence_module]] (TISG does **not** load this module).
- Related programs in the KB: [[cd8_exhaustion_two_path_trajectory]] (ISG+ as pre-exhaustion bridge, Zheng reading), [[exhaustion_shared_module_tf_igf_niche]] (type I IFN as top NicheNet ligand, Zheng reading)[r2].
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `cd8_t_isg_interferon_stimulated_state` (`CD8+ IFN-Stimulated (TISG) T Cell State (cluster c5; ISG/IFN-response signature)`) into `cd8_t_isg15` with lossless `[rN]` preservation.
