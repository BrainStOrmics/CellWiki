---
id: pdac_cdc1_clec9a_batf3_ido1
type: cell_identity
granularity: cell_state
title: PDAC cDC1 (CLEC9A+ BATF3+ IRF8+ IDO1-high Dendritic Cell)
aliases: [PDAC cDC1, conventional DC type 1 (Elyada 2019), CLEC9A+ DC, BATF3+ IRF8+ DC, IDO1-high DC]
cl_id: CL:0000990
parent: dendritic_cell
confused_with: [dendritic_cell, pdac_macrophage_alt_activated_spp1_marco, macrophage]
core_signature:
  rna:
    pos: [CLEC9A, BATF3, IRF8, IDO1, HLA-DRA]
    neg: [CD3E, MS4A1]
---

# PDAC cDC1 (CLEC9A+ BATF3+ IRF8+ IDO1-high Dendritic Cell)

> Human PDAC conventional type-1 dendritic cell (`CLEC9A+ BATF3+ IRF8+`) with notably **high `IDO1`**; the `CD1A+ CD207+` Langerhans-like DCs are a separate population in the same tumors.

## Contexts

### Homo sapiens · Pancreas (PDAC / tumor)
- **RNA** (`10x Chromium v2 scRNA`): +CLEC9A[r1], +BATF3[r1], +IRF8[r1], hi:IDO1[r1], on a DC background +HLA-DRA[r1], -CD3E[r1], -MS4A1[r1] (lymphoid-lineage exclusion)
- **Companion DC population (separate)**: a **Langerhans-like** DC subpopulation defined by `CD1A` and `CD207` (langerin) is present in the same tumors; it is **not** this cDC1 cluster and must be annotated separately[r1]
- **Myeloid context**: human viable cells are ~89% immune; the source reports the myeloid compartment as macrophages, neutrophils, an "alternatively activated" macrophage subcluster ([[pdac_macrophage_alt_activated_spp1_marco]]), Langerhans-like DCs, and this cDC1 cluster[r1]
- **IDO1-high caveat**: `IDO1` elevation is reported at the **transcript level in this cluster**; the source does not report `IDO1` protein or kynurenine-pathway activity assays for it[r1]

### Homo sapiens · Pancreas (adjacent-normal, PDAC resection margin)
- **RNA** (`10x Chromium v2 scRNA`): the cDC1 cluster is recovered within the tumor-containing tissue; no tumor-exclusivity is claimed for it (unlike the exhausted CD8 subset and the `SPP1+` macrophage, which the source explicitly labels tumor-exclusive)[r1]
- **Caveat**: DC abundance in this dataset is low (immune-dominated viable fraction, myeloid-biased), so absence/presence calls from tissue compartment alone are weak; require per-sample counts before treating this as a distribution claim[r1]

## Distinguishing

- **vs [[dendritic_cell]] (generic anchor)**: the generic DC page is the pan-DC anchor (`HLA-DRA/HLA-DPB1/FLT3` with `CLEC9A/XCR1` cDC1 or `CD1C/FCER1A` cDC2 options); this page is the **PDAC cDC1 state**, whose discriminating content is `CLEC9A + BATF3 + IRF8` **plus high `IDO1`**[r1]. Note `CD1C`/`FCER1A` (cDC2) and `LILRA4`/`TCF4` (pDC) are **not** part of this signature[r1].
- **vs Langerhans-like DCs (`CD1A+ CD207+`) in the same dataset**: mutually exclusive marker sets; `CD207`(langerin) positivity with `CD1A` indicates the Langerhans-like population, whereas `CLEC9A/BATF3` indicates cDC1[r1]. Do not merge the two into one "DC" cluster when re-annotating these data.
- **vs [[pdac_macrophage_alt_activated_spp1_marco]]**: macrophages are `+SPP1 +LY6E +MARCO`; cDC1 are `+CLEC9A +BATF3 +IRF8` and `+IDO1`-high[r1]. Do not gate DCs with `IDO1` alone: `IDO1` is also a myeloid/inflammatory-tissue gene and the source reports it only for this cluster — a single-gene `IDO1` gate would need an accompanying DC-lineage control (`HLA-DRA/FLT3/CLEC9A/BATF3`)[r1].
- **Name-collision warning**: `BATF3` and `IRF8` are transcription factors that define cDC1 across tissues — their presence is necessary but not PDAC-specific; the PDAC-specific content of this page is the `IDO1-high` state, which should be marked as a **state**, not a new lineage[r1].

## References

- [r1] Elyada, E., Bolisetty, M., Laise, P., Flynn, W. F., Courtois, E. T., Burkhart, R. A., ... & Tuveson, D. A. (2019). Cross-species single-cell analysis of pancreatic ductal adenocarcinoma reveals antigen-presenting cancer-associated fibroblasts. Cancer Discovery, 9(8), 1102-1123. 10.1158/2159-8290.CD-19-0094 | year: 2019 | if: 29.7 | weight: 26.2

## Notes

- **Cross-species caveat**: mouse KPC tumors in this study contain substantially fewer B/T lymphocytes than human tumors; DC-side cross-species transfer of the `IDO1-high` state is not reported by the source and should not be assumed[r1].
- **Granularity**: recorded as `cell_state` under `parent: dendritic_cell`, because `CLEC9A/BATF3/IRF8` define a cDC1 lineage and the PDAC-specific claim is the `IDO1-high` state within it[r1].
- **Cluster provenance**: the id strips paper-local cluster numbering; the source label "cDC1 (CLEC9A, BATF3, IRF8, high IDO1)" is retained in `aliases`[r1].
- **Related atlas page**: [[elyada2019_pdac_cross_species_scrna_atlas]].