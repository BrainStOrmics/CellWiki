---
id: tabula_muris_lec_chodl_limb_muscle
type: cell_identity
granularity: cell_type
title: Lymphatic Endothelial Cell, Chodl+ (Novel Limb-Muscle Endothelial Population; Tabula Muris)
aliases: [Chodl+ limb muscle endothelial cell, Chodl-expressing cell population in limb muscle, Chodl+ EC (Tabula Muris), TM limb-muscle Chodl population]
cl_id: CL:0002138
parent: endothelial_cell
confused_with: [endothelial_lyve1_lymphatic, cardiac_lymphatic_ec_prox1_flt4_pdpn_tucker, pancreatic_neonatal_lymphatic_endothelial, tabula_muris_endothelial_cell_crossorgan_cluster, tabula_muris_brain_endothelial_heterogeneous]
core_signature:
  rna:
    pos: [Chodl, Pecam1, Cdh5]
    neg: [Ptprc, Epcam]
---

# Lymphatic Endothelial Cell, Chodl+ (Novel Limb-Muscle Endothelial Population; Tabula Muris)

> One of the paper's explicitly flagged **notable new biology** findings: a **`Chodl`-expressing cell population in limb muscle** recovered by the 20-organ adult mouse survey[r1]. `Chodl` (chondrolectin) is a canonical **lymphatic endothelial** gene in other contexts[r1], so the population is filed here under the lymphatic endothelial identity (`CL:0002138`) with `parent: endothelial_cell`. The paper itself frames it more cautiously — as a **novel marker-defined limb-muscle population** — so this page keeps both framings (see Annotation Pitfalls).

## Contexts

### Mus musculus · Limb muscle (normal, adult ~3 months, perfused)
- **RNA** (`scRNA`, FACS plate-based full-length + 10x droplet 3′ on the same tissue): +Chodl[r1] — the population is **defined by `Chodl`** and is the limb-muscle anchor of the cross-organ endothelial compartment[r1]
- **Design**: the survey used **7 C57BL/6JN mice (3 female, 4 male), 10–15 weeks**, all 20 organs harvested from the **same animals**, with organs **perfused before dissociation**[r1] — a design choice intended to recover **tissue-resident** rather than circulating populations[r1]
- **Where it sits in the global clustering**: endothelial cells from **≥5 organs co-cluster** in the pooled FACS tSNE (**clusters 3 and 48**), i.e. cell-type identity — not tissue of origin — is the dominant axis of variance at this granularity[r1] → [[tabula_muris_endothelial_cell_crossorgan_cluster]]
- **Lineage cross-reference (other organs, not this paper)**: `Chodl`-marked lymphatic endothelium is **orthogonal** to the human/mouse liver LEC2/eLTo axis and to the cardiac `PROX1+ FLT4+ PDPN+` L-EC of [[cardiac_lymphatic_ec_prox1_flt4_pdpn_tucker]] — different organs, different definition panels, no cross-dataset alignment was performed[r1]
- **Sibling lymphatic pages in this KB** (do NOT merge): [[endothelial_lyve1_lymphatic]] (tumour `LYVE1+ PROX1+ CCL21+` on a `PECAM1+` backbone), [[pancreatic_neonatal_lymphatic_endothelial]] (`LYVE1+ PDPN+ FLT4+ PROX1+`, human neonatal pancreas), [[cardiac_lymphatic_ec_prox1_flt4_pdpn_tucker]] (`PROX1/FLT4/PDPN`, human heart)

## Distinguishing

- **vs [[tabula_muris_endothelial_cell_crossorgan_cluster]]**: that page is the **cross-organ aggregation container** (FACS clusters 3 & 48, ≥5 organs); this page is a **`Chodl`-marked limb-muscle entity** called out separately by the authors. A cell can be in the cross-organ endothelial cluster *and* be `Chodl+`; the two pages are not alternatives[r1].
- **vs [[endothelial_lyve1_lymphatic]] / [[cardiac_lymphatic_ec_prox1_flt4_pdpn_tucker]] / [[pancreatic_neonatal_lymphatic_endothelial]]**: those are `LYVE1/PROX1/PDPN/FLT4`-gated LEC definitions from tumour, human heart and human neonatal pancreas atlases respectively. **No `Chodl`-only-vs-`PROX1` reconciliation exists** in this paper; do not treat `Chodl` as interchangeable with `LYVE1`, `PROX1` or `PDPN` in a shared gate[r1].
- **vs [[endothelial_cell]]**: the pan-endothelial backbone (`PECAM1`, `CDH5`, `VWF`, `CLDN5`, `KDR`) is inherited; `Chodl` is the distinguishing axis here. Because the paper's FACS clusters pool ECs across ≥5 organs, **`Chodl+` should be read as a limb-muscle-restricted marker statement**, not as a pan-endothelial marker[r1].
- **vs leukocyte/lymphoid populations in limb muscle**: gating must keep `-Ptprc` (CD45) — as the paper's own worked example shows, "leukocyte"-annotated cells can be **mis-annotated endothelium** in the opposite direction (10 thymus "leukocyte" cells inside endothelial cluster 3 turned out to be `Pecam1+` endothelium)[r1] → [[tabula_muris_celltype_identity_dominates_batch]]

