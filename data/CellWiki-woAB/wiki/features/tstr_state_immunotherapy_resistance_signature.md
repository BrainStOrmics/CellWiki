---
id: tstr_state_immunotherapy_resistance_signature
type: feature
feature_kind: program
title: TSTR (Stress-Response T Cell) Signature as a Pan-Cancer Immunotherapy-Resistance Axis
aliases:
- TSTR signature
- TSTR-high / TFH-low axis
- stress-response T cell resistance signature
- HSPA1A/HSPA1B T cell program
- TSTR-TFH ratio
modalities:
- rna
- spatial
key_cells:
- cd8_t_tstr_hspa1a_stress_response
- cd4_t_tstr_hspa1a_stress_response
- cd8_t_isg15
---

# TSTR (Stress-Response T Cell) Signature as a Pan-Cancer Immunotherapy-Resistance Axis

> A **two-compartment ratio signature**, not a single-marker gate: the combination of a **high CD4/CD8 TSTR compartment with a low CD4 TFH compartment** is what associates with poor immune-checkpoint-blockade (ICB) response in renal cell carcinoma and melanoma. The stress program itself is `HSPA1A`/`HSPA1B`-high with the highest NF-κB signalling of any T cell state, sitting on a **divergent Monocle3 branch** off the TN → t-TEFF axis[r1].

## Composition / Mapping

- **Anchor genes**: `HSPA1A`, `HSPA1B` (heat-shock proteins) are the state's defining transcripts; **NF-κB signalling** is the highest of any T cell state[r1]
- **Cell carriers**: [[cd8_t_tstr_hspa1a_stress_response]] (CD8 TSTR, cluster c4) and [[cd4_t_tstr_hspa1a_stress_response]] (CD4 TSTR, cluster c4) — both states exist in both lineages and are strongly co-occurring[r1]
- **Second axis of the ratio**: the **CD4 TFH compartment** — a low TFH fraction is the co-requirement; the module structure linking TEX + TREG + TFH is [[tex_treg_tfh_tumor_cooccurrence_module]][r1]
- **Not a single-state predictor**: at baseline, **no single T cell state** distinguishes responders (R) from non-responders (NR); the reported separation is the ratio combination high TSTR + low TFH[r1]
- **Co-occurring states**: CD4/CD8 TSTR co-occur with CD4/CD8 ISG states ([[cd8_t_isg15]]) in the Ro/e co-occurrence analysis — the stress and IFN modules are neighbours, not alternatives[r1]
- **Genomic correlates**: in CPI1000+, **clonal TMB** correlates positively with CD4/CD8 TSTR (as with CD8 TEX and CD8 TISG) — TSTR is not simply a low-TMB phenomenon[r1]
- **Aggressive tumour phenotypes** where CD4/CD8 TSTR are associated: TNBC, rectal adenocarcinoma, HCC, HNSC, and NSCLC in smokers[r1]

## Cross-modal Behavior

- **RNA (`scRNA`, pan-cancer 308,048 T cells / 16 cancers + 9 normal tissues / 27 datasets)**: `HSPA1A`/`HSPA1B`-high; the TSTR clusters are resolved in both the CD8 (14 clusters) and CD4 (12 clusters) partitions[r1]
- **Spatial (`CosMx`, subcellular, NSCLC + HCC)**: `CD3D+ HSPA1A/HSPA1B+` T cells localise **mainly within lymphocyte aggregates (LAs)** near the tumour bed / myeloid-enriched stroma[r1]
- **Spatial (`Visium/SRT`, 6 cancer types, 33 sections)**: TSTR maps primarily to **LAs or likely tertiary lymphoid structures**, within tumour beds/edges, predominantly **near or within hypoxic cancer-cell domains**; `HSPA1A/B` correlates with hypoxia transcription-factor activity in a subset of cancer types[r1]
- **In situ RNA (`RNAscope`, melanoma LN metastasis)**: `HSPA1B` detected in **peritumoral lymphocytes and melanoma cells** — note the cancer-cell signal is expected and is why bulk scores are uninterpretable[r1]
- **Bulk (`TCGA`, `CPI1000+`)**: bulk correlates exist for **TEX and TISG**, but **not for TSTR** — see the deconvolution caveat below[r1]
- **Protein layer**: no dedicated TSTR protein panel was reported; the spatial layers substitute for it[r1]

## Specificity & Pitfalls

### Response-direction evidence (all [r1])

