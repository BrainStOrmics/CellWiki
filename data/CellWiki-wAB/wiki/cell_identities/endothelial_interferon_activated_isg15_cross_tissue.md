---
id: endothelial_interferon_activated_isg15_cross_tissue
type: cell_identity
granularity: cell_state
title: Interferon-Activated EC — Cross-Tissue IFN Hub (B8/EDL5/H6/So6/Sp6; 1.7-11.6%; 8 shared ISGs, ISG15+ IHC-validated)
aliases:
  - IFN-activated EC
  - ISG15+ endothelial cell
  - ISG-high endothelial state (Kalucka 2020)
  - interferon endothelial hub
  - B8 / EDL5 / H6 / So6 / Sp6 IFN-EC
cl_id: CL:0000115
parent: endothelial_cell
confused_with:
  - endothelial_interferon_antiviral_isg_state
  - brain_endothelial_adult_mouse_pglyrp1_foxq1
  - endothelial_angiogenic_tip_apln_col4a2_cross_tissue
  - endothelial_proliferating_mki67_li6_sp7
core_signature:
  rna:
    pos: [Isg15, Ifit1, Ifit3, Ifitm3, Rsad2, Stat1, Pecam1, Cdh5]
    neg: [Prox1, Lyve1, Ptprc]
  protein:
    pos: [ISG15, CD105, CD31]
---

# Interferon-Activated EC — Cross-Tissue IFN Hub (B8/EDL5/H6/So6/Sp6; 1.7-11.6%)

> A **cross-tissue interferon-activated endothelial state**: recovered independently in **brain, heart, skeletal muscle and spleen** as subclusters **B8 / EDL5 / H6 / So6 / Sp6**, **1.7–11.6%** of the respective EC compartments, sharing **8 interferon-induced genes**[r1]. **ISG15 protein was validated** by double immunostaining (`CD105`/`CD31` + ISG15) — one of only four protein-level validations in the whole atlas[r1]. Because it recurs across tissues regardless of vessel bed, it is the atlas's clearest demonstration that **endothelial identity is not entirely tissue-locked**: a shared, immune-driven **state** sits on top of tissue-specific identity (contrast with [[tissue_dominant_over_vascular_bed_ec_identity]])[r1].

## Contexts

### Mus musculus · Brain / Heart / Skeletal muscle / Spleen (normal, adult)
- **RNA** (`10x Genomics 3' scRNA-seq`, single tube, 5 healthy adult mice pooled across 11 tissues; 39,182 sequenced / 32,567 ECs at 83% on `Pecam1`+`Cdh5`; 86,766 reads/cell, 1,308 genes/cell; Seurat res = 1, k = 10; limma DE; rank-product markers; GSVA vs 615 MSigDB vascular gene sets; SCENIC): +Isg15[r1], +Ifit1[r1], +Ifit3[r1], +Ifitm3[r1], +Rsad2[r1], +Stat1[r1]; pan-endothelial backbone `+Pecam1`/`+Cdh5`[r1]
- **Subclusters and frequency**: **B8** (brain), **EDL5** (extensor digitorum longus, skeletal muscle), **H6** (heart), **So6** (soleus), **Sp6** (spleen); **1.7–11.6%** of the respective tissue EC pools[r1]
- **Shared program**: **8 common interferon-induced genes** across the four tissues — the defining evidence for a *shared* rather than tissue-idiosyncratic state[r1]
- **Protein** (double immunostaining, `CD105`/`CD31` + ISG15): **ISG15 protein confirmed** in CD105/CD31-positive endothelium[r1]
- **Tissue distribution**: brain, heart, skeletal muscle (both soleus and EDL), spleen. **Not** reported as a dominant state in liver, lung, kidney or gut in this atlas[r1]
- **Bed independence**: the state occurs on endothelium of different beds within the same tissue — it is an **overlay**, not a rung of the [[endothelial_arteriovenous_pseudotime_axis_adult_mouse]][r1]
- **Context of co-occurring states**: in the same tissue clusters, the atlas also resolves [[endothelial_angiogenic_tip_apln_col4a2_cross_tissue]] and [[endothelial_proliferating_mki67_li6_sp7]] — i.e. three **bed-independent state modules** layered on tissue identity[r1]
- **Caveat**: "normal" adult mice, untreated, no infection or IFN challenge; the signal reflects **baseline** interferon tone[r1]

