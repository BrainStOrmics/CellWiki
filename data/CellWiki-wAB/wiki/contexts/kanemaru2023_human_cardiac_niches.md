---
id: kanemaru2023_human_cardiac_niches
type: context
title: Human Heart — Spatially Resolved Multiomics of Cardiac Niches (Kanemaru 2023)
species: Homo sapiens
tissue: Heart
uberon_id: UBERON:0000948
aliases: [Kanemaru 2023 cardiac niches, Human cardiac niches atlas, 8-region cardiac multiomics atlas, SAN/AVN multiomics atlas]
conditions: [normal, dilated_cardiomyopathy, hypertrophic_cardiomyopathy]
---

# Human Heart — Spatially Resolved Multiomics of Cardiac Niches

> Integrated multi-region, multi-modal atlas of the **non-diseased human heart** built to define *cardiac niches*: **8 anatomical regions** (LV, RV, LA, RA, apex AX, septum SP, sinoatrial node SAN, atrioventricular node AVN) from **25 transplant donors aged 20–75** without cardiac disease or arrhythmia (SAN/AVN donors had normal ECG conduction)[r1]. Combines published sc/snRNA-seq with new **10x Multiome (snRNA + snATAC)** and **10x Visium**, reaching **704,296 cells/nuclei** for gene expression (211,060 new multiome) and **144,762 nuclei** for ATAC, resolved into **75 fine-grained cell states** within **12 coarse lineages**[r1].

## Spatial Compartments

- **Sinoatrial node (SAN) — central core**: [[san_pacemaker_cell_hcn1_tbx3]], [[cardiac_activated_fibroblast_fb4_postn]], [[cardiac_glial_nc2_nfg_nxn_plp1]]; insulated by a **peripheral rim** of LYVE1+ macrophages + basal FB2 fibroblasts ([[san_core_peripheral_source_sink_insulation]])[r1]
- **Atrioventricular node (AVN) + AV bundle**: [[av_node_pacemaker_cell_kcnk13]], [[av_bundle_his_cell_gja5_kcnd2]], [[cardiac_glial_nc2_nfg_nxn_plp1]]; **no compartmentalization** — FB4_activated sparse, glia/FB/LYVE1+ MP intermixed[r1]
- **Ventricular conduction (apex AX)**: [[cardiac_purkinje_fiber_cell_gja5_irx3]] — most abundant at the apex, transcriptome closest to vCMs[r1]
- **Interventricular septum (SP) — stress compartment**: [[ventricular_cardiomyocyte_stressed_nppb_fb4_partner]] + [[cardiac_activated_fibroblast_fb4_postn]] + capillary/immune endothelium + LYVE1+IGF1+ MP/MoMP/NK_CD16hi + PC3_str mural cells ([[myocardial_stress_niche_tgf_il6_axis]])[r1]
- **Epicardium — mesothelial monolayer**: [[cardiac_mesothelial_epicardial_immune_barrier]] (CCL2/CXCL12/SLPI/RARRES2/CXCL1/6/8) across all four chambers[r1]
- **Subepicardium — immune epicardial niche**: [[cardiac_epicardial_plasma_b_iga_igg]] (IgG+ vs IgA+ spatially segregated) + LYVE1+IGF1+ macrophages + EC8_ln lymphatic endothelium (CCL28 → CCR10)[r1]
- **RAGP (right atrial ganglionated plexus) — subepicardial fat**: 6 Visium sections / 3 donors marking autonomic innervation; pan-neuronal (`PRPH/NEFL/NEFM/NEFH`) correlated with `SST`, `SLC18A3/SLC5A7`, `CHAT/ACHE`, `TH/DDC`, `NPY`, `NGFR/NTRK1`, `SYP/SCG2/CHGA`[r1]
- **Endocardium**: EC7_endocardial is endocardium-localized[r1]

## Cell Roster

### normal (8-region non-diseased heart)
- **CCS — pacemaker**: [[san_pacemaker_cell_hcn1_tbx3]] (SAN P cell), [[av_node_pacemaker_cell_kcnk13]] (AVN P cell) — nodal `HCN1/HCN4 + CACNA1D + GJC1`[r1]
- **CCS — conduction**: [[av_bundle_his_cell_gja5_kcnd2]] (GJA5/Cx40-fast), [[cardiac_purkinje_fiber_cell_gja5_irx3]] (apex-enriched)[r1]
- **CCS — glia**: [[cardiac_glial_nc2_nfg_nxn_plp1]] (nodal core NRXN1/3 + NGF + LAMA2 + AGT + SLC1A2/GLUL); NC1_glial localizes to nerve bundles[r1]
- **Cardiomyocyte**: atrial CM (aCM1–aCM5 incl. aCM2 carrying AF GWAS enrichment) and ventricular CM states; [[ventricular_cardiomyocyte_stressed_nppb_fb4_partner]] (vCM3_stressed)[r1]
- **Fibroblast**: FB1/2/3/5/6 (FB2 basal, CCL2/CXCL12-secreting siblings) + [[cardiac_activated_fibroblast_fb4_postn]] (POSTN/TNC/FN1)[r1]
- **Endothelial**: EC2_cap/EC3_cap, EC4_immune, EC6_vec, EC7_endocardial, EC8_ln (lymphatic)[r1]
- **Mural**: PC3_str pericyte, SMC2_art (TGFβ ligands + IL6/TNFSF10/TNFSF12)[r1]
- **Immune**: LYVE1+IGF1+ macrophage, MoMP, NK_CD16hi, mast cells; [[cardiac_epicardial_plasma_b_iga_igg]] (epicardially enriched)[r1]
- **Mesothelium**: [[cardiac_mesothelial_epicardial_immune_barrier]][r1]
- **Autonomic neurons**: **absent from snRNA-seq** — imputed only from RAGP Visium spots via a pan-neuronal score[r1]

