---
id: endoneurial_fibroblast_lama2_sox9
type: cell_identity
granularity: cell_state
title: Endoneurial Fibroblast (LAMA2+ SOX9+ CDKN2A+ OSR2+; VS-Dominant)
aliases: [Fibroblast_LAMA2, LAMA2+ fibroblast, SOX9+ endoneurial fibroblast, Endoneurial fibroblast (nerve), VS fibroblast, Fibroblast_LAMA2 VS]
cl_id: CL:0000057
parent: fibroblast
confused_with: [vs_fibroblast_sc_niche_stromal, fibroblast_col15a1_progenitor, perineurial_cell, schwann_cell]
core_signature:
  rna:
    pos: [DCN, MGP, COL1A2, APOD, LAMA2, SOX9, CDKN2A, OSR2]
    neg: [DPT, SFRP2, S100B, PECAM1]
  protein:
    pos: [SOX9]
    neg: [DPT]
---

# Endoneurial Fibroblast (LAMA2+ SOX9+ CDKN2A+ OSR2+; VS-Dominant)

> The **predominant fibroblast of vestibular schwannoma (VS)** — the **endoneurial** fibroblast type, defined by `SOX9/CDKN2A/OSR2`-high on a pan-fibroblast backbone (`DCN/MGP/COL1A2/APOD`)[r1]. It is the mirror image of the **epineurial** fibroblasts (`Fibroblast_C7`, `Fibroblast_IGFBP6`, `Fibroblast_CFD`, `Fibroblast_PRG4`; `DPT/SFRP2`-high), which are **exclusively found in normal nerve**[r1]. mIF confirms the partition in situ: SOX9+ cells are detected in VS but barely in normal nerve, while DPT+ cells are confined to the **epineurial sheath** of normal nerve and barely detectable in VS[r1].

## Contexts

### Homo sapiens · Nerve / Cerebellopontine Angle (Vestibular Schwannoma)
- **RNA** (`10x Genomics Chromium 3' scRNA-seq`, 7 sporadic VS + 2 normal great auricular nerves; 83,611 cells; **11,435 fibroblasts → 5 subclusters**): +DCN[r1], +MGP[r1], +COL1A2[r1], +APOD[r1], +LAMA2[r1], +SOX9[r1], +CDKN2A[r1], +OSR2[r1], -DPT[r1], -SFRP2[r1], -S100B[r1], -PECAM1[r1]
- **Cluster identity**: `Fibroblast_LAMA2` — the endoneurial subtype and the **predominant fibroblast of VS**[r1]
- **Program / GO**: the endoneurial state carries the VS-associated matrix/nerve-remodelling programme; the epineurial clusters are not recovered from tumor[r1]
- **Protein / spatial** (`4-color TSA mIF` on 44 VS vs 5 normal auricular nerves; anti-SOX9 ab185230, anti-DPT 10537-1-AP, DAPI): **SOX9+ cells detected in VS but barely in normal nerve**; **DPT+ cells confined to the epineurial sheath in normal nerve and barely detectable in VS**[r1] — see [[mihc_codex]] and [[nerve_compartment_spatial_reorganization_vs]]
- **Compartmental consequence**: the normal-nerve **epineurium/endoneurium spatial architecture is destroyed in VS**; VS is fibroblast-rich but with a fibroblast composition inverted relative to nerve[r1]
- **Cohort composition**: normal nerves are dominated by vascular cells + fibroblasts, whereas VS are enriched in Schwann cells + immune cells — i.e. absolute fibroblast share falls while the endoneurial subtype takes over[r1]

### Homo sapiens · Nerve (normal great auricular nerve)
- **RNA** (`10x scRNA-seq`, N1/N2): *inherits Vestibular Schwannoma* — fibroblasts here are the **epineurial** clusters `Fibroblast_C7`, `Fibroblast_IGFBP6`, `Fibroblast_CFD`, `Fibroblast_PRG4` (`+DPT`, `+SFRP2`), which are **exclusive to normal nerve**[r1]

## Distinguishing