- **Baseline (R vs NR)**: no single-state difference. **The combination high CD4/CD8 TSTR + low CD4 TFH** associates with poor ICB response in **RCC and melanoma**[r1]
- **BCC**: CD4/CD8 TSTR enriched in NR **pre-** and especially **post-ICB**; `HSPA1A/B` up in NR vs R and post vs pre (**FDR < 2.2e-16**)[r1]
- **NSCLC**: CD8 TSTR enriched in LN metastases vs primary pre-ICB; CD4/CD8 TSTR greater in NR **during treatment**; `HSPA1A/B` up in LN-Met and NR[r1]
- **RCC**: CD8/CD4 TSTR enriched in ICB-exposed tumours; CD4 TSTR enriched in NR[r1]
- **Breast cancer**: CD4/CD8 TSTR fractions increased **2–3×** in on-treatment tumours with **limited/no clonal expansion** (p=0.015, p=0.026) — a stress axis uncoupled from clonal expansion[r1]
- **TNBC**: `HSPA1A/B` up in NR with **paclitaxel alone**, **not** with paclitaxel + anti-PD-L1 — a regimen-dependent readout[r1]
- **Neoantigen-specific (MANA) CD8 cells**: CD8 TSTR enriched in **non-MPR** tumours; `HSPA1A/B` significantly higher in non-MPR vs MPR (**FDR < 2.2e-16**) — **not** seen in viral-specific CD8, i.e. the stress association is antigen-context-dependent[r1]
- **Urothelial exception**: the TSTR-high/TFH-low rule does **not** apply in urothelial cancer, where a **TGF-β fibroblast** mechanism dominates instead — do not generalise the axis pan-cancer[r1]

### Pitfalls

- **Bulk deconvolution is unreliable for TSTR**: `HSPA1A`/`HSPA1B` are also expressed by **cancer cells** and other lineages (confirmed by RNAscope `HSPA1B+` melanoma cells), so a bulk TSTR score cannot be attributed to T cells — single-cell resolution is required[r1]
- **No single-state baseline rule**: reading the paper as "TSTR(+)=resistant" misstates the finding — the ratio with TFH is the predictor, and the baseline single-state test was **negative**[r1]
- **Dissociation artefact question is settled only by in situ data, not by assumption**: the atlas confirms `HSPA1A/B` in situ (RNAscope, CosMx, Visium) and does **not** dismiss the state as whole-cluster artifact — the reasoning and its limits are in [[dissociation_heat_shock_artifact_in_situ_control]]; the generic program is [[dissociation_stress_signature]][r1]
- **TSTR ≠ TISG ≠ TSEN**: TSTR (`HSPA1A/B`, NF-κB) is a distinct cluster from the IFN-stimulated state ([[cd8_t_isg15]]) and the senescent state ([[cd8_t_senescent_tsen_state]]) — the three are adjacent stress-adjacent states, not synonyms[r1]
- **Spatial caveat**: Visium lacks single-cell resolution and **may miss diffuse infiltrates**, so "TSTR sits in LAs" is biased toward aggregated cells[r1]
- **Hypoxia is a co-variable, not a proven cause**: the spatial enrichment in hypoxic cancer-cell domains plus the TSTR↔hypoxia-TF correlation are compositional observations; no perturbation establishes hypoxia as the inducer[r1]
- **Clonal-expansion decoupling**: the breast on-treatment result (TSTR ↑ 2–3× with limited/no clonal expansion) means TSTR abundance cannot be read as a proxy for tumour-reactive clonality[r1]

## References

- [r1] Chu, Y., et al. (2023). Pan-cancer T cell atlas links a cellular stress response state to immunotherapy resistance. Nature Medicine. 10.1038/s41591-023-02371-y | year: 2023 | if: 58.7 | weight: 57.2

## Notes

- Cohort frame: [[pan_cancer_t_cell_atlas_chu2023]] — 308,048 T cells / 486 samples / 324 individuals / 27 datasets / 16 cancer types + 9 normal tissues[r1]
- Carriers: [[cd8_t_tstr_hspa1a_stress_response]], [[cd4_t_tstr_hspa1a_stress_response]]; the TFH partner axis is documented in [[tex_treg_tfh_tumor_cooccurrence_module]]
- Integration stack behind the claim: [[seurat_v4_rpca_pancancer_t_cell_integration]]
- Artifact-control logic: [[dissociation_heat_shock_artifact_in_situ_control]]
- **Read the finding as a ratio, not a marker**: `high CD4/CD8 TSTR + low CD4 TFH` → poor ICB response (RCC, melanoma); confirmed in BCC, NSCLC, RCC, breast, and in MANA-specific CD8 T cells (TNBC)[r1]
- **Limitation carried by the atlas itself**: limited paired scTCR-seq and no paired primary–metastatic data[r1]