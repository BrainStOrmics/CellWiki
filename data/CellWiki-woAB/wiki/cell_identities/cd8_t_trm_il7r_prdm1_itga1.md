---
id: cd8_t_trm_il7r_prdm1_itga1
type: cell_identity
granularity: cell_state
title: CD8+ Tissue-Resident Memory T Cell, IL7R+ PRDM1+ TGFBR2+ ITGA1-hi (TRM; Chu c12)
aliases:
- CD8 TRM c12
- CD8T_TRM
- TRM (Chu 2023)
- IL7R+ PRDM1+ TGFBR2+ ITGA1-hi CD8 T cell
- c12 TRM
- TSTR-atlas TRM
cl_id: CL:0000905
parent: cd8_t_cell
confused_with:
- cd8_t_trm_znf683
- cd8_t_tcm_gzmk_ccr7_dkk3
- cd8_t_cell
- cd8_t_tstr_hspa1a_stress_response
core_signature:
  rna:
    pos:
    - IL7R
    - PRDM1
    - TGFBR2
    - ITGA1
    - CD69
    lo:
    - S1PR1
    - CCR7
    - SELL
    neg:
    - MKI67
---

# CD8+ Tissue-Resident Memory T Cell, IL7R+ PRDM1+ TGFBR2+ ITGA1-hi (TRM; Chu c12)

> The **`c12` cluster** of the pan-cancer T-cell atlas of Chu et al.: a CD8⁺ tissue-resident memory state anchored on **`IL7R` + `PRDM1` + `TGFBR2` + `ITGA1`-high** with the **circulation/egress program `S1PR1`/`CCR7`/`SELL` low**. It is one of 14 resolved CD8⁺ states across 308,048 T cells from 486 samples / 324 individuals / 27 datasets / 16 cancer types, and represents the *residency arm* distinct from both the exhaustion continuum and the stress-response state (`TSTR`, c4)[r1].

## Contexts

### Homo sapiens · Pan-cancer (primary tumor / metastasis / adjacent normal)
- **RNA** (`scRNA`, 308,048 T cells, 486 samples, 324 individuals, 27 datasets, 16 cancer types + 9 normal tissues; Seurat v4 rPCA integration, SNN clustering): +IL7R[r1], +PRDM1[r1], +TGFBR2[r1], hi:ITGA1[r1], +CD69[r1], lo:S1PR1[r1], lo:CCR7[r1], lo:SELL[r1], -MKI67[r1]
- **Cluster label**: `c12` within the 14-cluster CD8⁺ partition (TN c3/c13; t-TEFF c0; TEFF c2/c8/c10/c11; TCM c6; **TRM c12**; TSTR c4; TISG c5; TSEN c9; p-TEX c7; TEX c1) — the cluster string is retained in `aliases`, the identity `id` is the biological name[r1]
- **Definitional anchor — residency as a *retention-minus-egress* axis**: residency is called by the **joint polarity** of a retention/anchoring program (`ITGA1`, `CD69`, `TGFBR2`) against a silence of the egress program (`S1PR1`, `CCR7`, `SELL`), with `PRDM1`(Blimp-1) as the transcriptional anchor of the terminally-differentiated resident program[r1]
- **`TGFBR2` rather than a CD103 anchor**: unlike the ZNF683-anchored lung Trm record ([[cd8_t_trm_znf683]]), which is built on `ITGAE`(CD103)/`CXCR6`, this atlas' c12 discriminator is **TGF-β receptor (`TGFBR2`) + `ITGA1`(CD49a) + `IL7R`** — the integrin emphasis is `ITGA1` (collagen-binding) over `ITGAE`[r1]
- **Trajectory placement (Monocle3)**: the CD8 path runs **TN → t-TEFF** and then splits into three fates — terminal TEFF, the p-TEX → TEX exhaustion branch, and a **divergent TSTR branch**; the TRM cluster is not a terminus of that path but a separate resident state, i.e. residency is **not** represented as the endpoint of the TN→t-TEFF pseudotime[r1]
- **State co-occurrence (Ro/e)**: the atlas' co-occurrence module links **TEX + TREG + TFH** as positively correlated states that are negatively correlated with **TN / TEFF / CD4 CTL** in primary tumors (TEX mutually exclusive with TN/TEFF in metastases); TRM sits on the *non-exhausted*, effector-proximal side of that contrast rather than inside the TEX/TREG/TFH block[r1]
- **Metastasis behaviour**: exhausted and IFN-stimulated states (TEX, TISG) are enriched in metastases of HNSC, NSCLC and melanoma, whereas no comparable metastatic enrichment is reported for this TRM cluster — the pan-cancer metastasis axis is an exhaustion/IFN axis[r1]
- **Disease association**: CD8⁺ `TSTR` (c4) is the state associated with aggressive phenotypes (TNBC, rectal adenocarcinoma, HCC, HNSC, NSCLC in smokers) and with ICB non-response; TRM is **not** among the reported TSTR/TEX resistance states, and the atlas' immunotherapy findings are built on the **TSTR + TFH** combination, not on TRM[r1]
- **No spatial claim for c12**: spatial validation in this study (CosMx in NSCLC/HCC; Visium/SRT across 6 cancer types, 33 sections; RNAscope in melanoma LN metastasis) was directed at the **TSTR** state (`HSPA1A`/`HSPA1B` in lymphocyte aggregates and hypoxic cancer-cell domains); the TRM cluster has **no reported in-situ localization** in this atlas[r1]
- **Cohort caveats**: limited paired scTCR-seq; **no paired primary–metastatic** data from the same patients; Visium lacks single-cell resolution (may miss diffuse infiltrates); the atlas is an integration of 27 source datasets whose dissociation protocols differ[r1]

