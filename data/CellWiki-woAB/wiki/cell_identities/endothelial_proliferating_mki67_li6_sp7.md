---
id: endothelial_proliferating_mki67_li6_sp7
type: cell_identity
granularity: cell_state
title: Proliferating Endothelial Cell (liver Li6 1.4%; spleen Sp7 0.6%; CDK/HMG program; MKI67+ IHC-validated)
aliases: [Proliferating EC, Cycling EC, Li6, Sp7, Proliferating endothelial cell (Kalucka 2020), EC subcluster Li6, EC subcluster Sp7, MKI67+ endothelial cell]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_angiogenic_tip_apln_col4a2_cross_tissue, endothelial_interferon_activated_isg15_cross_tissue, adult_mouse_liver_endothelial_gata4, adult_mouse_spleen_endothelial_gata6_nfic]
core_signature:
  rna:
    pos: [Mki67, Pecam1, Cdh5]
    neg: [Prox1, Lyve1, Ptprc]
  protein:
    pos: [MKI67, CD105, CD31]
---

# Proliferating Endothelial Cell (liver Li6 1.4%; spleen Sp7 0.6%)

> **Homeostatic (non-angiogenic) cycling endothelium** of the adult mouse: a low-frequency cell-cycle state recovered as two subclusters in the Kalucka 2020 11-tissue atlas — **Li6** (liver, **1.4%** of liver ECs) and **Sp7** (spleen, **0.6%** of spleen ECs)[r1]. It is transcriptionally a *proliferation* state (22 shared genes; cyclin-dependent kinases + HMG high-mobility-group genes) rather than a tip-cell state, and it is the only cycling population the atlas validates at the **protein** level (`MKI67` immunostaining)[r1].

## Contexts

### Mus musculus · Liver (normal, adult; Li6)
- **RNA** (`10x single-tube scRNA-seq`, 11 tissues, >32,000 ECs, 78 subclusters): +Mki67[r1], pan-endothelial backbone +Pecam1[r1], +Cdh5[r1], -Ptprc[r1], -Prox1[r1], -Lyve1[r1]
- **Subcluster**: **Li6** — the liver proliferation subcluster, **1.4%** of liver ECs; sits inside the liver tissue cluster whose tissue-defining regulon is `Gata4` (see [[adult_mouse_liver_endothelial_gata4]])[r1]
- **Program**: **cyclin-dependent kinases** + **HMG (high-mobility-group) genes** dominate the DE list; **22 genes shared** with the spleen counterpart Sp7[r1]
- **Exclusion of lymphatic identity**: blood-vascular sort; LECs were sorted and pooled **separately** (Prox1+/Lyve1+), so `Prox1`/`Lyve1` are negative by construction of the gate[r1]

### Mus musculus · Spleen (normal, adult; Sp7)
- **RNA** (`10x single-tube scRNA-seq`): +Mki67[r1], +Pecam1[r1], +Cdh5[r1], -Ptprc[r1], -Prox1[r1]
- **Subcluster**: **Sp7** — the spleen proliferation subcluster, **0.6%** of spleen ECs; one of two special states inside the spleen tissue cluster, alongside the IFN-activated **Sp6** (see [[adult_mouse_spleen_endothelial_gata6_nfic]], [[endothelial_interferon_activated_isg15_cross_tissue]])[r1]
- **Shared genes**: the **22-gene** Li6/Sp7 shared proliferation program is what licenses treating the two subclusters as **one cross-tissue proliferating-EC state** rather than two unrelated subclusters[r1]

### Mus musculus · Multi-tissue (protein validation)
- **Protein** (`double immunostaining`, CD105/CD31 + MKI67): **MKI67 protein confirmed** in the endothelium — one of only **four** protein-level validations in the atlas (with AQP7, ESM1 and ISG15)[r1]
- **Compositional note**: proliferating ECs are **absent as separate subclusters in the other 9 tissues** — no brain, lung, heart, muscle, kidney, intestine, colon or testis cycling subcluster was called; treat that as a capture/threshold statement, not as absence of cycling[r1]

## Distinguishing

