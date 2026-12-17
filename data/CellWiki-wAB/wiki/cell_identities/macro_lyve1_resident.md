---
id: macro_lyve1_resident
type: cell_identity
granularity: cell_state
title: LYVE1+ FOLR2+ Tissue-Resident Nerve Macrophage
aliases: [M08_Macro-LYVE1, M08, LYVE1+ macrophage, FOLR2+ tissue-resident macrophage, Perivascular macrophage (nerve), M08_Macro-LYVE1 resident]
cl_id: CL:0000235
parent: macrophage
confused_with: [spp1_macrophage, macro_nlrp3_il1b, macro_apoc1, monocyte]
core_signature:
  rna:
    pos: [LYVE1, FOLR2, CD68, C1QA, MRC1]
    neg: [SPP1, S100A8, NLRP3]
  protein:
    pos: [CD68, LYVE1]
    neg: [SPP1]
---

# LYVE1+ FOLR2+ Tissue-Resident Nerve Macrophage

> Perivascular/tissue-resident macrophage of the pancreatic nerve compartment (`LYVE1+ FOLR2+ SPP1−`); the dominant macrophage state of **non-invaded** nerves and the inferred source state of the `LYVE1 → SPP1` perineural switch.

## Contexts

### Homo sapiens · Pancreas (PDAC / non-invaded nerve)
- **RNA** (`10x 3' scRNA-seq`): +LYVE1[r1], +FOLR2[r1], +CD68[r1], +C1QA[r1], +MRC1[r1], -SPP1[r1], -S100A8[r1]
- **Nerve-spot composition** (`RCTD`-deconvolved Visium): **~85% of the macrophage/monocyte fraction of non-invaded nerve spots**[r1]
- **Protein in situ** (`mIHC`): **CD68+ LYVE1+ SPP1−**[r1]
- **Patient stratification** (`Ro/e`, low-NI vs high-NI): **enriched in low-NI tumors**[r1]
- **Juxta-neural context**: among the cell states enriched in **non-invaded** nerves, together with `B03_GCB-RGS13`, `T10_CD4_Tfh-like-CXCL13`, `M04_cDC-LAMP3`, `F02_Progenitor-CAF-DPT` and plasma cells[r1]

### Homo sapiens · Pancreas (PDAC / invaded nerve)
- **RNA** (`10x 3' scRNA-seq`): *inherits Pancreas (PDAC / non-invaded nerve)* − fraction drops to **~60%** of the nerve myeloid fraction; state identity retained (`+LYVE1/+FOLR2`, `-SPP1`)[r1]
- **Dynamics**: relative depletion, not absence — the absolute loss tracks the concomitant expansion of [[spp1_macrophage]] (`M10_Macro-SPP1`, ~8% → ~30%)[r1]
- **Transition** (`RNA velocity` + `PAGA`): predicted **source state** of the `M08_Macro-LYVE1 → M10_Macro-SPP1` trajectory[r1]

## Distinguishing

- **vs [[spp1_macrophage]]**: the decisive axis is `+LYVE1/+FOLR2` with **`-SPP1`** ([[macro_lyve1_resident]] = `CD68+ LYVE1+ SPP1−`) versus `+SPP1/+TREM2` with `-LYVE1` (`CD68+ SPP1+ LYVE1−`)[r1]. These two states dominate the nerve myeloid compartment and are reciprocally distributed between non-invaded and invaded nerves[r1].
- **vs [[macro_nlrp3_il1b]]**: NLRP3+ macrophages co-express `+IL1B` and `+NLRP3` and are essentially **absent** from non-invaded nerve spots (~0%), whereas the LYVE1+ state is the resident majority (~85%)[r1].
- **vs [[macro_apoc1]]**: APOC1+ macrophages rise toward invaded nerves (~1% → ~6%) and lack the `+LYVE1/+FOLR2` resident signature[r1].
- **vs [[monocyte]]**: monocyte infiltration into nerve spots **falls** in invaded nerves (`M05_Mono-CD16` ~1% → 0; `M06_Mono-CD14` ~4% → ~1%), which argues against a blood origin for the expanded perineural macrophage pool and supports an in-situ `LYVE1 → SPP1` switch[r1]. Conventional monocytes are `+S100A8/+S100A9/+FCN1/+VCAN`[r2].

## Annotation Pitfalls

- **`LYVE1` is not myeloid-exclusive**: lymphatic endothelium (`E02_Lymphatics-PROX1`) and some vascular endothelium also express `LYVE1`; deconvolution and spot-level scoring must be gated with `+CD68/+C1QA` and `-PROX1/-PECAM1`[r1,r2].
- **Neurons are not in this dataset**: somata sit in extrapancreatic ganglia and axons are RNA-poor, so the nerve compartment is reconstructed from **Schwann cells, myeloid cells and fibroblasts**; a "nerve spot" is defined by Schwann/neural-support signatures, never by neuronal transcripts[r1].
- **Nerve-spot fractions are compositional**: `~85% → ~60%` is a share **within** the macrophage compartment of nerve spots, not an absolute cell count, and comes from RCTD on Visium spots (median 8,705 UMIs / 4,220 genes per spot)[r1] — see [[rctd_deconvolution]].
- **The `LYVE1 → SPP1` trajectory is inferred, not proven**: the authors flag RNA velocity/PAGA support as speculative and provide no lineage tracing; low monocyte infiltration is the only (indirect) argument[r1].
- **mIHC positivity is a 3-marker gate**: the `SPP1−` call depends on the mIHC panel; `SPP1` transcript is also expressed by fibroblasts and ductal cells, so single-marker `SPP1` staining cannot be assigned to macrophages without `+CD68`[r1].

## References

- [r1] Chen, M., et al. (2025). Integrated single-cell and spatial transcriptomics uncover distinct cellular subtypes involved in neural invasion in pancreatic cancer. Cancer Cell. 10.1016/j.ccell.2025.06.020 | year: 2025 | if: 48.8 | weight: 48.3
- [r2] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000235`[r3]. Modelled here as a `cell_state` of [[macrophage]] (`parent: macrophage`).
- **Synthesis position**: [[macro_lyve1_resident]] is the myeloid anchor of the immune-permissive **nerve–TLS (`NTS`) niche** that characterises non-invaded nerves — see [[nerve_tls_structure_nts]] and the cohort page [[pdac_neural_invasion_cohort]].
- In [[macro_nlrp3_il1b]] and [[mycaf_mmp11_tgfb_source]] the neighbouring stroma supplies TGFβ1, which converts myelinating [[schwann_abca8_myelinating]] toward [[schwann_tgfbi_transforming]]; the accompanying myeloid shift is this state losing share to [[spp1_macrophage]].
- Resident-macrophage ontology terms (`LYVE1+` perivascular, `FOLR2+`) are usually defined in other organs (lung, liver, heart, adipose); the nerve-restricted usage here is Chen 2025–specific[r1,r2].