---
id: mast_cell_tnf_vs_vegf_axis
type: cell_identity
granularity: cell_state
title: 'Mast Cell Functional Axis: TNF+ (Anti-Tumor) vs VEGFA+ (Pro-Angiogenic) States'
aliases: [Mast cell TNF/VEGFA axis, TNF+ mast cell, VEGFA+ mast cell, TPSAB1+ mast cell (tumor)]
cl_id: CL:0000097
parent: mast_cell
confused_with: [mast_cell, macro_vcan_angiogenic, macro_inhba_angiogenic, neutrophil]
core_signature:
  rna:
    pos: [TPSAB1, TPSB2, CPA3, KIT, MS4A2, VEGFA, TNF]
    neg: [CD3E, CD68, C1QA]
  protein:
    pos: [CD117, TRYPTASE]
    neg: [CD3]
---

# Mast Cell Functional Axis: TNF+ (Anti-Tumor) vs VEGFA+ (Pro-Angiogenic) States

> Pan-cancer tumor-infiltrating mast cells (`KIT^hi TPSAB1^hi`) split into two mutually related functional states — **`VEGFA+` pro-angiogenic / tumor-promoting** and **`TNF+` anti-tumor** — whose balance is tumour-type dependent and prognostically opposite in direction across cancers.

## Contexts

### Homo sapiens · Pan-cancer tumor (treatment-naive, 15 cancer types)
- **RNA** (`10x 5' V3 scRNA`): +KIT[r1], +TPSAB1[r1], +TPSB2[r1], +CPA3[r1], +MS4A2[r1], -CD3E[r1], -CD68[r1]
- **State split**: two related substates on the same mast-cell lineage — `VEGFA+` (pro-"angiogenic", tumor-promoting) vs `TNF+` (anti-tumor); both subsets IHC/IF-confirmed in situ in THCA[r1]
- **Pan-cancer skew (log2 TNF/VEGFA ratio, VEGFA+ >> TNF+; negative = VEGFA-dominant)**: LUNG −3.2, CRC −2.8, STAD −2.5, ESCA −1.8, UCEC −0.3, PAAD −0.3, KIDNEY −0.1[r1]
- **Composition**: mast cells generally **tumor-enriched** across the atlas, with one exception — in **UCEC** they accumulate in **adjacent normal uterus** instead[r1]
- **Tumor vs non-cancer DEGs (UCEC mast cells)**: tumor-enriched +APOE[r1], +ABCG1[r1], +CLNK[r1], +APOC1[r1], +CD52[r1], +RGS1[r1], +CARD16[r1], +HSPA6[r1]; non-cancer-enriched +TNF[r1], +HES1[r1], +NAMPT[r1], +DUSP14[r1], +YBX3[r1] — read as tumor-imposed TNF silencing[r1]
- **Note**: `TNF`/`VEGFA` polarity here is a **ratio between two cell states**, not a graded co-expression; see [[macrophage]]-side angiogenesis states [[macro_vcan_angiogenic]], [[macro_inhba_angiogenic]], [[spp1_macrophage]]
- **Prognosis (bulk signature score)**: high mast-cell signature = **worse OS in UCEC** (~0.72 vs 0.90); **better OS in NPC** (N=85, P=0.0018; ~0.85 vs 0.55)[r1]

### Homo sapiens · Nasopharynx (NPC / TNF+-dominant)
- **RNA** (`10x 5' V3 scRNA`): *inherits Pan-cancer tumor (treatment-naive)*
- **Unique reversal**: NPC is the **only** cancer with TNF+ dominant (log2 ratio **+1.3**; published ratio 2.4) → anti-tumor TNF+ mast cells predominate[r1]
- **Instruction axis (NicheNet, TAM→mast)**: TNF+ mast cells predicted as targets of **SPP1** and **IL1B** secreted by tumor-associated macrophages[r1]
- **Interaction**: **IL1B–ADRB2** mast–macrophage pair by CellphoneDB[r1]
- **Composition correlation**: proportion of IL1B+ [[macrophage]] vs TNF+ mast cells **R=0.51, p=8e-4**; NPC carries the highest IL1B+ macrophage fraction of all cancers (92%)[r1]