- **vs [[endothelial_angiogenic_tip_apln_col4a2_cross_tissue]]**: the cross-tissue tip-like pools (`Apln+ Col4a2+ Trp53i11+`; heart H7, muscle EDL6/So7, kidney K7, testis T6) are **angiogenic** states; this page is defined by **cell-cycle** genes and is recovered only in liver/spleen, where no separate angiogenic pool was called — do not read "cycling" as "sprouting"[r1].
- **vs [[adult_mouse_liver_endothelial_gata4]] / [[adult_mouse_spleen_endothelial_gata6_nfic]]**: those are the **tissue clusters** (Gata4; Gata6/Nr5a1/Nfic regulons) — Li6 and Sp7 sit *inside* them as state-level subclusters; a proliferating liver EC is still a liver EC (same tissue cluster)[r1].
- **vs [[endothelial_interferon_activated_isg15_cross_tissue]]**: the IFN hub (B8/EDL5/H6/So6/Sp6) is an ISG-defined state present in brain/heart/muscle/spleen; in spleen it is **Sp6**, the sibling of Sp7 — the two are distinct special states and must not be merged into one "activated EC" label[r1].
- **vs [[crc_endothelial_ps10_tip_angiogenic_proliferating]]**: the human CRC tumour proliferating cluster is `HIF1A+ CSF3+` and is bundled into the angiogenic **pS10** program; here the cycling state is **homeostatic** (healthy adult mouse, no tumour, no HIF/CSF3 axis reported)[r1]. Same proliferation motif, different disease frame — do not transfer the tumour marker panel.
- **vs [[endothelial_cell]]**: the pan-endothelial gate (`PECAM1/CDH5/VWF/CLDN5`) is inherited; `Mki67`/CDK/HMG is a **state** overlay, not a lineage discriminator[r1].

## Annotation Pitfalls

- **Proliferation is a cell state, not a cell type**: filed at `granularity: cell_state`; `Mki67+` can overlay any vascular bed. Do not create a "proliferating EC lineage"[r1].
- **Low frequency is a statistical cliff**: Li6 = 1.4% and Sp7 = 0.6% of the tissue's ECs; at these sizes a cluster call is sensitive to clustering resolution (Seurat res = 1, k = 10) and to dissociation loss. Absence of a cycling subcluster in the other 9 tissues is **not** evidence of no endothelial turnover there[r1].
- **`Mki67` dropout is severe in 10x 3′ scRNA-seq**: mRNA detection of cycling markers is depth-dependent (mean 86,766 reads/cell, 1,308 genes/cell here); use the collective proliferating program (CDK + HMG panel) rather than `Mki67` alone, and prefer the validated protein readout (MKI67 immunostaining) when available[r1].
- **`MKI67` is not EC-exclusive**: it marks cycling cells of every lineage in the tissue — the immunostain must be read with an endothelial counterstain (CD105/CD31 was used here); a `Mki67+` cell in liver/spleen is as likely to be a cycling hepatocyte, lymphocyte or stromal cell[r1].
- **Proliferation versus angiogenesis are separable axes**: atlases that merge them (human CRC pS10) and atlases that keep them apart (this one, where cycling EC and tip-like EC are different tissues' subclusters) cannot be cross-gated; report the atlas-specific program[r1].
- **No lineage direction**: the pseudotime axis of this atlas runs artery → capillary → vein; the proliferating subclusters are **not** placed at either trajectory pole and carry no angiogenic pseudotime position — do not read them as a stem/progenitor pool[r1].
- **Mouse-only, 11 tissues, healthy adult**: no injury/regeneration context (partial hepatectomy, splenectomy) was profiled; homeostatic cycling rates cannot be extrapolated to repair-state proliferation[r1].

## References

- [r1] Kalucka, J., de Rooij, L. P. M. H., Goveia, J., Rohlenova, K., Dumas, S. J., Meta, E., ... & Carmeliet, P. (2020). Single-cell transcriptome atlas of murine endothelial cells. Cell, 180(4), 764-779.e20. 10.1016/j.cell.2020.01.015 | year: 2020 | if: 45.5 | weight: 42.5

## Notes

- `cell_state` child of [[endothelial_cell]] (`CL:0000115`); cross-tissue proliferation state of the **Kalucka 2020** adult mouse EC atlas — see [[kalucka2020_murine_endothelial_atlas]].
- **Anchor numbers to quote**: Li6 = **1.4%** of liver ECs; Sp7 = **0.6%** of spleen ECs; **22 shared genes**; program = cyclin-dependent kinases + HMG genes; **MKI67 protein validated** by double immunostaining[r1].
- **Two-subcluster construction**: this page deliberately merges two subcluster labels (Li6, Sp7) into one `cell_state` — the merge is licensed by the 22-gene shared program, and the atlas itself clusters all 78 subclusters **by tissue**, so the pairing is a KB-level inference, not the authors' own call[r1].
- **Relation to the tissue-over-vessel principle**: because hierarchical clustering of the 78 subclusters groups by **organ**, cross-tissue states such as this one are the exception that must be argued from a shared gene module — see [[tissue_dominant_over_vascular_bed_ec_identity]].
- **Vessel-bed position**: not assigned; the bed axis (artery → capillary → vein) is recorded at [[endothelial_arteriovenous_pseudotime_axis_adult_mouse]][r1].
- **Open questions**: ① are Li6/Sp7 the same cell state under two organs, or two independently-arising cycling states with a look-alike program (needs cross-tissue embedding, not done)? ② does the HMG-gene arm reflect chromatin remodelling during S-phase (Hmgb/Hmgn family) or a tissue-specific chromatin state? ③ what fraction of `Mki67+` nuclei in liver/spleen are endothelial *in situ* (the immunostain validated the existence, not the abundance)?[r1]