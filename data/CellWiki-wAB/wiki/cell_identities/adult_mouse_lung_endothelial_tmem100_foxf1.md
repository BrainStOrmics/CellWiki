---
id: adult_mouse_lung_endothelial_tmem100_foxf1
type: cell_identity
granularity: cell_type
title: Adult Mouse Lung Endothelial Cell (Tmem100-unique; Foxf1 regulon; MHC-II+ immunoregulatory; cAMP metabolism)
aliases: [Adult mouse lung EC, Lung EC (Kalucka 2020), Lung tissue cluster, Foxf1+ lung endothelial cell, Tmem100+ lung endothelial cell]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_capillary_tmem100_scavenging, endothelial_vein_fabp4_mhc2, adult_mouse_liver_endothelial_gata4, endothelial_arterial_venous_general]
core_signature:
  rna:
    pos: [Pecam1, Cdh5, Tmem100]
    neg: [Prox1, Lyve1, Ptprc]
---

# Adult Mouse Lung Endothelial Cell (Tmem100-unique; Foxf1 regulon)

> The **lung tissue cluster** of the Kalucka 2020 adult mouse EC atlas: its tissue-*unique* lead marker is **`Tmem100`**, its tissue-defining SCENIC regulon is **`Foxf1`**, and its functional signature is **immunoregulatory / MHC class II** (immune surveillance) plus **cAMP metabolism**[r1].

## Contexts

### Mus musculus · Lung (normal, adult; all beds)
- **RNA** (`10x single-tube scRNA-seq`, 11 tissues, >32,000 ECs, 78 subclusters): pan-endothelial gate +Pecam1[r1], +Cdh5[r1], -Ptprc[r1], -Prox1[r1] (lymphatics pooled separately)
- **Tissue-unique lead marker**: **Tmem100** — one of only **three** tissue-*unique* EC markers reported in the atlas (with **Pglyrp1** for brain and **Lcn2** for testis); the conserved multi-tissue markers are only `Fabp4`, `Aqp7`, `Nkx2-3`[r1]
- **Chromatin/regulon** (`SCENIC`, RcisTarget mm9): **Foxf1** is the tissue-defining regulon for lung ECs[r1]
- **GSVA program** (`615 MSigDB vascular gene sets`): **immunoregulatory / MHC class II** — the immune-surveillance arm that is the lung's distinctive GSVA readout — plus **cAMP metabolism** (cyclic-nucleotide handling, characteristic of the pulmonary circulation)[r1]
- **Bed detail**: **lung veins show a distinct metabolic signature** — i.e. as in liver and brain, the intra-tissue bed difference is carried by **metabolic** genes rather than by canonical structural artery/vein markers[r1]
- **Taxonomy position**: in hierarchical clustering of the 78 subclusters, lung ECs group by **organ** rather than joining a pan-tissue artery/capillary/vein branch — see [[tissue_dominant_over_vascular_bed_ec_identity]][r1]
- **Caveat on tissue-uniqueness**: `Tmem100` is the lung's *unique* marker **within this 11-tissue EC panel**; it is a known vascular/endothelial gene in other contexts (embryonic capillary endothelium, human LUAD capillary EC) and is not an EC lineage gate — see Distinguishing[r1]

## Distinguishing

- **vs [[endothelial_capillary_tmem100_scavenging]]**: that page is a **human pan-cancer tumour** capillary state (`E11-capillaries-TMEM100`, `+TMEM100/+HPGD`, complement-high, MHC-I-high, NT-enriched) — the same gene, a different species, disease frame and marker module[r1,r2]. The "lung scavenging capillary-like" program homology is a **program-level** match; neither page licenses the other's gate.
- **vs [[endothelial_vein_fabp4_mhc2]]**: human tumour venous MHC-II-high state (`E08-veins-FABP4`) — the lung's MHC-II arm here is a **tissue-level GSVA readout** in healthy mouse, not a venous subset call[r1,r2].
- **vs [[adult_mouse_spleen_endothelial_gata6_nfic]] / [[adult_mouse_liver_endothelial_gata4]]**: those are the scavenging/immunoregulation pair; lung is **immunoregulatory/MHC-II + cAMP**, a different GSVA arm, and does not pair with liver/spleen hierarchically[r1].
- **vs [[endothelial_arterial_venous_general]] / the brain arterial–venous ladder**: the lung cluster carries no published `Gkn3/Hey1`-style end-to-end marker ladder; bed assignment in lung rests on the distinct **venous metabolism** only — see [[endothelial_arteriovenous_pseudotime_axis_adult_mouse]][r1].
- **vs [[endothelial_cell]]**: the pan-endothelial gate (`PECAM1/CDH5/VWF/CLDN5`) is inherited; `Tmem100` + `Foxf1` regulon is the tissue addition[r1].

