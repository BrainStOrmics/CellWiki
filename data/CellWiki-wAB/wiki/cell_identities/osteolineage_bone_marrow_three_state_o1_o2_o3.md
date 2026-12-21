---
id: osteolineage_bone_marrow_three_state_o1_o2_o3
type: cell_identity
granularity: lineage
title: Col2.3+ Bone Marrow Osteolineage States O1 (Col16a1hi Tnnhi, Mmp14+), O2 (Fbn1hi Igf1hi, primary Igf1 source), O3 (Bglaphi Car3hi, mature osteoblast)
aliases: [Col2.3+ osteolineage, Col2.3-Cre osteoblast clusters, O1 osteolineage, O2 osteolineage, O3 osteolineage, Bone marrow osteolineage O1/O2/O3, BM osteoblast states]
cl_id: CL:0000062
parent: fibroblast
confused_with: [osteo_car_cell_arteriolar_cxcl12_alpl, endosteal_fibroblast_pdpn_pdgfra_col1a1_low, ng2_msc_bone_marrow_pseudotime_apex, chondrocyte]
core_signature:
  rna:
    pos: [COL1A1, SP7, COL16A1, FBN1, BGLAP]
    neg: [LEPR]
---

# Col2.3+ Bone Marrow Osteolineage (O1 / O2 / O3)

> **`Col2.3-Cre`-labelled** (osteoblast-lineage) bone marrow stromal cells resolve into **three states** along a maturation axis: **O1** (`Col16a1-hi Tnn-hi`, `Mmp14+`), **O2** (`Fbn1-hi Igf1-hi`, the **primary `Igf1` source**, `Cd9+`), and **O3** (`Bglap-hi Car3-hi`, the **mature osteoblast** with the highest `Col1a1`)[r1].

## Contexts

### Mus musculus · Femur Bone Marrow (normal, 8–10 wk; Col2.3-Cre × Rosa26-LSL-tdTomato, lineage-sorted)
- **RNA** (`10x scRNA-seq`, CD45⁻Ter119⁻tdTomato⁺ osteolineage sort; 17,374 cells total across the three Cre drivers, 9,622 steady state): Col2.3-Cre cells split into **three osteolineage clusters O1 / O2 / O3** plus **extra Col2.3-only clusters** that are **not** osteolineage — a vascular cluster (C4), a glial cluster (C5) and a stromal-like cluster (C6)[r1]
- **O1** (`Col16a1-hi Tnn-hi`): +Col16a1[r1], +Tnn[r1], +Mmp14[r1], +Ostn[r1], +Angptl2[r1], +Edil3(Del-1)[r1], +Wnt5a[r1]
- **O2** (`Fbn1-hi Igf1-hi`): +Fbn1[r1], **hi:Igf1**[r1] — reported as the **primary `Igf1` source** of the niche — +Cd9[r1], and co-expresses **chondrocyte genes** including +Col10a1[r1]
- **O3** (`Bglap-hi Car3-hi`): **hi:Bglap**[r1], +Car3[r1], with the **highest Col1a1** of the three — the mature osteoblast state[r1]
- **Shared osteolineage backbone**: +Col1a1[r1], +Sp7[r1]; cells were sorted as CD45⁻/Ter119⁻/tdTomato⁺, so immune and erythroid transcripts are excluded by the sort gate rather than by a marker panel. The shared identity anchor across O1→O3 is the **`Col2.3-Cre` (Bglap-Cre) genetic label**, not a single transcript[r1]
- **O2 chondrocyte-like programme**: the co-expression of chondrocyte genes (`Col10a1`) is read as evidence of **osteogenic/chondrogenic transdifferentiation capacity** (chondrocyte→osteoblast) rather than misannotation[r1]
- **5-FU stress**: in the acute 5-FU arm the osteolineage compartment contracts while osteo-derived `Wnt5a` signal rises — see [[bone_marrow_5fu_stress_niche_response_program]][r1]
- **Spatial**: osteolineage states are the **endosteal / bone-lining** constituent of the four-niche map, sitting in the endosteal compartment together with endosteal fibroblasts ([[bone_marrow_niche_four_compartment_spatial_map]])[r1]

## Distinguishing

- **O1 vs O2 vs O3 (intra-lineage)**: **O1 = `Col16a1-hi Tnn-hi Mmp14+`** (earliest matrix-remodelling state; `Mmp14` = MT1-MMP); **O2 = `Fbn1-hi Igf1-hi Cd9+`** (fibrillin/IGF axis, chondrocyte-gene co-expression, primary `Igf1` source); **O3 = `Bglap-hi Car3-hi Col1a1-hi`** (terminally differentiated matrix-mineralising osteoblast)[r1]. `Bglap` polarity is the O3 anchor; `Igf1`/`Fbn1` the O2 anchor; `Col16a1`/`Tnn` the O1 anchor[r1].
- **vs [[osteo_car_cell_arteriolar_cxcl12_alpl]]**: Osteo-CAR is `Cxcl12+ Alpl+ Sp7-hi` but **`Bglap−`**, `Col1a1`-low and **reticular**; the osteolineage states are `Col1a1`-high, bone-lining and (O3) `Bglap+`. High `Sp7` alone is **not** an osteoblast gate. Reverse trap: `Spp1`/`Ibsp` mark the **osteo-primed perivascular** substate P4 of the LepR+ continuum, **not** these Col2.3+ states[r1].
- **vs [[endosteal_fibroblast_pdpn_pdgfra_col1a1_low]]**: endosteal fibroblasts are `Pdpn+ Pdgfra+ Col1a1-low` and are the source of the osteoblast-sensed `Bmp`/`PTHrP`/`FGF` signals; the osteolineage states are `Col1a1`-high and are the **receivers** of those signals, not the suppliers[r1].
- **vs [[ng2_msc_bone_marrow_pseudotime_apex]]**: the MSC apex is `Cspg4(Ng2)+ Nes+ Cxcl12-lo` and sits upstream; the osteolineage is the terminal `Col1a1-high` output of the mesenchymal hierarchy[r1].
- **vs chondrocyte**: O2 co-expresses chondrocyte genes (`Col10a1`) but is captured inside the **`Col2.3-Cre`** gate; a chondrocyte phenotype is `Acan+ Sox9+` and sits in the endosteal compartment as a separate population[r1].
- **vs extra Col2.3-only clusters (C4/C5/C6)**: the **vascular (C4)**, **glial (C5)** and **stromal-like (C6)** clusters are tdTomato⁺ under `Col2.3-Cre` but are **not** osteolineage — the Cre label is **not** an osteoblast guarantee[r1].

