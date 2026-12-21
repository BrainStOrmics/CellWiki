---
id: capsule_mac1_igsf21_mokc_precursor
type: cell_identity
granularity: cell_type
title: Mac1 — IGSF21+ Low-Number Human Population (transcriptome resembles moKCs; candidate monocyte-derived KC precursor, unconfirmed)
aliases: [Mac1, Mac 1, IGSF21+ macrophage, IGSF21+ monocyte-like population, Human Mac1, moKC precursor candidate]
cl_id: CL:0000576
parent: monocyte
confused_with: [kupffer_cell_cd163_vsig4, kupffer_cell_monocyte_derived_timd4_neg, mono_cd14_vcan, monocyte, hepatic_transitioning_monocyte_ccr2_chil3]
core_signature:
  rna:
    pos: [IGSF21, VSIG4, FOLR2, CD163]
    neg: [TIMD4, CLEC4F]
  protein:
    pos: [VSIG4, CD163]
---

# Mac1 — IGSF21+ Low-Number Human Population

> **Human-only**, **extremely low-abundance** myeloid population resolved from the human hepatic macrophage atlas of Guilliams et al. 2022 (167,598 human cells/nuclei from 19 biopsies). Its **transcriptome most closely resembles the reported monocyte-derived Kupffer cells (moKCs)**, making it a **candidate moKC precursor** — a hypothesis the paper states but does **not** functionally confirm[r1].
>
> Confidence framing: this is a *candidate* identity. Nothing in this entry rests on a protein-level validation, on fate-mapping, or on an in vitro differentiation assay.

## Contexts

### Homo sapiens · Liver (normal / non-diseased by biopsy)
- **RNA** (`10x scRNA-seq + snRNA-seq`, integrated with `TotalVI`/`scVI` axis): +IGSF21[r1], and a Kupffer-like scavenger core shared with the bona fide KC cluster: +VSIG4[r1], +FOLR2[r1], +CD163[r1]
- **Key negative**: `-TIMD4` at the cluster level — used to distinguish it from the bona fide KC population ([[kupffer_cell_cd163_vsig4]]) and to align it with the `TIMD4−` moKC compartment ([[kupffer_cell_monocyte_derived_timd4_neg]])[r1]
- **Mature-KC programme not fully acquired**: the bona fide KC gate in this atlas runs on `VSIG4 / FOLR2 / CD5L / CXCL13` with `CLEC4F` as an additional KC-restricted transcript handle; Mac1 carries only the partial scavenger core and is `CLEC4F−`, i.e. **not** a mature KC[r1]
- **Abundance**: **extremely low cell numbers**; among the smallest clusters in the human hepatic myeloid atlas. Rank-abundance statistics are not reported, so treat any per-cluster percentage as unstable[r1]
- **Transcriptomic nearest neighbour**: the global transcriptome **resembles reported moKCs** rather than a classical monocyte (which is why the "moKC precursor" reading was proposed)[r1]
- **Spatial**: the population is not assigned a distinct zonation in the microscopy arms (MICS / Visium); no `niche:` claim is grounded[r1]
- **Annotation support**: resolved from the human myeloid compartment after the KC2/"B cell2" LSEC-doublet reading was eliminated — i.e. it is **not** one of the disputed doublet clusters (see [[kc2_lsec_doublet_artifact_b_cell2]])[r1]

### Homo sapiens · Liver (steatosis / NASH-spectrum biopsies)
- **Δ abundance**: no independent enrichment direction is reported for this cluster in the steatotic arms of the cohort; the myeloid expansion in human steatosis is carried by monocytes/monocyte-derived cells and by the KC/moKC axis, not by a documented Mac1 expansion[r1]

## Distinguishing

