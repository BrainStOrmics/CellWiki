---
id: early_neuroblast_nhlh
type: cell_identity
granularity: cell_state
title: Early Embryonic Neuroblast (ENbl; Nhlh1+ Nhlh2+, post-mitotic, posterior-first)
aliases: [ENbl, Early neuroblast, Nhlh1+ neuroblast, Pan-neuronal neuroblast state]
cl_id: "CL:0000233"
parent: neuron
confused_with: [neuroepithelial_early_embryo, neuromesodermal_progenitor, forebrain_gabaergic_lineage]
core_signature:
  rna:
    pos: [Nhlh1, Nhlh2, Ebf1, Ebf2, Ebf3, Sox4, Neurod1, Lhx1]
    neg: [Fez1, Sox3, Cdx4]
---

# Early Embryonic Neuroblast (ENbl)

> E8–E10 post-mitotic neuroblasts carrying the **pan-neuronal neuroblast module** (`Nhlh1+ Nhlh2+ Ebf1-3+`); transcriptomically enriched for midbrain/hindbrain identity with **low telencephalic genes** — the first-born neurons appear **posteriorly**.

## Contexts

### Mus musculus · Embryonic brain (E8–E10, pan-regional)
- **RNA** (`scRNA`, 10x Chromium v1): +Nhlh1[r1], +Nhlh2[r1], +Ebf1[r1], +Ebf2[r1], +Ebf3[r1]
- **RNA** (`scRNA`, regional composition): heterogeneous population, **enriched midbrain/hindbrain signature** with **low telencephalic genes**[r1] → a spatial-statistical reading of neurogenesis-onset order: first-born neurons appear posteriorly[r1]
- **RNA** (`scRNA`, shared module): `Nhlh1`, `Nhlh2`, `Ebf1-3` are shared across **all** neuronal lineages at/just after cell-cycle exit (all lineages except glial)[r1]

### Mus musculus · Embryonic brain (E9.5, diencephalon / hindbrain; Stereo-seq)
- **Spatial** (`Stereo-seq`, bin50 ≈ 36 µm, sagittal 2 sections; MOSTA — see [[mosta_mouse_organogenesis_stereoseq_chen2022]]): a **small `Nhlh1/2+` neuroblast-like cluster is already present at E9.5** and localizes to the **diencephalon / hindbrain** territory[r2] — a **spatially-resolved confirmation** of the posterior-first rule derived from composition statistics at [r1]
- **Regional support** (`spatially-constrained Leiden`, spatial kNN=8 ∪ expression kNN=30): at E9.5 the brain resolves into four `Pax6+`/`Sox2+` neuroepithelial clusters (telencephalon, diencephalon, midbrain, hindbrain) **plus** this small neuroblast-like cluster — see [[tal_regional_telencephalon_diencephalon_midbrain_hindbrain]][r2]
- **Early neuroblast TFs** (`AUCell` / SCENIC regulon readout at E9.5): +Sox4[r2], +Neurod1[r2], +Lhx1[r2] — the regulon-level markers called for early neuroblasts in this atlas, complementing the `Nhlh1/Nhlh2/Ebf1-3` transcript module[r1,r2]
- **Compositional caveat**: the cluster is **small** relative to the four neuroepithelial clusters[r2], consistent with the low absolute neuroblast fraction at E9.5 (neurogenesis is just beginning); it is **not** a spatial measure of per-cell birth order[r2]

## Distinguishing