## Annotation Pitfalls

- **`Col2.3-Cre` is leaky**: a `Col2.3-Cre` tdTomato⁺ sort yields **vascular (C4), glial (C5) and stromal-like (C6)** clusters. Never annotate osteolineage from the `tdTomato+` gate alone; require the `Col1a1`-high / `Bglap`(O3) / `Fbn1-Igf1`(O2) / `Col16a1-Tnn`(O1) expression anchors[r1].
- **Three states, not three cell types**: `O1/O2/O3` are **states along one `Col2.3+` maturation axis**, not three independent lineages; they are grouped on this page with `granularity: cell_lineage` for that reason[r1].
- **`Igf1` is a state marker, not a niche-wide one**: `Igf1` is called the O2-specific primary source; assigning `Igf1` source status to the whole osteolineage (or to CAR cells) is not supported[r1].
- **`Mmp14` is not osteoclast-exclusive**: here `Mmp14` marks osteolineage state O1; osteoclasts were **not captured** in this dataset (size-related dropout), so no osteoclast marker panel can be validated from it[r1].
- **Chondrocyte genes inside an osteoblast gate**: `Col10a1` in O2 must not be read as a chondrocyte contamination call — the paper interprets it as osteogenic transdifferentiation capacity[r1].
- **Lineage-sorted, not unbiased**: `Col2.3-Cre`/`Lepr-Cre`/`VEcad-Cre` FACS gates mean tdTomato-negative stroma is absent from this atlas; cluster frequencies are relative to the sorted pool, not to whole marrow[r1].
- **Cluster labels are paper-local**: `O1/O2/O3` and `C4/C5/C6` are Tikhonova 2019 cluster names, recorded in `aliases`; they must not be confused with cluster numbering from other BM atlases[r1].

## References

- [r1] Tikhonova, A. N., Dolgalev, I., Hu, H., Sivaraj, K. K., Hoxha, E., Cuesta-Domínguez, Á., ... & Aifantis, I. (2019). The bone marrow microenvironment at single-cell resolution. Nature, 569(7755), 222-228. 10.1038/s41586-019-1104-8 | year: 2019 | if: 50.5 | weight: 47

## Notes

- Cell Ontology anchor: `CL:0000062` (osteoblast), borrowed as the closest ontology term; the page itself is a **three-state** grouping of one `Col2.3-Cre` lineage, so `granularity: cell_lineage`[r1].
- `parent: fibroblast` is the bone-marrow mesenchymal lineage anchor used across this wiki (shared with [[ng2_msc_bone_marrow_pseudotime_apex]]), **not** a claim of transcriptomic equivalence to generic `Col1a1-high` fibroblasts — the osteolineage is `Pdpn−`[r1].
- **Context page**: [[tikhonova2019_bone_marrow_microenvironment_scrna]] (VEcad-Cre / Lepr-Cre / Col2.3-Cre × Rosa26-LSL-tdTomato, CD45⁻Ter119⁻tdTomato⁺ sort, 10x scRNA-seq, Seurat CCA batch correction, MAST DE; 9,622 steady-state + 7,752 post-5-FU cells)[r1].
- **Atlas-level scale**: 11 steady-state niche clusters — vascular endothelial V1 (arterial, `Ly6a/Sca1-high`) and V2 (sinusoidal, `Stab2-high`), LepR⁺ perivascular P1–P4, osteolineage O1–O3, plus a cycling `Mki67+` cluster; the osteolinage O1–O3 belong to the Col2.3 arm of that atlas[r1].
- Paired reading: [[bone_marrow_niche_four_compartment_spatial_map]], [[bone_marrow_5fu_stress_niche_response_program]], [[lepr_msc_adipo_osteo_pseudotime_continuum_5fu_p5]], [[osteo_car_cell_arteriolar_cxcl12_alpl]], [[osteoblast_sensed_signals_from_endosteal_fibroblasts]].
- **Open question**: no joint embedding of the Col2.3⁺ states with the Baccin (2020) osteoblast / endosteal-fibroblast taxonomy is available; the `Col16a1`/`Fbn1`/`Bglap` state axis has not been reconciled with the endosteal-niche deconvolution of [[bone_marrow_niche_four_compartment_spatial_map]].