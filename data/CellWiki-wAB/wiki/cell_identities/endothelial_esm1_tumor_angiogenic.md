---
id: endothelial_esm1_tumor_angiogenic
type: cell_identity
granularity: cell_state
title: ESM1+ Tumor-Specific Angiogenic Endothelial Cell
aliases: [Vascular_endothelial cell_ESM1, VEC_ESM1, ESM1+ endothelial cell, ESM1hi VEC, Tumor-specific VEC (vestibular schwannoma)]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_cxcl12_perivascular, endothelial_ackr1_hev_like, vs_fibroblast_sc_niche_stromal, vs_vascular_smooth_muscle]
core_signature:
  rna:
    pos: [VWF, PECAM1, EGFL7, ESM1, KDR, FLT1, NRP1]
    neg: [PTPRC, COL1A1, S100B]
  protein:
    pos: [CD31, CD34]
    neg: [CD45]
---

# ESM1+ Tumor-Specific Angiogenic Endothelial Cell

> **VS-specific** vascular endothelial cell (VEC) subgroup of vestibular schwannoma, defined by `+ESM1` on a pan-endothelial backbone (`VWF/PECAM1/EGFL7`)[r1]. It is one of the few endothelial clusters recovered **only** in tumor, paired with a tumor-specific mural cluster (`Vascular_smooth muscle_HIGDIB`, HIGD1B+), and it is the receiving end of the Schwann→vascular **VEGFA–NRP1/FLT1/KDR** signalling axis[r1].

## Contexts

### Homo sapiens · Nerve / Cerebellopontine Angle (Vestibular Schwannoma)
- **RNA** (`10x Genomics Chromium 3' scRNA-seq`, 7 sporadic VS + 2 normal great auricular nerves; 83,611 cells → 14 major cell types; vascular compartment 8,564 cells): +VWF[r1], +PECAM1[r1], +EGFL7[r1], +ESM1[r1], -PTPRC[r1], -COL1A1[r1], -S100B[r1]
- **Cluster identity** (`Vascular_endothelial cell_ESM1`): one of three VEC subgroups — `VEC_CCL23`, `VEC_CXCL12` (**mainly normal-nerve derived**) and `VEC_ESM1` (**VS-specific**)[r1]
- **Counterpart mural cluster**: `Vascular_smooth muscle_HIGDIB` (HIGD1B+) is likewise **VS-specific**, documenting **coordinated EC/VSMC remodelling** (see [[vs_vascular_smooth_muscle]])[r1]
- **Ligand–receptor** (`CellPhoneDB v2.1.4`, P<.05): Schwann–vascular interactions are **strengthened in VS**; top upregulated pairs are **VEGFA–NRP1, VEGFA–FLT1, VEGFA–KDR** — i.e. Schwann-derived VEGFA signalling through endothelial FLT1/KDR/NRP1[r1] (see [[schwann_vascular_vegfa_angiogenic_feedforward]])
- **Signalling source**: the hypoxic [[schwann_vegfa_angiogenic]] state (VEGFA/LOX/ADIRF/IGFBP5; terminal pseudotime phase)[r1]
- **Protein** (4-color TSA mIF, 44 VS vs 5 nerves): VEGFA fraction of S100B+ cells fast 0.72 vs slow 0.38, **P = 5.0 × 10⁻⁶**; HIF-1α fraction fast 0.22 vs slow 0.06, **P = 2.803 × 10⁻⁸** — the ligand side is protein-validated, this EC state is **not** stained in that panel (see [[mihc_codex]])[r1]
- **Growth axis**: macrophage M1/M2 proportions do **not** differ between slow and fast VS; the growth-associated clusters are Schwann_VEGFA, Schwann_SCN7A and Macrophage_CXCL3_CXCL2_CXCL8 (see [[vs_growth_rate_bulk_deconvolution_signature]])[r1]

## Distinguishing

