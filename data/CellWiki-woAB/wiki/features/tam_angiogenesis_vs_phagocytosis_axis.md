---
id: tam_angiogenesis_vs_phagocytosis_axis
type: feature
feature_kind: program
title: "TAM Dichotomy: Angiogenesis-High vs Phagocytosis-High Signature Axis (Table S5)"
aliases: [TAM angiogenesis vs phagocytosis axis, SPP1/C1QC dichotomy, Angiogenesis-high TAM program, Phagocytosis-high TAM program, Compensatory angiogenic TAM program]
modalities: [rna]
key_cells: [spp1_macrophage, macro_c1qc_phagocytic, macro_isg15_interferon, macro_vcan_angiogenic, macro_inhba_angiogenic, macro_fn1_angiogenic]
---

# TAM Dichotomy: Angiogenesis-High vs Phagocytosis-High Signature Axis (Table S5)

> A **paired, anti-correlated transcriptional program** that partitions tumor-associated macrophages pan-cancer: `SPP1+` TAMs are **angiogenesis-high / phagocytosis-low**, `C1QC+` TAMs are **phagocytosis-high**, and `ISG15+` TAMs carry an **M1-high** program. Extends the Zhang 2020 colorectal duality to **15 cancer types**, and adds a set of **compensatory pro-angiogenic TAMs** (`VCAN+`, `INHBA+`, `FN1+`) that occupy the angiogenesis pole in cancers where `SPP1+` TAMs are absent.

## Composition / Mapping

**Signature definition** (Table S5 of the atlas; used per-cluster GSVA scores, not per-cell gates)[r1]:

| Pole | Representative signature genes | TAM states |
|---|---|---|
| **Angiogenesis-high** | `VEGFA`, `VCAN`, `INHBA`, `FN1`, `SPP1`, `MMP9`, `APOC1`, `LGMN` | [[spp1_macrophage]] (8 cancers), [[macro_vcan_angiogenic]] (BRCA, SKCM), [[macro_inhba_angiogenic]] (STAD, ESCA), [[macro_fn1_angiogenic]] (KIDNEY) |
| **Phagocytosis-high** | `C1QA`, `C1QB`, `C1QC`, `CD163`, `MRC1`, `APOE`, `CD68` | [[macro_c1qc_phagocytic]] |
| **M1-high (third pole)** | `ISG15`, `IFIT1`, `IFITM1`, `CXCL10`, `TNFSF10`, `CASP1` | [[macro_isg15_interferon]] |

- **`SPP1+` TAM range**: 8 tumor types — BRCA, PAAD, LUNG, CRC, UCEC, NPC, OV-FTC, THCA[r1].
- **Mutual exclusivity is cancer-dependent**: `SPP1` and `C1QC` are **mutually exclusive in CRC and BRCA** but **co-expressed in a UCEC subset** — the two poles are not a hard binary[r1].
- **Compensatory angiogenesis**: where `SPP1+` TAMs are absent, the angiogenesis pole is occupied by `VCAN+` (BRCA, SKCM), `INHBA+` (STAD, ESCA) or `FN1+` (KIDNEY) TAMs; further cancer-restricted clusters `NLRP3`, `GPNMB`, `IL1B`, `PPARG`, `CX3CR1` also appear[r1].
- **Resident reference branch**: LYVE1+ interstitial TRM-like macrophages sit closer to the `C1QC+` pole by PAGA than to `CD14+` monocytes; the LYVE1+ transcriptome resembles HCC `FOLR2+` TAMs and fetal-liver macrophages (Sharma 2020) → a candidate **onco-fetal `FOLR2+` TAM** origin[r1]. In this knowledge base the resident-branch anchors are [[macro_lyve1_resident]] and [[macro_nlrp3_il1b]].

## Cross-modal Behavior