### Homo sapiens · Lung (LUNG / TKI residual disease)
- **RNA** (`10x 5' V3 scRNA`): *inherits Pan-cancer tumor (treatment-naive)*
- **Skew**: LUNG shows the most extreme VEGFA+ dominance (log2 ratio −3.2)[r1]
- **Dynamics**: TNF+ mast cells **increase in residual disease (RD)** after TKI vs treatment-naive and progressive disease — consistent with an anti-tumor role[r1]

## Distinguishing

- **vs [[mast_cell]] (parent lineage gate)**: keep `+TPSAB1/+TPSB2/+CPA3/+KIT(CD117)/+MS4A2` as lineage gate; the axis is defined by the **`TNF` vs `VEGFA` state balance**, not by new lineage markers[r1].
- **TNF+ vs VEGFA+ substate**: same cluster lineage, mutually related (trajectory-adjacent) states; assign per-cell using `TNF` vs `VEGFA` expression and treat only as a **ratio**, never as `+TNF/-VEGFA` double gating on sparse 5' data[r1].
- **vs pro-angiogenic TAMs** ([[macro_vcan_angiogenic]], [[macro_inhba_angiogenic]], [[macro_fn1_angiogenic]], [[spp1_macrophage]]): those are `+CD68/+C1QA` [[macrophage]] states; mast cells are `+TPSAB1/+KIT` and `-CD68/-C1QA`[r1].
- **vs [[neutrophil]]**: mast cells lack `FCGR3B/CSF3R/S100A8` and carry `+MS4A2/+CPA3`[r1].

## Annotation Pitfalls

- **Granule/ambient bleed**: `TPSAB1/TPSB2/CPA3` are extremely high-abundance transcripts and contaminate neighbouring droplets (see [[ambient_rna_contamination]]); require `+KIT/+MS4A2` co-support before calling a low-UMI cluster mast cell[r1].
- **VEGFA attribution is shared**: `VEGFA` is expressed by many compartments (tumor, endothelium, [[spp1_macrophage]]); a "VEGFA+ mast" call must be made within mast-gated cells only[r1].
- **Cytokine transcript dropout**: `TNF` is short-lived and low-copy in 5' scRNA-seq; the TNF+/VEGFA+ ratio is therefore best used at **state-score** level, not per-cell z-score (cf. [[scrna_10x_3p]])[r1].
- **All axis statements are associative**: TAM→mast instruction rests on NicheNet ligand–target inference and a proportion correlation (R=0.51), with **no functional perturbation**; IHC/IF validated markers, not function[r1].
- **Do not generalize prognosis direction**: the same mast signature is adverse in UCEC and protective in NPC — always condition on cancer type[r1].
- **UCEC enrichment direction**: mast cells in UCEC are enriched in adjacent **normal** uterus, so UCEC's "tumor mast signature" is partly a normal-tissue proxy[r1].

## References

- [r1] Cheng, S., et al. (2021). A pan-cancer single-cell transcriptional atlas of tumor infiltrating myeloid cells. Cell. 10.1016/j.cell.2021.01.010 | year: 2021 | if: 45.5 | weight: 43

## Notes

- Cluster anchor in the source atlas: mast cells are one of the five myeloid compartments of [[pan_cancer_myeloid_atlas_cheng2021]] (mono/macro >50% of TIMs, cDC ~10–20%, pDC <10%, mast cells tumor-enriched).
- Canonical Cell Ontology anchor: `CL:0000097` (same as parent [[mast_cell]]).
- Related functional axis on the macrophage side: [[tam_angiogenesis_vs_phagocytosis_axis]].