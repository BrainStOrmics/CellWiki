---
id: cdc2_il1b_proinflammatory
type: cell_identity
granularity: cell_state
title: Pro-Inflammatory Tumor-Enriched cDC2 (C03_cDC2_IL1B, IL1B+/TNF+/CCL3+/CCL4+)
aliases: [C03_cDC2_IL1B, IL1B+ cDC2, c59_cDC_IL1B, Pro-inflammatory cDC2 (tumor), cDC2B-like]
cl_id: CL:0000990
parent: dendritic_cell
confused_with: [cdc2_fcn1_blood, cdc2_isg15_interferon, cdc2_cxcr4_steady_state, macrophage, monocyte]
core_signature:
  rna:
    pos: [CD1C, CD1E, FCER1A, IL1B, TNF, CCL3, CCL4, CD163, CD14]
    neg: [CLEC9A, LILRA4, CD3E, CD5]
  chromatin:
    motifs: [PRDM1, BCL6, NFAT5, EGR2, EGR4]
---

# Pro-Inflammatory Tumor-Enriched cDC2 (C03_cDC2_IL1B)

> Conventional type-2 dendritic cell subset defined by `IL1B/TNF/CCL3/CCL4` — a pro-inflammatory, **tumor-enriched** cDC2 state that resembles splenic "pro-inflammatory" cDC2B rather than the blood CD163+CD14+ cDC2 pool.

## Contexts

### Homo sapiens · Pan-cancer tumor (treatment-naive, 15 cancer types)
- **RNA** (`10x 5' V3 scRNA`): +CD1C[r1], +CD1E[r1], +FCER1A[r1], +IL1B[r1], +TNF[r1], +CCL3[r1], +CCL4[r1], +CD163[r1], +CD14[r1], lo:CD5[r1], -CLEC9A[r1], -LILRA4[r1], -CD3E[r1]
- **Lineage anchor**: cDC2 gate `+CD1C/+CD1E/+FCER1A` (cDC1 = `CLEC9A^hi XCR1^hi BATF3^hi`; pDC = `LILRA4^hi`)[r1]
- **Regulons** (`SCENIC`): motif:PRDM1[r1], motif:BCL6[r1], motif:NFAT5[r1], motif:EGR2[r1], motif:EGR4[r1], motif:JAZF1[r1]
- **Tissue enrichment** (`Ro/e`): **tumor-enriched** (`Ro/e` > 1) relative to blood and non-cancer tissue[r1]
- **Function proxy**: `CCL3/CCL4` chemokines imply CD8+ T-cell recruitment; `IL1B/TNF` imply local inflammation — associative, no perturbation[r1]
- **Cross-cancer composition**: proportions vary significantly across the 15 cancer types (Kruskal–Wallis)[r1]
- **Identity relation**: transcriptomically resembles **splenic pro-inflammatory cDC2B** (Brown 2019) and is **distinct from the blood CD163+CD14+ cDC2** described by Dutertre 2019 — note that this subset also carries `CD163/CD14`, so discrimination must rest on `IL1B/TNF/CCL3/CCL4` plus the regulons above[r1]
- **Purity**: the cDC2 compartment is the **highest-ROGUE** dendritic-lineage compartment in the atlas (ROGUE 0–1 = purity/heterogeneity)[r1]

## Distinguishing

- **vs [[cdc2_fcn1_blood]] (C04_cDC2_FCN1)**: both are CD163^hi/CD14^hi/CD5^lo, but FCN1+ cDC2 is **blood-enriched (Ro/e 4.58)** with `+FCN1` and a FOXO1/SP1/CEBPA regulon; IL1B+ cDC2 is **tumor-enriched** with `+IL1B/+TNF/+CCL3/+CCL4` and PRDM1/BCL6/NFAT5/EGR2/EGR4[r1].
- **vs [[cdc2_cxcr4_steady_state]] (C01)**: steady-state subset is `HLA-DQB1^hi/+FCER1A/+CXCR4`, KLF3/ZNF467/HES4 regulons, evenly distributed tumor-vs-non-cancer; no inflammatory cytokine program[r1].
- **vs [[cdc2_isg15_interferon]] (C05)**: IFN-inducible subset is `+ISG15/+IFI6/+IFIT1/+CXCL10/+TNFSF10` with IRF7/IRF9/STAT1 regulons[r1].
- **vs [[cdc2_cd1a_langerin_like]] (C02)**: that subset is `+CD1A/+CD207` with **CD163/CD14 low**, SPI1/RUNX3/RFX5 regulons; the IL1B+ subset is CD163/CD14 high[r1].
- **vs [[cdc2_cxcl9_lamp3_precursor]] (C06)**: CXCL9+ cDC2 is `+CXCL9/+IDO1` and sits on the LAMP3+ cDC trajectory; the IL1B+ state does not carry the `CXCL9/IDO1` migratory-regulatory program[r1].
- **vs [[macrophage]] / [[monocyte]]**: `CD163/CD14` co-expression creates real ambiguity; require `+CD1C/+CD1E/+FCER1A`, `-C1QA/C1QB`, and low `LYZ`-dominant monocyte programs before calling cDC2 (cf. [[doublet_heterotypic_artifacts]])[r1].

## Annotation Pitfalls

- **CD163/CD14 overlap with monocytes**: in 5' scRNA the discriminating genes are low-copy; the atlas removed `CD3E+CST3+` heterotypic doublets by Scrublet, but cDC2-vs-monocyte borders remain the main confound[r1].
- **Regulon, not expression**: PRDM1/BCL6/NFAT5/EGR2/EGR4/JAZF1 are SCENIC TF-activity calls from the same RNA matrix; state them as regulons (see [[scrna_10x_3p]])[r1].
- **Cross-cancer proportion comparisons** rest on Kruskal–Wallis across cancer types with very unequal patient numbers (PAAD 40 … OV-FTC 2) — significant variance does **not** mean a cancer-specific subtype[r1].
- **No universal myeloid identity**: the atlas explicitly finds **no** macrophage/cluster identity shared by all cancers; treat this 15-cancer-common cDC2 state as an atlas-level cluster, not a pan-cancer invariant[r1].
- **Supervised label leakage**: this state's identity is defined by the same markers used for its annotation; avoid circular "IL1B-high ⇒ IL1B+ cDC2" confirmation.

## References

- [r1] Cheng, S., et al. (2021). A pan-cancer single-cell transcriptional atlas of tumor infiltrating myeloid cells. Cell. 10.1016/j.cell.2021.01.010 | year: 2021 | if: 45.5 | weight: 43

## Notes

- One of six cDC2 subsets in [[pan_cancer_myeloid_atlas_cheng2021]] (C01–C06), parented to [[dendritic_cell]]; the same `IL1B+ cDC2` phenotype corresponds to `c59_cDC_IL1B` in the CRC atlas roster ([[crc_neoadjuvant_pd1_blockade]]) — keep as **aliases**, no sibling page.
- `cl_id` `CL:0000990` (CD1c+ conventional dendritic cell) also covers the other five cDC2 subsets in this batch.
- Related: [[lamp3_dendritic_cell]] (the mature state reached from [[cdc2_cxcl9_lamp3_precursor]], not from this subset).