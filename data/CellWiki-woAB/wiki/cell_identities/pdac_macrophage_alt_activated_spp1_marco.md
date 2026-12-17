---
id: pdac_macrophage_alt_activated_spp1_marco
type: cell_identity
granularity: cell_state
title: PDAC Alternatively-Activated Macrophage (SPP1+ LY6E+ MARCO+)
aliases: [PDAC alternatively activated macrophage, M2-like TAM (Elyada 2019), SPP1+ macrophage, MARCO+ macrophage, tumor-exclusive macrophage subcluster]
cl_id: CL:0000235
parent: macrophage
confused_with: [macrophage, monocyte, pdac_cdc1_clec9a_batf3_ido1, neutrophil]
core_signature:
  rna:
    pos: [SPP1, LY6E, MARCO, CD68]
    neg: [CD3E, MS4A1]
---

# PDAC Alternatively-Activated Macrophage (SPP1+ LY6E+ MARCO+)

> Human PDAC macrophage state recovered **only from tumor** and annotated as "alternatively activated"; defined by `SPP1`, `LY6E`, `MARCO` on a macrophage background, and interpreted in the source as immunosuppressive.

## Contexts

### Homo sapiens · Pancreas (PDAC / tumor)
- **RNA** (`10x Chromium v2 scRNA`): +SPP1[r1], +LY6E[r1], +MARCO[r1], on a macrophage background +CD68[r1], -CD3E[r1], -MS4A1[r1] (lymphoid-lineage exclusion); the source marks this as a **tumor-exclusive subcluster within the monocyte/macrophage compartment**[r1]
- **Functional annotation**: "alternatively activated" / immunosuppressive program[r1]
- **Neutrophil-marker bleed-in**: `S100A8`, `S100A9`, `G0S2` neutrophil markers **appear inside the monocyte/macrophage subclusters** in this dataset — i.e. `S100A8/A9+` does not cleanly separate a neutrophil cluster from macrophages here[r1]
- **Myeloid composition context**: the human viable-cell fraction is immune-dominated (~89%); mouse KPC tumors are ~87% myeloid (macrophages + neutrophils)[r1]

### Homo sapiens · Pancreas (adjacent-normal, PDAC resection margin)
- **RNA** (`10x Chromium v2 scRNA`): this `SPP1+ LY6E+ MARCO+` state is **not** recovered from adjacent-normal pancreas[r1]
- **Caveat**: tumor exclusivity is a tissue-compartment observation from 6 untreated primary PDAC vs 2 adjacent-normal pancreata; it is not a statement that normal-tissue macrophages cannot express `SPP1`[r1]

## Distinguishing

- **vs [[macrophage]] (generic)**: the state-level axis is the `+SPP1 +LY6E +MARCO` triad plus tumor exclusivity[r1]. Do not substitute the generic `C1QA/C1QB/C1QC/APOE/MRC1/CD163` signature (that is the pan-macrophage anchor) for the state gate, and do not use `CD163/MRC1` alone to call an "alternatively activated" state here — the source's alternative-activation label rests on the `SPP1/LY6E/MARCO` cluster, not on `CD163/MRC1`[r1].
- **vs [[monocyte]]**: monocytes are the non-macrophage arm of the same combined monocyte/macrophage compartment in this dataset; because `S100A8`, `S100A9`, `G0S2` bleed into monocyte/macrophage subclusters, **`S100A8/A9+` alone cannot exclude monocyte identity nor prove neutrophil identity**[r1]. Use the `SPP1/LY6E/MARCO` triad for this state.
- **vs [[neutrophil]]**: in this dataset `S100A8/S100A9/G0S2` are explicitly reported as shared between neutrophils and the monocyte/macrophage subclusters, so a neutrophil compartment cannot be gated out by those genes alone[r1].
- **vs [[pdac_cdc1_clec9a_batf3_ido1]]**: cDC1 are `+CLEC9A +BATF3 +IRF8` with high `IDO1` and lack the `SPP1/MARCO` macrophage program[r1]. `MARCO` is a scavenger receptor shared with macrophage lineages generally — it is not DC-defining[r1].
- **"M2/alternative activation" is an annotation, not a validated polarization assay**: the source does not report `MRC1(CD206)/CD163/ARG1/IL10` induction or an in-vitro polarization control for this subcluster, so treat "alternatively activated" as the paper's descriptive label[r1].

## References

- [r1] Elyada, E., Bolisetty, M., Laise, P., Flynn, W. F., Courtois, E. T., Burkhart, R. A., ... & Tuveson, D. A. (2019). Cross-species single-cell analysis of pancreatic ductal adenocarcinoma reveals antigen-presenting cancer-associated fibroblasts. Cancer Discovery, 9(8), 1102-1123. 10.1158/2159-8290.CD-19-0094 | year: 2019 | if: 29.7 | weight: 26.2

## Notes

- **Cross-species caveat**: mouse KPC tumors (~87% myeloid) are dominated by macrophages + neutrophils, but this specific `SPP1+ LY6E+ MARCO+` state is a **human** cluster in this batch; do not port it to KPC data without re-derivation[r1].
- **Do not conflate with `APC` (antigen-presenting cell) biology**: in this paper "antigen-presenting" (apCAF) refers to MHC-II+ fibroblasts, a separate compartment — `MARCO+` macrophages are not the source's antigen-presenting population[r1].
- **Cluster provenance**: the id strips paper-local cluster numbering; the source label "tumor-exclusive alternatively activated macrophage subcluster" is retained in `aliases`[r1].
- **Related atlas page**: [[elyada2019_pdac_cross_species_scrna_atlas]]; sampling/yield caveats in [[pdac_tme_immune_bias_low_fibroblast_yield]].