- **RNA** (`10x 5′ V3 scRNA-seq` + two-round Scanorama, bbknn): the axis is read as **per-cluster GSVA scores** on the angiogenesis and phagocytosis gene sets; the axis is defined at cluster level, so individual-cell extremes are not interpretable[r1].
- **Tissue-contrast (`HCL`, Han 2020)**: in matched **healthy** tissues (colon/liver/lung compendia re-clustered by Scanorama) the angiogenesis genes are **far lower** than in matched tumor → the program is **TME-induced**, not tissue-resident[r1].
- **Protein**: multi-color IHC in KIDNEY validated **CD68 / SPP1 / CD52** at protein level (FACS-grade concordance) — supporting the angiogenesis pole being a real cell state rather than a transcript artifact[r1]. CRC IHC confirmed DC-LAMP+ cDC in a T-cell hub context[r1].
- **Bulk prognosis** (`TCGA Cox`): high `SPP1` → **worse OS across cancers**; high `FN1` → worse survival in **KIDNEY**; high `VCAN` → worse survival in **SKCM**[r1].
- **Immunotherapy response** (`MEL`, Sade-Feldman cohort reanalyzed with SciBet): **`VCAN+` TAMs are lower in ICI responders**, while `C1QC+` TAMs are **unchanged** → the angiogenesis pole, not the phagocytosis pole, tracks response[r1].
- **Metabolic→angiogenic coupling (THCA)**: tumor-cell-derived **`PYCR1`** (undetectable in CD45+ cells) is up in tumor (median 9 vs 5, p=0.036) and **correlates with the `SPP1+` TAM proportion** (Spearman R=0.8, p=0.014) — a candidate proline-metabolism → angiogenic-TAM axis[r1].

## Specificity & Pitfalls

- **"Angiogenesis-high" is a signature score, not a vessel measurement**: no endothelial sprouting assay, no vessel density quantification was performed; the label is a transcriptional program score[r1].
- **`SPP1` and `VEGFA` are not macrophage-exclusive**: both are expressed by tumor cells, fibroblasts and endothelium; ambient RNA can inflate the score (see [[ambient_rna_contamination]], [[scrna_10x_3p]])[r1].
- **Program ≠ polarization label**: the same macrophage subsets co-express canonical M1 and M2 genes — see [[m1_m2_coexpression_caveat]]. Do not re-label the poles as "M2-like" (angiogenesis) and "M1-like" (phagocytosis)[r1].
- **`C1QC+` TAMs are unexpectedly M2-low**: the phagocytosis pole carries the classic complement/phagocytosis program (`C1QA/B/C`, `MRC1`, `CD163`) yet scores **low** on canonical M2 signatures — a direct warning against using `CD163/MRC1` as an M2 proxy in vivo[r1].
- **The axis is cancer-restricted in its carriers**: TAM identities are **cancer-restricted** (no universal macrophage cluster across the 15 cancers by heatmap 1F); a homologous pole in a new cancer must be established, not assumed[r1].
- **EXCLUSIVITY IS NOT UNIVERSAL**: `SPP1`/`C1QC` mutual exclusivity holds in CRC/BRCA but not UCEC — a hard "SPP1 xor C1QC" gate will mis-annotate UCEC cells[r1].
- **Compensatory ≠ equivalent**: `VCAN+`/`INHBA+`/`FN1+` TAMs are assigned to the angiogenesis pole by signature score, but whether they are functionally interchangeable with `SPP1+` TAMs is untested (no perturbation)[r1].
- **Survival associations are bulk, not single-cell**: TCGA Cox uses bulk tumor expression, so the `SPP1`/`FN1`/`VCAN` hazard signals cannot be attributed solely to the macrophage compartment[r1].
- **ICI association is one cohort, cross-platform**: MEL responders were re-scored with a classifier (`SciBet`) trained on the atlas rather than re-profiled — a transfer-learning step that adds its own error[r1].
- **PYCR1 correlation is n-limited**: Spearman R=0.8 at p=0.014 implies a very small sample (THCA n=10 patients) — treat as hypothesis-generating[r1].

## References

- [r1] Cheng, S., Li, Z., Gao, R., Xing, B., Gao, Y., Yang, Y., Qin, S., Zhang, L., Ouyang, H., Du, P., Jiang, L., Li, B., Yang, Y., Wang, J., Sun, X., Ren, Z., Yang, J., Zhang, Z., & Zhang, L. (2021). A pan-cancer single-cell transcriptional atlas of tumor infiltrating myeloid cells. Cell, 184(3), 792-809. 10.1016/j.cell.2021.01.010 | year: 2021 | if: 45.5 | weight: 43.0

## Notes

- Parent context: [[pan_cancer_myeloid_atlas_cheng2021]].
- **Lineage of the concept**: the SPP1/C1QC duality was first described in colorectal cancer (Zhang et al. 2020); this atlas generalizes it to 15 cancers and adds the **compensatory angiogenesis set** as the main new structural element[r1].
- **Reading order**: pole carriers — [[spp1_macrophage]], [[macro_c1qc_phagocytic]], [[macro_isg15_interferon]], [[macro_vcan_angiogenic]], [[macro_inhba_angiogenic]], [[macro_fn1_angiogenic]]; interpretational limit — [[m1_m2_coexpression_caveat]].
- **Signature tables** (angiogenesis / phagocytosis / M1 gene sets) live in the paper's Table S5 and are the operational definition of this page; the page records the axis logic, not the full gene list[r1].