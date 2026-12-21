---
id: ng2_msc_bone_marrow_pseudotime_apex
type: cell_identity
granularity: cell_type
title: Ng2+ Bone Marrow Mesenchymal Stem Cell (Ng2/Cspg4+ Nes+ Alpl+ Cxcl12-low; CD200-hi CD61-hi; apex of mesenchymal pseudotime hierarchy)
aliases: [Ng2+ MSC, Ng2+ mesenchymal stem cell, Cspg4+ MSC, Nes+ MSC, BM MSC, Bone marrow mesenchymal stem cell, Ng2+ BM-MSC]
cl_id: CL:0002540
parent: fibroblast
confused_with: [adipo_car_cell_perisinusoidal_cxcl12, osteo_car_cell_arteriolar_cxcl12_alpl, endosteal_fibroblast_pdpn_pdgfra_col1a1_low, arteriolar_fibroblast_pdpn_pdgfra_tunica_externa, pericyte, smooth_muscle_cell, bm_endothelial_arteriolar_sca1_ly6a]
core_signature:
  rna:
    pos: [CSPG4, NES, ALPL, PDGFRA]
    lo: [CXCL12]
    neg: [PECAM1, TAGLN, ACTA2, BGLAP, PDPN]
  protein:
    pos: [CD200, CD61, ALPL]
---

# Ng2+ Bone Marrow Mesenchymal Stem Cell

> Bone marrow mesenchymal stem/progenitor cell defined by `Cspg4(Ng2)+ Nes+ Alpl+` and `Cxcl12-neg/lo`; the **transcriptional apex of the mesenchymal pseudotime hierarchy** feeding osteoblasts, CAR cells, chondrocytes and fibroblasts.

## Contexts

### Mus musculus · Femur Bone Marrow (normal, 8–12 wk C57BL/6J)
- **RNA** (`10x scRNA-seq`, whole femur, 1,999 median genes/cell): +Cspg4[r1], +Nes[r1], +Alpl[r1], +Pdgfra[r1], lo:Cxcl12[r1], -Pecam1[r1], -Tagln[r1], -Acta2[r1], -Bglap[r1], -Pdpn[r1]
- **Protein / surface-immunogenetics proxy**: CD200-hi, CD61-hi (i.e. the `CD200hi CD61hi` surface bin segregating this population from CAR subsets)[r1]
- **Pseudotime position**: **apex** of the mesenchymal differentiation hierarchy by RNA velocity; outgoing arms map to osteoblasts, CAR cells ([[adipo_car_cell_perisinusoidal_cxcl12]], [[osteo_car_cell_arteriolar_cxcl12_alpl]]), chondrocytes and fibroblasts[r1]
- **Spatial / niche assignment**: **no single niche assignment** — CIBERSORT deconvolution of LCM-seq niches does not place this population into one anatomical niche, consistent with a non-committed, dispersed MSC rather than a niche-anchored stromal cell[r1]
- **Spatial** (`confidence`): attraction scoring (RNA-Magnet) does not give it a dedicated destination niche, unlike the CAR populations[r1]

## Distinguishing

- **vs [[adipo_car_cell_perisinusoidal_cxcl12]]**: both are mesenchymal and share `Pdgfra`; Adipo-CAR is `Cxcl12-hi Alpl- Lepr-hi VCAM1+`, whereas Ng2+ MSC is `Cxcl12-neg/lo Alpl+`[r1].
- **vs [[osteo_car_cell_arteriolar_cxcl12_alpl]]**: Osteo-CAR is also `Alpl+` and `CD200-hi CD61-hi`, so the surface bin alone is **not** discriminating; the usable split is `+Cspg4/+Nes` and `Cxcl12-lo` in MSC versus `Cxcl12+ Sp7(osterix)-hi` in Osteo-CAR[r1].
- **vs [[endosteal_fibroblast_pdpn_pdgfra_col1a1_low]] / [[arteriolar_fibroblast_pdpn_pdgfra_tunica_externa]]**: fibroblasts are `Pdpn+` whereas Ng2+ MSC is `Pdpn-`[r1].
- **vs [[bm_endothelial_arteriolar_sca1_ly6a]] (Nes+ vascular trap)**: `Nes` is **not** exclusive to MSC — arterial endothelium also carries `Nes` (and `Ly6a`/Sca-1, `Cdh5`, `Pecam1`); never annotate `Nes+` alone as MSC, require `-Pecam1 -Cdh5` + `+Cspg4`[r1].
- **vs [[smooth_muscle_cell]] / [[pericyte]] (Ng2+ mural trap)**: `Cspg4(Ng2)` is **shared** with pericytes (and appears in the mural/myonuclear space); MSC must be `-Tagln/-Acta2/-Myh11` and non-vascular. The paper explicitly separates these from the `Nes+` endothelium and smooth muscle[r1].

## Annotation Pitfalls

- **`Alpl` is not a MSC-specific gate in bone marrow**: the report states `Alpl` is **ubiquitous at the endosteum**, which is exactly why CAR-score normalization fails there — so `+Alpl` cannot be used as the sole MSC marker in endosteal-dissected material[r1].
- **No niche does not mean absent**: absence of a niche assignment is a **method-level null** (deconvolution of a non-committed apex), not evidence of low abundance[r1].
- **Size/coverage caveats**: crushing conditions inflate fibroblast abundance and generate myofibroblast/Schwann-cell-only clusters; osteoclasts, neurons and mature megakaryocytes were not captured in this dataset[r1].

## References

- [r1] Baccin, C., Al-Sabah, J., Velten, L., Helbling, P. M., Grünschläger, F., Hernández-Malmierca, P., ... & Haas, S. (2020). Combined single-cell and spatial transcriptomics reveal the molecular, cellular and spatial bone marrow niche organization. Nature Cell Biology, 22(1), 38-48. 10.1038/s41556-019-0439-6 | year: 2020 | if: 17.3 | weight: 14.3

## Notes

- Cell Ontology anchor used: `CL:0002540` (mesenchymal stem cell of bone marrow); `parent: fibroblast` is the lineage anchor borrowed in this wiki for BM mesenchyme, **not** a claim of transcriptomic equivalence to generic collagen-high fibroblasts[r1].
- **Pseudotime apex claim is a velocity/association result**, not a clonal lineage trace — the Baccin atlas has no barcoding or transplant arm[r1]. Treat "feeds osteoblasts/CAR cells/chondrocytes/fibroblasts" as a trajectory inference.
- Paired reading: [[bone_marrow_niche_four_compartment_spatial_map]] for the compartment frame, [[lcm_seq_laser_capture_microdissection_rnaseq]] and [[cibersort_deconvolution_of_lcmseq_niches]] for why this population receives no niche, [[rna_magnet_niche_attraction_prediction]] for the attraction counterpart.
- **Not a cytokine source**: in contrast to the CAR cells ([[car_cells_professional_cytokine_producers]]), the apex MSC contributes little to the `Cxcl12`/`Kitl` pool[r1].