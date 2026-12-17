---
id: arteriolar_fibroblast_pdpn_pdgfra_tunica_externa
type: cell_identity
granularity: cell_type
title: Arteriolar Fibroblast (Pdpn+ Pdgfra+; envelops Sca1+/CD31+ arterioles; tunica externa collagen source)
aliases: [Arteriolar fibroblast, Peri-arteriolar fibroblast, Arteriolar adventitial fibroblast, BM arteriolar fibroblast, Fibroblast-arteriolar]
cl_id: CL:0000057
parent: fibroblast
confused_with: [endosteal_fibroblast_pdpn_pdgfra_col1a1_low, smooth_muscle_cell, fibroblast, osteo_car_cell_arteriolar_cxcl12_alpl]
core_signature:
  rna:
    pos: [PDPN, PDGFRA]
    neg: [CXCL12, ALPL, KITL]
  protein:
    pos: [PDGFR-alpha, PDPN]
    neg: [CD31, alpha-SMA]
---

# Arteriolar Fibroblast (Pdpn+ Pdgfra+)

> Bone marrow adventitial fibroblast of the **arteriolar** niche: `Pdpn+ Pdgfra+` stromal cell that **envelops Sca1+/CD31+ arterioles** from the outside and provides the collagen of the **tunica externa**. Distinct from the `Pdpn+ Pdgfra+` **endosteal fibroblast** purely by **niche assignment**, not by a distinct marker panel[r1].

## Contexts

### Mus musculus · Femur Bone Marrow (normal, 8–12 wk C57BL/6J female)
- **RNA** (`10x scRNA-seq`): +Pdpn[r1], +Pdgfra[r1]; **not** a cytokine-dominated transcriptome — the high cytokine-diversity/high-cytokine-fraction property belongs to CAR cells (`Cxcl12`, `Kitl`, `Il7`, `Csf1`), not to this population[r1]
- **Protein** (`immunofluorescence`): PDGFR-alpha (CD140a)+ PDPN+; CD31-negative, alpha-SMA-negative (the `Acta2/Tagln` contractile gate belongs to the neighbouring SMC layer)[r1]
- **Position** (`LCM-seq` deconvolution + immunofluorescence): assigned to the **arteriolar niche** — LCM-profiled arteriolar tissue contains arterial EC, smooth muscle, **arteriolar fibroblasts** and Osteo-CAR as its members[r1]
- **Spatial layering (inside → outside)**: arterial EC (`Pdpn− CD31+ Sca1+`) → smooth muscle (`Tagln/Acta2+ Pdpn−`, tunica media) → **arteriolar fibroblast** (`Pdpn+ Pdgfra+`, tunica externa); the order was independently reproduced by RNA-Magnet attraction scoring, in which fibroblasts are attracted to SMC[r1] → [[rna_magnet_niche_attraction_prediction]]
- **Matrix role**: principal **collagen source of the tunica externa** (i.e. the adventitial collagen sleeve of arterioles)[r1]
- **Niche ecology**: the arteriolar niche carries one of the highest net cytokine/growth-factor outputs (arteriolar + sinusoidal > non-vascular, p<0.001)[r1] → [[vascular_vs_nonvascular_niche_cytokine_output]]
- **Caveats**: fibroblast abundance is **inflated in crushed-bone** samples (a second dissociation route used in the same study), and a **third fibroblast subset** remained unassigned to any niche[r1]

## Distinguishing

- **vs [[endosteal_fibroblast_pdpn_pdgfra_col1a1_low]]**: **the same `Pdpn+ Pdgfra+` gate** — these two fibroblasts are *not* separable by marker polarity in this dataset[r1]. Separate them by **anatomical niche assignment** (arteriolar-wall vs bone-facing, deep to osteoblasts) and, on the endosteal side, by `Col1a1`-low status and by being the main source of osteoblast-sensed signals (`Bmp`, `PTHrP`, `FGF`)[r1] → [[osteoblast_sensed_signals_from_endosteal_fibroblasts]]. **Any `Pdpn+ Pdgfra+` bone marrow cluster must be split by spatial deconvolution, not by expression alone.**
- **vs [[smooth_muscle_cell]]**: SMC are `Tagln(SM22)+ Acta2+ Pdpn−` and form the **tunica media**, i.e. they sit **inside** the fibroblast layer and directly outside the endothelium; arteriolar fibroblasts are the `Pdpn+` layer outside them[r1].
- **vs [[osteo_car_cell_arteriolar_cxcl12_alpl]]**: Osteo-CAR also covers/abuts Sca1+ arterioles and shares the arteriolar niche, but is `Cxcl12+ Alpl+ Sp7-hi` CAR-lineage mesenchyme (reticular morphology)[r1]; arteriolar fibroblasts are not part of the CAR cytokine economy.
- **vs [[fibroblast]] (lineage anchor)**: shared `Pdgfra+`; the bone marrow assignment here is **niche-restricted** and this page does not claim a distinct lineage.
- **vs myofibroblast / [[schwann_cell]]**: in this study both appeared **only in crushed-bone samples** and are treated as dissociation artefacts, not as marrow-resident populations[r1].

## References

- [r1] Baccin, C., Al-Sabah, J., Velten, L., Helbling, P. M., Grün-Schimmelpfennig, M., Hernández-Malmierca, P., Nombela-Arrieta, C., Steinmetz, L. M., Trumpp, A., & Haas, S. (2020). Combined single-cell and spatial transcriptomics reveal the molecular, cellular and spatial bone marrow niche organization. Nature Cell Biology, 22(1), 38-48. 10.1038/s41556-019-0439-6 | year: 2020 | if: 17.3 | weight: 14.3

## Notes

- **Niche, not marker, is the discriminator**: Baccin 2020 resolves the Pdpn+ Pdgfra+ fibroblasts into an *endosteal* and an *arteriolar* population by combining scRNA-seq with LCM-seq spatial deconvolution ([[cibersort_deconvolution_of_lcmseq_niches]]) rather than by transcriptional sub-clustering[r1]. Do not create a parallel "Pdpn+ peri-arteriolar stromal cell" page from other datasets; fold those aliases here.
- **Likely overlaps** the peri-arteriolar `Pdpn+` stromal population reported in other bone marrow atlases; the entity is anchored here on the arteriolar-niche assignment of this paper.
- **Related pages**: [[bone_marrow_niche_four_compartment_spatial_map]], [[lcm_seq_laser_capture_microdissection_rnaseq]], [[rna_magnet_niche_attraction_prediction]], [[endosteal_fibroblast_pdpn_pdgfra_col1a1_low]].
- **No clonal/pseudotime claim**: unlike the CAR cells and Ng2+ MSCs, no pseudotime hierarchy position is asserted for this population in [r1].