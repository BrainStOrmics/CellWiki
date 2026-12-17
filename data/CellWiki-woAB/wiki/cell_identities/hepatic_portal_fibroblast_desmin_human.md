---
id: hepatic_portal_fibroblast_desmin_human
type: cell_identity
granularity: cell_type
title: Human Portal DESMIN+ Fibroblast (detected by MICS multiplex imaging; missed by snRNA-seq)
aliases: [DESMIN+ portal fibroblast, Portal DESMIN+ fibroblast, Human portal fibroblast, DESMIN+ portal fibroblast (MICS)]
cl_id: CL:0000057
parent: fibroblast
confused_with: [hepatic_bileduct_fibroblast_clic5_reln, hepatic_stellate_cell, hepatic_cv_fibroblast_mfap4_svep1, fibroblast]
core_signature:
  protein:
    pos: [DESMIN]
---

# Human Portal DESMIN+ Fibroblast

> Human **portal-zone** `DESMIN+` fibroblast subset revealed only by **MICS** (MACSima Imaging Cyclic Staining, 100-plex human panel) in the Guilliams 2022 spatial proteogenomic atlas — and **missed by snRNA-seq**. The existence of this cell is therefore an *assay-recovery* finding as much as a cell-biology one: it demonstrates **snRNA-seq dropout of human stromal subsets**[r1].

## Contexts

### Homo sapiens · Liver (portal zone; non-diseased biopsies)
- **Protein imaging** (`MICS`, 100-plex cyclic staining): +DESMIN protein in a **portal-zone** fibroblast subset[r1]
- **Detection status**: **not recovered by snRNA-seq** in the same cohort (19 biopsies) — the human stromal compartment was retrieved by snRNA-seq only, and **no CITE-seq surface markers were obtained for human stromal cells**[r1]
- **Why the gap exists**: human stroma in this study had no surface-marker (CITE-seq) arm, and small stromal subsets are under-sampled by nuclear capture; the MICS protein arm therefore covers a niche the sequencing arms structurally miss[r1]
- **Anatomical neighbourhood**: the portal zone in this atlas also hosts the portal cDC populations (`Xcr1+ Clec9a+` cDC1, `Cd209a+ Mgl2+ Clec10a+` cDC2 — murine definitions) and the bile-duct LAM ([[lam_bile_duct_gpnmb_trem2_spp1]])[r1]
- **Dissection caveat (human)**: human material was **biopsy**-derived; the capsule is absent, so human **capsule** macrophage populations were not detected — a reminder that "absent from the human data" can mean "absent from the sampled anatomy"[r1]

### Homo sapiens · Liver (steatosis; Visium-mapped)
- **Δ spatial**: in steatotic biopsies, monocytes/monocyte-derived cells and neutrophils are enriched **peri-centrally** (steatosis is a peri-central, `CYP2E1+` zone), while human LAMs shift from **bile-duct/portal zones (lean) → peri-central (steatotic)**. The `DESMIN+` portal fibroblast was not assigned a steatosis enrichment direction in this dataset[r1]

## Distinguishing

- **vs [[hepatic_stellate_cell]]**: the human stellate/stromal compartment was annotated on the snRNA-seq axis; note that the **human stellate cells' surface markers were not obtained** — stated by the authors as a key limitation, so a `DESMIN+` MICS signal cannot be assigned to "stellate" vs "portal fibroblast" on protein alone[r1]
- **vs [[hepatic_bileduct_fibroblast_clic5_reln]]** (murine `Clic5+ Reln+` bile-duct fibroblast): same portal/bile-duct neighbourhood, but a **mouse** cluster on a transcriptomic marker axis; no cross-species equivalence was established. `DESMIN` was not the murine discriminator (the mouse split ran on `Clic5`/`Reln` vs `Mfap4`/`Svep1`)[r1]
- **vs [[hepatic_cv_fibroblast_mfap4_svep1]]**: that is a murine **central-vein** fibroblast; this is a human **portal** fibroblast — different zone, different species, different assay[r1]
- **vs [[fibroblast]]** (generic): the added information is the **portal address + assay provenance** (MICS-only detection), not a new ECM program[r1]
- **`DESMIN` is a broad mesenchymal marker**: it labels vascular smooth muscle (`Myh11+` VSMCs also sit around the portal vein / hepatic artery / CV in this atlas), so `DESMIN+` alone does not separate a portal fibroblast from a VSMC or an activated stellate cell — nucleus morphology and cyclic-panel co-markers must carry that call[r1]

## Annotation Pitfalls

- **"Missed by snRNA-seq" ≠ absent**: this page exists precisely because the sequencing arm under-sampled human stromal subsets. Do not cite human snRNA-seq atlases' negative results for portal fibroblasts as evidence of absence[r1]
- **No surface markers for human stellate cells**: a stated key limitation of the study — the human stromal compartment lacks a CITE-seq definition, so all human stromal annotations rest on transcripts plus MICS protein imaging[r1]
- **Panel coverage is the readout limit**: MICS is 100-plex in human and 60-plex in mouse; a marker not on the panel is invisible. Absence of a signal in MICS is a panel statement (see [[mics_macsima_cyclic_protein_imaging]])[r1]
- **Biopsy anatomy**: human samples are 19 biopsies; capsule and other large-scale anatomy are unsampled, which changes which niche cells can be recovered at all[r1]
- **Cohort size**: 19 sc/snRNA-seq biopsies, 4 Visium sections, 15 microscopy specimens — patient heterogeneity limits any claim about the frequency of this subset[r1]

## References

- [r1] Guilliams, M., Cellier, M. S. J., van Haele, M., Van Vlasselaer, A., Vandenbempt, M., Van Herck, W., ... & Scott, C. L. (2022). Spatial proteogenomics reveals distinct and evolutionarily conserved hepatic macrophage niches. Cell, 185(2), 379-396.e38. 10.1016/j.cell.2021.12.018 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **Assay provenance is the defining fact**: this identity is only evidenced by `MICS` cyclic protein imaging. Any future scRNA/snRNA-based human liver atlas that recovers a portal fibroblast cluster should be cross-checked before being treated as a *new* population
- **Granularity rationale**: `cell_type` — a named human stromal subset with a discrete anatomical address; retained as its own page rather than merged into [[hepatic_bileduct_fibroblast_clic5_reln]] because the species and the discriminating assay are different
- Related: [[hepatic_bileduct_fibroblast_clic5_reln]], [[hepatic_cv_fibroblast_mfap4_svep1]], [[hepatic_stellate_cell]], [[lssec_clec4g_lyve1]], [[mavec_cd34_aqp1]]
- Assay: [[mics_macsima_cyclic_protein_imaging]]
- Context: [[hepatic_myeloid_spatial_proteogenomics_guilliams2022]]
- **Open question**: a transcriptomic definition of the human portal fibroblast — requires either deeper snRNA-seq of human stroma or a surface-marker panel for human stromal cells, both flagged as gaps by the authors[r1]