- **vs [[endothelial_cxcl12_perivascular]] / `VEC_CXCL12`**: the VS `VEC_CXCL12` subgroup is **mainly normal-nerve derived**, whereas `VEC_ESM1` is **tumor-specific**[r1]; `ESM1` is the discriminating transcript, not the CXCL12 axis.
- **vs `VEC_CCL23`**: likewise a normal-nerve-dominant subgroup (CCL23+ venular-like), lacking `ESM1`[r1].
- **vs [[endothelial_ackr1_hev_like]]**: HEV-like endothelium is defined by `ACKR1` and supports lymphocyte entry; the state here is an angiogenic, tip/stalk-like ESM1+ EС under VEGFA stimulation[r1].
- **vs [[vs_vascular_smooth_muscle]]**: mural cells are `TAGLN/TPM2/ACTA2`-positive with subgroups `VSM_MYH11`, `VSM_CCL19` and the tumor-specific `VSM_HIGDIB`[r1]; EC identity requires `+PECAM1/+VWF/+EGFL7` and `-ACTA2/-TAGLN`[r2].
- **vs [[vs_fibroblast_sc_niche_stromal]]**: fibroblasts are `+DCN/+LUM/+COL1A1` and `-PECAM1/-VWF`[r1].
- **vs pan-[[endothelial_cell]]**: pan-endothelial gating (`PECAM1/CDH5/VWF/KDR`) is shared; `ESM1` plus VS-restriction is the added state definition[r1,r2].

## Annotation Pitfalls

- **`ESM1` is not EC-exclusive**: `ESM1` (endocan) is also expressed by tip cells in other tumors and by some stromal/endothelial-adjacent cells; gate with `+PECAM1/+VWF/+EGFL7` and `-PTPRC/-COL1A1`[r1].
- **Two-sample baseline**: only 2 normal great auricular nerves (N1, N2) were profiled, and isolated nerve is vulnerable to differential dissociation survivability — "tumor-specific" here means "not recovered from 2 normal nerves", not proven absent in vivo[r1].
- **Coordinated remodeling claim is compositional**: EC_ESM1 and VSM_HIGDIB being VS-restricted follows from cluster proportions; no spatial co-localisation or lineage proof was generated[r1].
- **L-R inference is not signalling proof**: VEGFA–FLT1/KDR/NRP1 enrichment comes from CellPhoneDB (P<.05) on cluster-level expression; no phospho-KDR or perturbation experiment was done. The ligand side is protein-validated (VEGFA/HIF-1α mIF), the receptor−activation side is not[r1].
- **Growth-rate attribution**: the endothelial state is **not** part of the deconvolution-based growth model; do not cite it as a growth predictor (see [[vs_growth_rate_bulk_deconvolution_signature]])[r1].
- **Do not merge with the VS stromal fibroblast page**: [[vs_fibroblast_sc_niche_stromal]] also occupies the VS perivascular/stromal niche, but is a `COL1A1/DCN`-positive mesenchymal cell[r1].

## References

- [r1] Huo, Z., et al. (2024). Single-cell transcriptomes reveal the heterogeneity and microenvironment of vestibular schwannoma. Neuro-Oncology, 26(3), 444-457. 10.1093/neuonc/noad201 | year: 2024 | if: 16.4 | weight: 15.4
- [r2] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7

## Notes

- Canonical Cell Ontology anchor: `CL:0000115`. Modelled as a `cell_state` of [[endothelial_cell]] (`parent: endothelial_cell`).
- **Synthesis position**: one node of the hypoxia-driven angiogenic circuit `hypoxic [[schwann_vegfa_angiogenic]] → VEGFA–FLT1/KDR/NRP1 → ESM1+ EC + HIGD1B+ VSMC`; formalised as [[schwann_vascular_vegfa_angiogenic_feedforward]].
- **Cohort context**: [[vestibular_schwannoma_sporadic_cohort_huo2024]]; platform [[scrna_10x_3p]]; validation arm [[mihc_codex]].
- **Open question**: this is a tip/stalk-like, VEGFA-responsive angiogenic EC; if a later study resolves tip-cell vs stalk-cell identity (`ESM1` tip vs `VWF/HEY1` stalk), split into separate states.