## Annotation Pitfalls

- **`Tmem100` is not EC-exclusive and not lung-exclusive**: it is expressed in embryonic capillary endothelium and in vascular smooth muscle in some contexts, and orthologues carry the human LUAD organ program (`TMEM100`/`FOXF1`). An unqualified `Tmem100+` gate will pull in non-EC cells; keep `+Pecam1/+Cdh5` and `-Ptprc/-Prox1`[r1,r2].
- **`Foxf1` is a regulon, not a marker**: SCENIC activity (motif enrichment on co-expression modules) can be high while `Foxf1` mRNA is low; do not gate on `Foxf1` transcript. Also `Foxf1` is expressed in lung mesenchyme/endoderm broadly, so its regulon activity here is an *inferred* tissue program, not an EC-specific fact[r1].
- **"Tissue-unique" is panel-relative**: it means "not detected as an EC lead marker in the other 10 tissues of this atlas", not "lung-specific in the body". The only genuinely conserved EC markers across ≥2 tissues in this panel are `Fabp4`, `Aqp7`, `Nkx2-3`[r1].
- **MHC class II on endothelium is an immune-surveillance readout, a GSVA score** — not evidence of antigen presentation function; no functional assay was done, and MHC-II can be induced by dissociation/inflammation in a healthy-animal atlas[r1].
- **cAMP metabolism is a gene-set enrichment**: phosphodiesterase/adenylyl-cyclase family genes, not measured cAMP flux. Pulmonary EC cAMP signalling is a well-known physiological axis, but this is expression-level evidence only[r1].
- **Venous metabolic distinctness is not a marker panel**: the atlas reports a distinct metabolic signature for lung veins without a validated single-gene vein gate; do not invent `Ptgs1`/`Slc38a5`-style venous gates for lung by analogy with liver and brain[r1].
- **No protein validation for any lung marker**: the atlas' four immunostains covered AQP7 (gut), ESM1 (choroid plexus), ISG15 (IFN-EC) and MKI67 (proliferating) — nothing lung-specific[r1].
- **Mouse-only, healthy adult, 11 tissues, dissociation-based**: no bleomycin/lung-injury or tumour lung; lung EC are notoriously shear/oxygen-sensitive and dissociation loss of capillary EC is likely[r1].

## References

- [r1] Kalucka, J., de Rooij, L. P. M. H., Goveia, J., Rohlenova, K., Dumas, S. J., Meta, E., ... & Carmeliet, P. (2020). Single-cell transcriptome atlas of murine endothelial cells. Cell, 180(4), 764-779.e20. 10.1016/j.cell.2020.01.015 | year: 2020 | if: 45.5 | weight: 42.5
- [r2] Li, J., et al. (2024). Pan-cancer integrative analyses dissect the remodeling of endothelial cells in human cancers. National Science Review, nwae231. 10.1093/nsr/nwae231 | year: 2024 | if: 16.3 | weight: 15.3

## Notes

- `cell_type` child of [[endothelial_cell]] (`CL:0000115`); adult mouse **lung tissue cluster** of the Kalucka 2020 atlas — see [[kalucka2020_murine_endothelial_atlas]].
- **Anchor facts**: `Tmem100` tissue-unique lead marker; `Foxf1` regulon (SCENIC); immunoregulatory / MHC class II + cAMP metabolism (GSVA); lung veins carry a distinct metabolic signature[r1].
- **Cross-reference policy**: [[endothelial_capillary_tmem100_scavenging]] (human pan-cancer `E11-capillaries-TMEM100`) is recorded as **related but not identical** — shared token `TMEM100`+lung capillary program, different species/state/panel. The human-retention axis for `TMEM100`/`FOXF1` as an organ program in LUAD tumours lives at [[organ_specific_ec_program_retention]] and corroborates the *organ-program* reading, not the mouse cluster's gate[r1,r2].
- **Where the organ-first principle puts this page**: lung EC sits in the lung tissue cluster before it is an arterial/capillary/venous cell — see [[tissue_dominant_over_vascular_bed_ec_identity]].
- **Open questions**: ① is `Tmem100` marking a capillary subset inside the lung cluster (i.e. an alveolar-capillary state) rather than the whole organ? ② does the MHC-II arm correspond to the human `E08-veins-FABP4` / MHC-II-high venous program? ③ is the cAMP signature a pulmonary-circulation-specific feature (low-pressure, high-flow bed) or a general dissociation stress response?[r1,r2]