- **vs [[neuroepithelial_early_embryo]]**: ENbl are post-mitotic (`Nhlh1+ Nhlh2+`) and have lost the `Fez1/Sox3/Pax6/Pdzph1` stem module; unspliced RNA fraction is elevated in post-mitotic cells in this dataset[r1].
- **vs [[neuromesodermal_progenitor]]**: NMP are `Cdx4+ Cdx1+` mitotic caudal progenitors; ENbl lack the caudal Cdx/Hox gear and are differentiation-committed[r1].
- **vs [[forebrain_gabaergic_lineage]]** — **key exception**: the forebrain GABAergic lineage **lacks Nhlh1** (and shows low `Nhlh2`), the lineage-specific exception to the otherwise pan-neuronal neuroblast program; `Ebf1-3` remain shared[r1].
- **vs lineage-specific neuroblasts**: the pan-neuronal state must be resolved further by downstream lineage programs (e.g. the [[cortical_excitatory_pseudolineage]] `Emx1 → Eomes → Tbr1 → Satb2` cascade) — `Nhlh1/2` alone does not assign regional or neurotransmitter identity[r1].
- **vs [[tal_regional_telencephalon_diencephalon_midbrain_hindbrain]]**: the E9.5 neuroepithelial clusters are `Pax6+`/`Sox2+` **mitotic stem** pools carrying regional TF codes (telencephalon `Emx1/2`, diencephalon `Tcf7l2/Barhl2/Dbx1`, midbrain `En1/2`, hindbrain `Hoxa5/Hoxb5`)[r2]; ENbl are post-mitotic and are defined by the shared neuroblast module plus `Sox4/Neurod1/Lhx1`[r1,r2]. Both are present as **separate** clusters at E9.5[r2].
- **vs glial/neuronal mature states**: `Sox4` and `Neurod1` are **early-neuroblast** TFs at E9.5 in this atlas[r2] — they are not evidence of a mature neuronal identity nor of a specific neurotransmitter; `Neurod1` alone must not be read as glutamatergic/pan-neuronal commitment at bin50 resolution[r2].

## References

- [r1] La Manno, G., Siletti, K., Furlan, A., Gyllborg, D., Vinsland, E., Mossi Albiach, A., ... & Linnarsson, S. (2021). Molecular architecture of the developing mouse brain. Nature, 596(7870), 92-96. 10.1038/s41586-021-03775-x | year: 2021 | if: 50.5 | weight: 48
- [r2] Chen, A., Liao, S., Cheng, M., Ma, K., Wu, L., Lai, Y., ... & Wang, J. (2022). Spatiotemporal transcriptomic atlas of mouse organogenesis using DNA nanoball-patterned arrays. Cell, 185(10), 1777-1792. 10.1016/j.cell.2022.04.003 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **Spatial confirmation vs composition statistic**: [r1] infers posterior-first from a **population-level** midbrain/hindbrain enrichment; [r2] adds a **spatially located** E9.5 `Nhlh1/2+` cluster in diencephalon/hindbrain. The two agree in direction but are not independent measurements of the same quantity — [r2] is a **bin50-domain** (multicellular) observation, so it does not resolve individual neuroblasts and cannot exclude a few telencephalic neuroblasts at E9.5 (see [[stereoseq_binning_resolution_sensitivity_tradeoff]]).
- **bin50 is not single-cell**: at bin50 (≈36 µm) the "neuroblast-like cluster" is a **region/domain-level** label, and `Nhlh1/2` dropout inside such a bin is expected; do not read cluster size as an absolute neuroblast count[r2].
- **Two-stage support**: the E9.5 atlas recovers the neuroblast cluster **alongside** (not inside) the diencephalon/hindbrain neuroepithelial clusters[r2] — consistent with [r1]'s claim that neuroblasts have exited the `Fez1/Sox3/Pax6/Pdzph1` stem state.
- **Regulon-level markers differ by tier**: `Sox4/Neurod1/Lhx1` are the E9.5 **early-neuroblast** TFs reported by [r2] (regulon/SCENIC readout), while the `Nhlh1/Nhlh2/Ebf1-3` module is the transcript-level gate from [r1]. Neither list is a substitute for the other; cite both.
- **Temporal resolution**: [r2] only has 2 sagittal sections per stage (E9.5–E16.5), so the posterior-first claim rests on **E9.5 alone** in this atlas — it is not a temporal series of neurogenesis onset.

- **"First-birth posterior" gradient**: the posterior enrichment is a population-level compositional statistic (midbrain/hindbrain signature high, telencephalic low), not a per-cell timing measurement — do not read it as proof that individual telencephalic neuroblasts are absent at E8[r1].
- **Annotation pitfall**: `Nhlh1` dropout is common; the GABAergic exception means an `Nhlh1-` neuroblast must be checked against `Dlx2/Gad1-2` before being called non-neuronal[r1].
- **Granularity**: recorded as a `cell_state` (pan-lineage differentiation state rather than a regional cell type); regional neuroblast identities are captured downstream in their respective lineage pages[r1].