### Mus musculus · Brain (normal, adult P60–70) — the KB's Drop-seq IFN state
- **RNA** (`Drop-seq`, 9-region atlas, 690,207 cells; EC n = 16,248): **IC 10** — a cross-vessel-type interferon/antiviral independent component: `+Ifit1 +Ifit2 +Ifit3 +Ifitm3 +Iigp1 +Irgm1 +Gbp7 +Isg15 +Rsad2`[r2] → [[endothelial_interferon_antiviral_isg_state]]
- **Cross-atlas correspondence**: both atlases find a **brain** endothelial IFN state with `Isg15` at its core, and both describe it as **overlaid on vessel segments rather than defining one**[r1,r2]. [r1] adds (a) the **cross-tissue** dimension (4 tissues), (b) an **8-gene shared ISG list**, and (c) **ISG15 protein validation**; [r2] adds the **IC-based** formalization and the explicit statement that the signal is shared by arterial- and venous-side cells[r1,r2]

## Distinguishing

- **vs [[endothelial_interferon_antiviral_isg_state]]**: that page is the **brain-only, Drop-seq, IC 10** formalization (`Ifit1/2/3, Ifitm3, Iigp1, Irgm1, Gbp7, Isg15, Rsad2`) with **no protein validation**[r2]; this page is the **cross-tissue (B8/EDL5/H6/So6/Sp6) 10x** formalization with **ISG15 protein confirmed** and an 8-gene shared core[r1]. The ISG core overlaps (`Isg15`, `Ifit1`, `Ifit3`, `Ifitm3`, `Rsad2`) but the gene lists are **not identical** (`Iigp1`/`Irgm1`/`Gbp7` come from [r2]; the full 8-gene shared list is only in [r1]). **Cross-linked; do not merge on `Isg15` alone**
- **vs [[brain_endothelial_adult_mouse_pglyrp1_foxq1]]**: the brain tissue container is a **barrier-transport** identity (`Pglyrp1`-unique, `Foxq1` regulon)[r1]; this page is an **overlay state** that can occur on any bed. The two labels co-exist on the same cell
- **vs [[endothelial_angiogenic_tip_apln_col4a2_cross_tissue]]**: both are cross-tissue state modules in this atlas, but the tip pool is `Apln/Col4a2/Trp53i11+` (heart, muscle, kidney, testis) and this is `Isg15+` (brain, heart, muscle, spleen)[r1]. **Different tissue sets** — the two modules are not the same cells
- **vs [[endothelial_proliferating_mki67_li6_sp7]]**: proliferation (Li6/Sp7, CDK/HMG) is a separate state module with `MKI67` protein validation; `Isg15` and `Mki67` programs are reported as distinct subclusters[r1]
- **vs myeloid/lymphoid IFN cells**: `Isg15`, `Ifitm3`, `Rsad2` are extremely high in **infiltrating leukocytes**; a false ISG+ endothelial cluster can be produced by intravascular white cells. This atlas gated on `Pecam1`+`Cdh5` and excluded `Ptprc`, `Acta2`, `Col1a1`, `Pdgfrb`, `Hba-a1`/`Hba-a2`/`Hbb-bs` — which is the mitigation, not a guarantee
- **vs [[endothelial_cell]]**: the pan-endothelial gate is inherited; the ISG module is the added state

## Annotation Pitfalls