## Distinguishing

- **vs [[cd8_t_trm_znf683]] (ZNF683-hook Trm)**: both are `CL:0000905` `cell_state` children of [[cd8_t_cell]]. The ZNF683 record is anchored on `+ZNF683 +CXCR6 +ITGAE(CD103) +CD69` with `lo:IL7R`, `lo:GZMK`; this c12 record is anchored on **`+IL7R +PRDM1 +TGFBR2 +ITGA1-hi` with `lo:S1PR1/CCR7/SELL`** — the two definitions share the residency *semantics* but **differ in the marker panel** (`ITGAE/CXCR6` vs `ITGA1/TGFBR2/IL7R`), and `IL7R` polarity is explicitly **opposite** between the two records[r1].
- **vs [[cd8_t_tstr_hspa1a_stress_response]] (c4)**: the TSTR state is `HSPA1A`/`HSPA1B`-high with the highest NF-κB signaling and occupies a *divergent Monocle3 branch* off TN→t-TEFF; c12 TRM is `HSPA1A/B`-low by construction (heat-shock genes are the TSTR discriminator, not a TRM feature) and is defined by the residency/retention axis instead[r1].
- **vs [[cd8_t_tcm_gzmk_ccr7_dkk3]] (c6, TCM)**: the central-memory cluster retains `CCR7` and expresses `GZMK`/`DKK3` with `EOMES`/`CD28`, i.e. a **recirculating** program; c12 TRM is `lo:CCR7/lo:SELL/lo:S1PR1` and `hi:ITGA1/+CD69` — the egress-program polarity is the cleanest separator[r1].
- **vs [[cd8_t_cell]] (naive/central-memory lineage)**: naive/memory CD8 cells keep `CCR7`/`SELL`/`TCF7` and lack `ITGA1`/`CD69`/`PRDM1`; the residency panel is what separates them[r1].
- **vs [[cd8_t_isg15]] (c5)**: TISG is an IFN-stimulated program overlay (`ISG`/IFN-response signature) that co-occurs with TSTR; it is a program state and can in principle sit on top of a resident cell, so classify the underlying residency separately from the IFN overlay[r1].
- **vs [[cd8_t_senescent_tsen_state]] (c9)**: TSEN has the highest senescence signature with `lo:CD27` and low cytotoxicity; `PRDM1` is not a senescence marker and `ITGA1`/`TGFBR2` are not part of the TSEN definition[r1].
- **Residency ≠ one marker**: as in every cohort, `CD69` alone is not residency-specific (activated tumour-infiltrating CD8 cells express `CD69` without being resident); require the joint `+ITGA1/+PRDM1/+TGFBR2` against `lo:S1PR1/lo:CCR7/lo:SELL` panel[r1].

## Annotation Pitfalls