### dilated_cardiomyopathy / hypertrophic_cardiomyopathy (re-analysis of public datasets)
- **Expanded**: [[cardiac_activated_fibroblast_fb4_postn]] and [[ventricular_cardiomyocyte_stressed_nppb_fb4_partner]] both expand in DCM and HCM; smFISH confirms `COL1A1`/`NPPB` colocalization in DCM[r1]
- **Reading**: the [[myocardial_stress_niche_tgf_il6_axis]] is a **shared adverse-remodelling programme**, i.e. one programme across two actiologies rather than a disease-specific state[r1]

## Annotation Pitfalls

- **ICNS autonomic neurons are absent from snRNA-seq**: too rare for droplet/nucleus capture; they are *imputed* from RAGP Visium spots using `PRPH/NEFL/NEFM/NEFH` pan-neuronal scores — treat RAGP neuron abundance as a **spatial imputation**, not a measured nuclear cluster[r1]
- **ATAC arm is 5× smaller than the RNA arm**: 144,762 nuclei vs 704,296 — chromatin-level claims (e.g. [[ccs_gwas_open_chromatin_pacemaker_enrichment]]) rest on a subset and inherit depth limits[r1]
- **Visium spot resolution**: ~**7 nuclei per spot** — a spot's expression is a mixture; use [[cell2location_spatial_deconvolution_nmf]] before calling rare states (e.g. CCS) spatially[r1]
- **Region-restricted CellPhoneDB**: LR analysis was restricted to spatially **colocalized** states within a region — an edge absent from the output may be a *non-colocalization* or *region-restriction* artifact, not absent biology[r1]
- **P cells must not be read off aCM/vCM clusters**: CCS states were recovered by **subclustering aCM/vCM clusters**; a `HCN1+` cardiomyocyte cluster in a whole-heart run is not automatically a pacemaker cell[r1]
- **Connexin claim direction**: myeloid cells **lacked GJA1/connexin expression in SAN/AVN** in this human data, contrasting a published mouse AVN report — see contradictions ledger[r1]
- **Nodal P cell ontogeny**: SAN/AVN P cells are `parent: atrial_cardiomyocyte`, AV bundle/Purkinje `parent: ventricular_cardiomyocyte` — the parental assignment is the manifest convention and a working hypothesis, not a fate-mapping result[r1]

## References

- [r1] Kanemaru, K., Cranley, J., Muraro, D., Miranda, A. M. A., Ho, S. Y., Wilbrey-Clark, A., ... & Teichmann, S. A. (2023). Spatially resolved multiomics of human cardiac niches. Nature, 619(7971), 801-810. 10.1038/s41586-023-06311-1 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **Modality stack**: published sc/snRNA-seq + new **10x Multiome (snRNA + snATAC)** + **10x Visium**; batch correction over donor / modality / chemistry / total-count / mito-ribo via **scVI / scArches**, label transfer via **scNym**; spatial deconvolution via **cell2location v0.1** + NMF on the spot-by-cell matrix to define *niched factors*; **manual H&E annotation**; **drug2cell** druggability scoring[r1]
- **Sanity anchors**: 704,296 cells/nuclei (gene expression), 211,060 new multiome nuclei, 144,762 ATAC nuclei, **75 states / 12 lineages**, 8 regions, 25 donors, ages 20–75[r1]
- **Donor eligibility is itself a caveat**: all donors had normal ECG conduction, so this atlas describes *healthy* nodal architecture and cannot resolve conduction disease[r1]
- **Companion pages**: [[drug2cell_druggable_target_scoring]], [[cell2location_spatial_deconvolution_nmf]], [[ccs_gwas_open_chromatin_pacemaker_enrichment]], [[san_core_peripheral_source_sink_insulation]], [[cs_gating_nodal_glial_glutamatergic_axis]], [[myocardial_stress_niche_tgf_il6_axis]]
- **Sibling atlas**: chamber/state-level human heart reference [[adult_human_heart_litvinukova2020]]-derived pages (aCM/vCM state series) were re-used here rather than duplicated.