## Annotation Pitfalls

- **The paper's framing is "novel population", not "new LEC subtype"**: Tabula Muris lists *"a Chodl-expressing population in limb muscle"* among its notable new biology findings[r1]. Filing it under lymphatic endothelium is an **annotation decision by this KB**, grounded in `Chodl` being a canonical LEC gene — the label `CL:0002138` must not be quoted back as the authors' own call[r1].
- **Cluster-level annotation only**: the paper annotates **clusters, not cells**[r1]. Populations of **<30 cells** are invisible to this design (mis-annotation is confined to populations <30 cells, <4% of the dataset) — so absence of a `Chodl+` cluster in an organ is **not** evidence that `Chodl+` cells are absent[r1].
- **Platform-by-organ gene-detection confound**: FACS yields ~2× more genes per cell than droplet in **seven organs** (bladder, liver, lung, mammary gland, trachea, tongue, spleen) but is **comparable in heart and marrow**[r1] → [[tabula_muris_gene_detection_platform_organ_confound]]. Limb muscle is **not** in the ~2× list, so a `Chodl` detection difference between platforms/organ is **not** interpretable as biology until the organ-specific detection floor is accounted for[r1].
- **Perfused organs**: because organs were perfused, this is a **tissue-resident** read; circulation-borne `Chodl+` cells (if any) are deliberately depleted, so the population is not a blood-contamination artifact — and conversely, **blood-associated states are under-represented**[r1].
- **`Chodl` is not limb-muscle-exclusive in general biology**: chondrolectin marks other populations (e.g. lymphoid-primed progenitors, skeletal-muscle-associated subsets) in other literature. `Chodl+` alone is **not** a cell-type gate — require an endothelial backbone (`+Pecam1/+Cdh5`) and `-Ptprc`[r1].
- **Dissociation artifacts are organ-specific**: IEG/dissociation-associated transcripts are detectable in several organs **including limb muscle**, though the magnitude is organ-specific and the authors argue it does not compromise cell-type identification[r1]. Cross-organ DEG lists (including for this population) therefore carry organ-specific artifact structure[r1].

## References

- [r1] Schaum, N., Karkanias, J., Neff, N. F., May, A. P., Quake, S. R., Wyss-Coray, T., Darmanis, S., Batson, J., Botvinnik, O., Chen, M. B., ... & Wyss-Coray, T. (2018). Single-cell transcriptomics of 20 mouse organs creates a Tabula Muris. Nature, 562(7727), 367-372. 10.1038/s41586-018-0590-4 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **Parent**: `parent: endothelial_cell` (`CL:0000115`); `cl_id: CL:0002138` is the **lymphatic** endothelial CL anchor, borrowed for this page because `Chodl` is a canonical LEC gene[r1]. The lineage anchor already hosts `LYVE1+`- and `PROX1+`-gated LEC children — this page is a **third, `Chodl`-gated** limb-muscle entry, kept separate on purpose.
- **Granularity**: filed at `cell_type` (marker-defined population in a specific organ), **not** `cell_state` — the paper reports a marker-defined population rather than an activation state[r1].
- **Feature pairing**: the descriptive feature page for the `Chodl` finding is [[tabula_muris_limb_muscle_chodl_novel_population]].
- **Open questions**: ① whether the `Chodl+` limb-muscle population is `Prox1+`/`Lyve1+` — Tabula Muris does not report this (`Chodl` is the only reported discriminator here)[r1]; ② whether limb-muscle lymphatics were under-annotated by the **cluster-level, <30-cell-blind** annotation, i.e. whether this is a genuine new population or the tip of an unannotated limb-muscle lymphatic compartment[r1]; ③ no protein/in-situ validation exists for `Chodl` in this dataset (Smart-seq2 plate-based + 10x droplet are both RNA-only)[r1].