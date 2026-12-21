---
id: crc_endothelial_ps10_tip_angiogenic_proliferating
type: cell_identity
granularity: cell_state
title: CRC Tumor-Specific Endothelial Cell — Program pS10 (Basement-Membrane Collagens, Pro-Angiogenic, Tip-Cell Marker) with HIF1A+/CSF3+ Proliferating Cluster
aliases: [Tumour endothelial cell, CRC EC, pS10+ endothelial cell, Tip-cell-like EC, Proliferating EC, HIF1A+ CSF3+ EC, Tumour-specific endothelial cluster]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [lymphatic_endothelial_cell, pericyte, crc_caf_mycaf_acta2_contractile_cs26]
core_signature:
  rna:
    pos: [PECAM1, CDH5, HIF1A, CSF3]
    neg: [PROX1, LYVE1, PDPN]
---

# CRC Tumor-Specific Endothelial Cell (pS10)

> The **8 tumour-specific endothelial clusters** (plus 1 cluster shared with normal colon) of the colorectal-cancer vasculature, defined by the consensus-NMF program **pS10** — basement-membrane collagens, pro-angiogenic and tip-cell markers — and including a novel **proliferating** cluster (`HIF1A+`, `CSF3+`)[r1].

## Contexts

### Homo sapiens · Colon (primary colorectal cancer, MMRd and MMRp)
- **Taxonomy** (`consensus NMF` on `10x 3'` scRNA-seq, 371,223 cells / 34 MMRd + 28 MMRp patients): the endothelial compartment resolves into **8 tumour-specific clusters + 1 shared** (normal/tumour)[r1]
- **Program** (`consensus NMF`, stromal `pS*`): **pS10** = basement-membrane collagens + pro-angiogenic + tip-cell markers, **elevated in all tumour-specific endothelial clusters**; the reciprocal program **pS05** = interferon-stimulated genes / antigen presentation is **repressed** in tumour endothelium[r1]
- **Novel states**: tumour-specific **tip** and **proliferating** endothelial clusters; the proliferating cluster is **`HIF1A+`, `CSF3+`**[r1]
- **Topology** (`PAGA`): the endothelial compartment was analysed with PAGA for cluster similarity/lineage topology, alongside the fibroblast compartment[r1]
- **Vascular remodelling** (`fraction of endothelial compartment`): tumour vs normal stroma shows **↑ endothelial cells and pericytes**, and **↓ lymphatic endothelial cells** as a fraction of endothelial cells[r1]
- **Polarity** (`arterial/venous axis`): tumours show **altered arterial/venous polarity** relative to normal colon vasculature[r1]
- **MMR status**: **no significant MMRd vs MMRp difference** in the endothelial compartment — unlike the T/NK/ILC compartment (MMRd-enriched CXCL13+ T cells, PDCD1+ γδ-like T cells) and unlike the stromal pS13 activity difference[r1]
- **Spatial** (`imaging`): dilated vessels are a landmark of the **colonic luminal margin** in tumours, where inflammatory CAF pS13 sits around them (see [[crc_caf_mmp3_cxcl8_icaf_luminal_vessel]]); scRNA-seq **did not sample through the invasive border**, so vessel-position claims come from imaging[r1]

## Distinguishing

- **vs [[lymphatic_endothelial_cell]]**: `PROX1+ LYVE1+ PDPN+` lymphatic ECs are a distinguishable endothelial subset and are **reduced** as a fraction of endothelial cells in tumour stroma; this page's pS10 state is a blood-vessel (tip/proliferating/angiogenic) programme, not lymphatic[r1].
- **vs [[pericyte]] / [[smooth_muscle_cell]]**: mural cells share the smooth-muscle program `pS01` with myCAFs and are **increased** in tumour stroma (see [[crc_caf_mycaf_acta2_contractile_cs26]]); the endothelial gate itself is `+PECAM1(CD31)/+CDH5` with mural programs absent (per the lineage page [[endothelial_cell]]). Increase in mural cells must not be read as an increase of pS10 EC.
- **vs [[crc_caf_mycaf_acta2_contractile_cs26]]**: fibroblasts and endothelial cells were resolved as two **separate PAGA manifolds** — do not merge "stromal" claims across them; the shared `pS*` prefix signals a shared program namespace, not a shared lineage.
- **Tip vs proliferating sub-states**: tip-cell markers and proliferation are reported as **separate cluster features** within the tumour-specific set; treat the `HIF1A+`/`CSF3+` proliferating cluster as a distinct angiogenic state from the tip cluster rather than one composite "sprouting EC" type[r1].
- **Naming caution**: the tumour endothelial clusters are **atlas cluster labels**; `pS10` is a **program**, not a marker gene. Per the schema, no per-cluster page is created for endothelium here.