- **An ISG program is a STATE, not a cell type — and not a disease**: these are **healthy, untreated** mice. Do **not** annotate "virus-infected endothelium", "IFN-γ-treated", or a disease term from `Isg15+`. The atlas reports no infection, no IFN injection, no autoimmune model[r1]
- **Baseline IFN tone may be a technical artifact**: a single-tube 10x pooling of 11 dissociated tissues from 5 animals can generate ambient RNA and dissociation stress; no ambient-RNA correction or un-dissociated (nuclei) control was reported. The `Isg15+` subcluster could partly reflect dissociation/ambient stress — this caveat applies equally to [r2][r1,r2]
- **Tissue distribution is a composition statement, not a biological absence claim**: the absence of an IFN subcluster in liver/lung/kidney/gut is a **detection-scope** statement under 1,308 genes/cell; it does not show those tissues lack IFN-activated EC
- **1.7–11.6% is a wide, poorly determined range**: pooled dissociation with differential survivability and shallow per-cell gene detection makes small-state frequency estimates unstable. Never use this range as a quantitative biological claim
- **Only ISG15 is protein-validated; the 8-gene list is transcript-only**: the immunostain panel was `CD105`/`CD31` + ISG15. `Ifit1`/`Ifit3`/`Ifitm3`/`Rsad2`/`Stat1` were **not** stained; nor was the identity of the ISG15+ cells checked by multiplex in-situ
- **`Isg15` is not EC-specific** (broad immune/epithelial expression) and **`Stat1` is ubiquitous** — neither is a gating gene without the pan-endothelial backbone
- **Naming of the 8 shared genes**: the atlas reports "8 common interferon-induced genes" without stating whether the mouse-specific genes (`Rsad2`/viperin, `Ifitm3`) are in the shared core. Do not assume the human ISG orthology set transfers — check orthologs before cross-species use
- **Subcluster IDs are single-paper labels** (B8/EDL5/H6/So6/Sp6): anchor cross-dataset comparisons on the marker panel, not the IDs
- **Do not merge with the human tumor IFN-reprogrammed endothelium**: tumor ECs in the human pan-cancer compendium repress ISG/antigen-presentation programs (`pS05`)[r3] and post-TNT rectal-cancer ECs carry an IFN-coupled APC program[r4] — entirely different disease contexts. A steady-state mouse state and a therapy-remodeled human tumor state are not interchangeable

## References

- [r1] Kalucka, J., de Rooij, L. P. M. H., Goveia, J., Rohlenova, K., Dumas, S. J., Meta, E., ... & Carmeliet, P. (2020). Single-cell transcriptome atlas of murine endothelial cells. Cell, 180(4), 764-779.e20. 10.1016/j.cell.2020.01.015 | year: 2020 | if: 45.5 | weight: 42.5
- [r2] Saunders, A., Macosko, E. Z., Wysoker, A., Goldman, M., Krienen, F. M., de Rivera, H., ... & McCarroll, S. A. (2018). Molecular diversity and specializations among the cells of the adult mouse brain. Cell, 174(4), 1015-1030.e16. 10.1016/j.cell.2018.07.028 | year: 2018 | if: 45.5 | weight: 41.5
- [r3] Pelka, K., Hofree, M., Chen, J. H., Sarkizova, S., Pirl, J. D., Jorgji, V., ... & Regev, A. (2021). Spatially organized multicellular immune hubs in human colorectal cancer. Cell, 184(18), 4734-4752. 10.1016/j.cell.2021.08.003 | year: 2021 | if: 45.5 | weight: 43
- [r4] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3

## Notes

- `cell_state` child of [[endothelial_cell]]; `CL:0000115`.
- Context: [[kalucka2020_murine_endothelial_atlas]]; organizing principle contradicted-in-part by this state: [[tissue_dominant_over_vascular_bed_ec_identity]]; bed coordinate: [[endothelial_arteriovenous_pseudotime_axis_adult_mouse]].
- **Brain-EC IFN sibling (different platform, no protein validation)**: [[endothelial_interferon_antiviral_isg_state]] (IC 10, Drop-seq)[r2]. Cross-linked, **not merged**.
- **Co-modules**: [[endothelial_angiogenic_tip_apln_col4a2_cross_tissue]], [[endothelial_proliferating_mki67_li6_sp7]].
- **Open questions**: ① what drives baseline endothelial ISG expression in healthy mice — physiological IFN tone, microbiome, housing, or dissociation stress; ② whether the state is enriched in a specific bed within each tissue (no spatial data); ③ the identity of the full 8 shared ISGs and whether the human orthology panel transfers; ④ whether `Isg15+` EC in the spleen represents a distinct sinusoidal state or lymphocytes adhering/ambient RNA; ⑤ multiplex in-situ co-localization of ISG15 with `Pecam1` and with endothelial bed markers.