- **Same `CL:0000905` anchor, two different marker panels in the KB**: [[cd8_t_trm_znf683]] reports `lo:IL7R` for its Trm, while this atlas requires **`+IL7R`** as a defining feature of c12. Do **not** use `IL7R` polarity to discriminate Trm from memory states across cohorts — it flips between the two records. Anchor on the full residency panel and state the cohort (see `contradictions.md`, pan-cancer T-cell TRM entry)[r1].
- **`ITGA1` vs `ITGAE` are not interchangeable**: `ITGAE`(CD103) is the lung/mucosal anchor in the ZNF683 record; `ITGA1`(CD49a) is the collagen-binding integrin used here. A cross-cohort gate written as "TRM = CD103+" will systematically miss this cluster[r1].
- **Cluster-level, not single-cell, definition**: `PRDM1`, `TGFBR2` and `ITGA1` are graded/low-copy transcripts under droplet dropout; the cluster is defined by the aggregate panel, so a `PRDM1-` cell inside `c12` should not be demoted on that gene alone.
- **Integration-driven boundaries**: the 27-dataset Seurat v4 rPCA integration used HVG selection with **cell-cycle genes removed** and SNN clustering on a shared neighbour graph — cluster boundaries in low-copy residency genes are sensitive to integration and resolution choices, and cycling vs non-cycling cells were clustered separately (see the integration card for the analytic stack)[r1].
- **Automatic annotation dependence**: cluster labels were assigned with **TCellMap** automatic alignment against reference atlases; the reference set choice can shift the boundary between c12 (TRM), c6 (TCM) and c0 (t-TEFF) — treat the c12 label as a reference-transfer result, not an orthogonally validated identity[r1].
- **No spatial or protein confirmation for c12**: the study's spatial layer (CosMx/Visium/RNAscope) targets `CD3D` + `HSPA1A`/`HSPA1B` for TSTR; no in-situ readout resolves `ITGA1`/`PRDM1`/`TGFBR2` in this cohort, so the c12 call is transcript-only[r1].
- **Dissociation heat-shock confound cuts the other way**: dissociation-induced heat-shock genes contaminate the TSTR clusters; if a residency cluster shows partial `HSPA1A/B` signal it may reflect dissociation stress rather than a biological TSTR state — do not label c12 cells as TSTR on heat-shock genes alone (see [[dissociation_heat_shock_artifact_in_situ_control]])[r1].
- **No paired primary–metastatic design**: tissue-context comparisons of TRM proportions (primary vs metastasis vs normal) cannot be made within-patient in this cohort[r1].
- **Proportion statistics are Ro/e, not abundance**: co-occurrence results are expected/observed ratio-based composition statements at the cluster level, not per-cell probabilities[r1].
- **Tissue-resident in a tumour is a different claim from tissue-resident in normal tissue**: this atlas pools 16 cancer types and 9 normal tissues; a `ITGA1-hi CD69+` cell in a lymph-node metastasis and in lung parenchyma are the same cluster but not the same niche[r1].

## References

- [r1] Chu, Y., et al. (2023). Pan-cancer T cell atlas links a cellular stress response state to immunotherapy resistance. Nature Medicine. 10.1038/s41591-023-02371-y | year: 2023 | if: 58.7 | weight: 57.2

## Notes

- `cell_state` child of [[cd8_t_cell]]; one of the 14 CD8⁺ states of the pan-cancer atlas context [[pan_cancer_t_cell_atlas_chu2023]].
- Position in the atlas: the *residency arm*, outside the TN → t-TEFF → (TEFF | p-TEX → TEX | TSTR) Monocle3 path, and outside the TEX + TREG + TFH co-occurrence block.
- Companion CD8⁺ states of the same atlas: [[cd8_t_tstr_hspa1a_stress_response]] (c4), [[cd8_t_isg15]] (c5), [[cd8_t_senescent_tsen_state]] (c9), [[cd8_t_tcm_gzmk_ccr7_dkk3]] (c6).
- Cross-cohort resident counterparts in the KB: [[cd8_t_trm_znf683]] (ZNF683/CXCR6/ITGAE), [[cd8_t_trm_crtam]] — different marker anchors, same `CL:0000905` semantics; keep both and state the cohort.
- Related KB entries: [[cd8_t_isg15]] (IFN overlay on the same CD8 backbone), [[pan_cancer_t_cell_atlas_zheng2021]] (a separate pan-cancer T-cell vocabulary with its own Trm metaclusters).