- **vs [[vs_fibroblast_sc_niche_stromal]]**: the VS stromal fibroblast (`DCN/LUM/CYP1B1/OGN/VIT`) is the local stromal-niche analogue and a **signalling hub** (FGF/PSAD/MDK/IGF/ANGPTL/CXCL); `Fibroblast_LAMA2` is defined by the **endoneurial** programme `LAMA2/SOX9/CDKN2A/OSR2` — a different study's naming of the same anatomical compartment, so cross-check `core_signature` before merging[r1].
- **vs [[fibroblast_col15a1_progenitor]]**: the universal progenitor fibroblast is `COL15A1/PI16/DPT`-positive (epineurial-like); this state is `DPT`-negative and `SOX9`-positive[r1,r2].
- **vs [[perineurial_cell]]**: perineurial cells are a distinct nerve-sheath lineage (`CLDN1/SLC2A1/GLUT1`-type barrier phenotype) that is a separate major cell type in this cohort — do not fold them into fibroblasts[r1].
- **vs [[schwann_cell]]**: Schwann cells are `+S100B/+SOX10/+MPZ/+PLP1`; note `SOX9` is shared by both glia and this endoneurial fibroblast, so **`SOX9` alone cannot discriminate** — pair with `+DCN/+COL1A2/+LAMA2` and `-S100B`[r1].
- **vs epineurial VS fibroblast clusters**: `Fibroblast_C7/IGFBP6/CFD/PRG4` are `DPT/SFRP2`-high and **absent from VS**[r1].

## Annotation Pitfalls

- **`SOX9` is a shared glial/fibroblast marker**: SOX9 is expressed by Schwann cells and by endoneurial fibroblasts; the mIF SOX9 quantification must be read as "endoneurial/non-Schwann stromal SOX9", and single-marker SOX9 staining cannot be assigned to fibroblasts without a negative S100B gate[r1].
- **`LAMA2` is not fibroblast-exclusive**: laminin-α2 is a basement-membrane component expressed also by Schwann cells and perineurial cells; gate with `+DCN/+COL1A2/+APOD`[r1].
- **Epineurial absence is a proportion claim on a 2-nerve baseline**: N1/N2 are 2 isolated great auricular nerves vulnerable to differential dissociation survivability; the epineurial sheath is mechanically tough and may be lost during dissociation, so "exclusive to normal nerve" is not proof of absence in VS[r1].
- **Spatial reorganization is descriptive**: the mIF result documents marker redistribution (SOX9+ in VS, DPT+ in nerve sheath), which supports compartment-level remodelling but is **not** a lineage-tracing or mechanistic proof; see [[nerve_compartment_spatial_reorganization_vs]][r1].
- **Fibroblast cluster naming differs across studies**: `Fibroblast_LAMA2` (Huo 2024) and `vs_fibroblast_sc_niche_stromal` (Dong 2025) describe overlapping VS stromal territory with **different marker panels** — do not double-count them as independent evidence.
- **Not a growth predictor**: fibroblasts were not among the three growth-associated clusters used in the bulk deconvolution model (see [[vs_growth_rate_bulk_deconvolution_signature]])[r1].

## References

- [r1] Huo, Z., et al. (2024). Single-cell transcriptomes reveal the heterogeneity and microenvironment of vestibular schwannoma. Neuro-Oncology, 26(3), 444-457. 10.1093/neuonc/noad201 | year: 2024 | if: 16.4 | weight: 15.4
- [r2] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7

## Notes

- Canonical Cell Ontology anchor: `CL:0000057`. Modelled as an **anatomically-specified** `cell_state` of [[fibroblast]] (`parent: fibroblast`); the tissue-resident label ("endoneurial") is retained because the discriminating signal is a nerve-compartment programme, not a polarization state.
- **Synthesis position**: the VS-vs-nerve fibroblast inversion is the stromal half of [[nerve_compartment_spatial_reorganization_vs]]; the glial half is [[schwann_vegfa_angiogenic]] expansion against [[schwann_prx_myelinating_mature]] loss.
- **Cohort context**: [[vestibular_schwannoma_sporadic_cohort_huo2024]]; platform [[scrna_10x_3p]]; validation arm [[mihc_codex]].
- **Open question**: whether SOX9+ endoneurial fibroblasts are a VS-expanded native endoneurial population or a tumor-induced new fibroblast state — resolvable only with lineage tracing or spatial profiling.