## Annotation Pitfalls

- **Tumour-vs-normal endothelial deconvolution is a fraction problem**: because tumour stroma is dominated by fibroblasts and lymphoid compartments are remodelled, report endothelial findings as **fraction of the endothelial compartment**, not as fraction of all cells — the atlas reports the shift that way.
- **`pS05` repression is a program-level readout**: losing ISG/antigen-presentation activity in tumour EC is not the same as losing `PECAM1`/`CDH5`; droplet dropout of adhesion markers in tumour vessels can mimic "non-EC" phenotypes.
- **Pericyte/vessel-fragment artefact**: tumour pericytes express the contractile program `pS03` (shared with myCAF) and SMC/pericyte `pS01`; dissociation artefacts that capture mural fragments can surface as `ACTA2+`/mural-like "endothelial" clusters.
- **Tumour-specific ≠ all cells of the vessel**: the **shared** endothelial cluster (1 of 9) represents the normal-like state; absence of the tumour-specific programme must not be read as "normal tissue contamination".
- **MMRd/MMRp**: the endothelial compartment is **MMRd/MMRp-equivalent** in this atlas; do not carry immune-compartment MMR-status differences (CXCL13+ T cells, pTNI18) onto endothelium.
- **Border caveat**: invasive-border vasculature was **not sampled by scRNA-seq**; the luminal-margin dilated vessels are an imaging observation[r1].

## References

- [r1] Pelka, K., Hofree, M., Chen, J. H., Sarkizova, S., Pirl, J. D., Jorgji, V., Bejnood, A., Dionne, D., Ge, W. H., Xu, K., Chao, S. X., Zollinger, D. R., Lieb, D. J., Reeves, J. W., Fuhrman, C. A., Hoang, M. L., Delorey, T., Nguyen, L. T., Waldman, J., Malani, D., ... & Regev, A. (2021). Spatially organized multicellular immune hubs in human colorectal cancer. Cell, 184(18), 4734-4752. 10.1016/j.cell.2021.08.003 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **`cl_id` note**: `CL:0000115` (endothelial cell) borrowed; `parent: endothelial_cell` — this is a tumour-associated **state** (angiogenic/tip/proliferating pole, program pS10), not a distinct lineage.
- **Compartment scale**: of 371,223 cells, **15,457 were stromal** (fibroblast + endothelial + mural), and **stromal cells were excluded from the patient-level co-variation analysis** (insufficient cells per sample) — hence no hub edge is derived for endothelium in this atlas[r1].
- **Atlas-internal structure**: 88 cell subsets, 204 consensus-NMF programs; stromal programs use the `pS*` prefix (pS10, pS05 for endothelium; pS13, pS03, pS01 for fibroblast/mural)[r1].
- **External validation**: TCGA, Jorissen and Marisa bulk cohorts plus Lee et al. 2020 CRC scRNA-seq were used for the MMR-status and abundance associations; the **endothelial findings are not part of the MMR-status claims**[r1].
- **"Tip-cell marker" is a program annotation**: the tip-cell signature comes from consensus NMF, not from an in-situ tip-cell staining in this study; `HIF1A+`/`CSF3+` designates the proliferating cluster — hypoxia-driven, and consistent with the necrotic, necrosis-rich luminal interface seen in 7/8 specimens[r1].