- **vs [[kupffer_cell_cd163_vsig4]]** (bona fide Kupffer cell, `VSIG4+ FOLR2+ CD5L+ CXCL13+`): the KC population is `TIMD4+`-containing and carries the full mature KC program; Mac1 is defined by **`IGSF21`** and the `TIMD4−` state. In this atlas the liver holds **only ONE bona fide Kupffer cell population** — Mac1 must not be annotated as a second KC cluster[r1]
- **vs [[kupffer_cell_monocyte_derived_timd4_neg]]** (moKC): moKCs are the *recruited, post-transition* compartment arising in steatosis/NASH (human cluster 9); Mac1 is proposed as the **precursor** side of that axis. A precursor assignment implies Mac1 should carry **fewer** mature KC markers and **more** monocyte-lineage carryover than moKCs; the paper does not present the quantitative comparison that would settle this[r1]
- **vs [[monocyte]] / [[mono_cd14_vcan]]** (classical `CD14+` monocytes): monocytes are `VCAN+ FCN1+ S100A8/A9+` and lack the `VSIG4/FOLR2/CD163` scavenger program; Mac1 has already acquired it, which is the reason the *precursor* — not *monocyte* — label was proposed[r1]
- **vs [[hepatic_transitioning_monocyte_ccr2_chil3]]**: the transitioning monocyte is the murine `Ccr2+ Chil3+` intermediate positioned between classical monocyte and macrophage/KC; Mac1 is the human **candidate** counterpart on the moKC axis, but the two were **not** shown to be cross-species equivalents[r1]
- **`IGSF21` is the only unique handle**: the shared markers (VSIG4, FOLR2, CD163, CD68-class scavenger genes) are exactly the markers of bona fide KCs. Any annotation that uses the scavenger panel alone will collapse Mac1 into the KC cluster[r1]

## Annotation Pitfalls

- **Do not promote the "precursor" claim to a fact.** The paper's own wording is that Mac1 *resembles* moKCs and is a *candidate* precursor; no trajectory, fate-mapping, or differentiation experiment is provided[r1]
- **Low-count cluster instability**: at extremely low cell counts, cluster boundaries in `TotalVI`/`scVI` integrations are sensitive to resolution and to batch composition across the 19 biopsies. Re-running clustering on an undersampled subset may dissolve the cluster entirely[r1]
- **`TIMD4` negativity in droplet data**: `TIMD4` is a low-abundance transcript; a `-TIMD4` call from 3' scRNA-seq counts is weak evidence on its own and should be read together with the `+IGSF21` signal, not instead of it[r1]
- **Human stromal/myeloid sampling limit**: human stools of evidence here are transcriptome-only for this cluster — the human arm of the study obtained **no CITE-seq surface markers for the small stromal subsets** and the myeloid surface proteomics was applied to the broader myeloid compartment[r1]
- **Not a capsule population despite the `capsule_mac1_` id prefix**: the `capsule_`/`mac1` prefix follows the atlas labelling convention, not an anatomical assignment; capsule macrophages were **not detected in human biopsies** (biopsies do not contain capsule), so a human capsule-restricted macrophage cannot be claimed from this cohort[r1]

## References

- [r1] Guilliams, M., Cellier, M. S. J., van Haele, M., Van Vlasselaer, A., Vandenbempt, M., Van Herck, W., ... & Scott, C. L. (2022). Spatial proteogenomics reveals distinct and evolutionarily conserved hepatic macrophage niches. Cell, 185(2), 379-396.e38. 10.1016/j.cell.2021.12.018 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **Atlas scale**: 167,598 human cells/nuclei, 19 sc/snRNA-seq biopsies, 4 Visium sections, 15 microscopy specimens — a small cohort per cell type, so the low-abundance tail (this cluster) has the least statistical support[r1]
- **Why a separate page instead of folding into the moKC page**: the moKC page carries the recruited/steatotic compartment; this page carries an *unconfirmed candidate precursor* whose existence and interpretation are explicitly flagged by the authors as a human limitation. Merging them would assert a developmental relationship that the paper does not establish[r1]
- **Granularity rationale**: recorded as `cell_type` (its own cluster, named `Mac1`) but with `CL:0000576` (monocyte) borrowed as the ontology anchor — the lineage assignment is itself the unconfirmed part; `parent: monocyte` reflects the monocyte-origin hypothesis, not a proven developmental parent
- Related: [[kupffer_cell_cd163_vsig4]], [[kupffer_cell_monocyte_derived_timd4_neg]], [[hepatic_transitioning_monocyte_ccr2_chil3]], [[alk1_bmp9_bmp10_kc_maintenance_axis]], [[kc2_lsec_doublet_artifact_b_cell2]]
- Context: [[hepatic_myeloid_spatial_proteogenomics_guilliams2022]]
- **Open question logged**: does a bona fide human monocyte→KC developmental continuum exist, and does Mac1 sit on it? Resolution needs lineage tracing or an in vitro KC-differentiation assay with the stromal ALK1 axis (see [[alk1_bmp9_bmp10_kc_maintenance_axis]])[r1]