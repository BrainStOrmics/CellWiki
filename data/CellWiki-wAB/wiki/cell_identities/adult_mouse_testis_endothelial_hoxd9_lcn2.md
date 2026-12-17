---
id: adult_mouse_testis_endothelial_hoxd9_lcn2
type: cell_identity
granularity: cell_type
title: Adult Mouse Testis Endothelial Cell (Lcn2-unique; Hoxd9 regulon; blood-testis barrier transmembrane-transport signature)
aliases: [Adult mouse testis EC, Testis EC (Kalucka 2020), Testis tissue cluster, Hoxd9+ testis endothelial cell, Lcn2+ testis endothelial cell]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [brain_endothelial_adult_mouse_pglyrp1_foxq1, endothelial_arteriovenous_pseudotime_axis_adult_mouse, endothelial_angiogenic_tip_apln_col4a2_cross_tissue, endothelial_cell]
core_signature:
  rna:
    pos: [Pecam1, Cdh5, Lcn2]
    neg: [Prox1, Lyve1, Ptprc]
---

# Adult Mouse Testis Endothelial Cell (Lcn2-unique; Hoxd9 regulon)

> The **testis tissue cluster** of the Kalucka 2020 adult mouse EC atlas: tissue-*unique* lead marker **`Lcn2`**, tissue-defining SCENIC regulon **`Hoxd9`**, and a **transmembrane-transport** functional signature shared with brain — the blood–testis barrier program that makes brain and testis the two blood–tissue-barrier EC pair in the atlas[r1].

## Contexts

### Mus musculus · Testis (normal, adult; all beds)
- **RNA** (`10x single-tube scRNA-seq`, 11 tissues, >32,000 ECs, 78 subclusters): pan-endothelial gate +Pecam1[r1], +Cdh5[r1], -Ptprc[r1], -Prox1[r1] (lymphatics pooled separately)
- **Tissue-unique lead marker**: **Lcn2** — one of only **three** tissue-*unique* EC markers in the atlas (with `Pglyrp1` for brain and `Tmem100` for lung)[r1]
- **Chromatin/regulon** (`SCENIC`, RcisTarget mm9): **Hoxd9** is the tissue-defining regulon for testis ECs[r1]
- **GSVA program** (`615 MSigDB vascular gene sets`): **transmembrane transport** — the blood–tissue-barrier arm; the barrier transporters named atlas-wide are glucose (`Slc2a1`), amino acid (`Slc3a2`, `Slc7a5`) and fatty acid (`Bsg`)[r1]
- **Hierarchical pairing**: testis ECs cluster **with brain ECs** — the brain↔testis pair is one of four organ pairings defining the atlas' tissue-first architecture (see [[tissue_dominant_over_vascular_bed_ec_identity]])[r1]
- **Angiogenic pool**: a testis subcluster **T6** belongs to the cross-tissue angiogenic/tip-like pool (`Apln+ Col4a2+ Trp53i11+`; 2.1–11.1% across heart, muscle, kidney, testis) — see [[endothelial_angiogenic_tip_apln_col4a2_cross_tissue]][r1]
- **Metabolic arm** (`1,180 metabolic genes`, same tissue clustering): testis metabolic genes fall into the brain-side barrier/transport arm rather than the liver/spleen scavenging arm[r1]

## Distinguishing

- **vs [[brain_endothelial_adult_mouse_pglyrp1_foxq1]]**: the paired barrier partner — brain uses `Pglyrp1` as unique marker and `Foxq1` as regulon and adds a rich bed-resolved ladder (`Gkn3`/`Hey1` arterial, `Mfsd2a`/`Rgcc` capillary, `Slc38a5` vein, `Lcn2` large vein); testis uses `Lcn2` as its unique marker and `Hoxd9` as regulon, with **no equivalent bed ladder reported**[r1].
- **Note the shared token**: `Lcn2` is both the **testis tissue-unique marker** and the **brain large-vein marker** — the same gene in two different roles inside one atlas; the identity call must carry tissue + role, never the gene alone[r1].
- **vs [[endothelial_angiogenic_tip_apln_col4a2_cross_tissue]]**: T6 is a *subcluster inside* the testis tissue cluster; testis identity (Hoxd9/Lcn2/transport) and tip-like state (Apln/Col4a2/Trp53i11) are orthogonal axes[r1].
- **vs [[endothelial_arteriovenous_pseudotime_axis_adult_mouse]]**: the bed axis (artery → capillary → vein) is inferred in silico with `Vwf`/`Vcam1` at the trajectory poles; the testis is not the tissue used to build the published marker ladder (brain is)[r1].
- **vs [[endothelial_cell]]**: the pan-endothelial gate is inherited; `Lcn2` + `Hoxd9` regulon + transport GSVA arm is the tissue addition[r1].

## Annotation Pitfalls

- **`Lcn2` (lipocalin-2 / NGAL) is not EC-exclusive — it is an inflammation/acute-phase gene**: it is strongly induced in epithelia, myeloid cells and stroma under stress, injury and infection. In a testis dissociation a `Lcn2+` cell is more likely an inflammatory/immune cell than an endothelial cell unless the pan-endothelial gate (`+Pecam1/+Cdh5`, `-Ptprc`) is applied[r1].
- **`Lcn2` is a *tissue-unique* cell-state label here, not a lineage marker**: the atlas' own use is "which EC lead marker is unique to one tissue"; a healthy-adult-only dataset cannot distinguish a constitutive testis EC program from low-grade inflammatory tone in the testis[r1].
- **`Hoxd9` is a regulon (SCENIC motif activity), not a transcript gate**: Hox genes are also expressed in the testis' other compartments (germ cells, somatic cells); the regulon inference is on EC-only input cells but the TF is not EC-specific biology[r1].
- **Testis EC and the blood–testis barrier are not the same barrier**: the classic blood–testis barrier is formed by **Sertoli cell** tight junctions, not by EC junctions; the EC arm here is a *transmembrane-transport* signature analogous to the BBB, and the atlas makes a **program-level** (GSVA) comparison only — do not claim ECs form the testis barrier[r1].
- **Barrier transporters are generic**: `Slc2a1` (GLUT1) is hypoxia-inducible everywhere, `Slc3a2`/`Slc7a5` are near-ubiquitous; the discriminating unit is the multi-gene transporter panel + the pairing with brain, not any single transporter[r1].
- **Pairing is cluster-level, not a cross-species claim**: brain↔testis grouping comes from hierarchical clustering of 78 subcluster profiles within this mouse atlas; no human testis EC dataset was compared[r1].
- **No protein validation and no spatial validation**: the atlas' four immunostains (AQP7, ESM1, ISG15, MKI67) do not cover testis; bed topography is inferred in silico[r1].
- **Mouse-only, healthy adult, 11 tissues**: no germ-cell-depleted, irradiated or aged testis; hormonal state (the testis is androgen-dependent) was not modelled[r1].

## References

- [r1] Kalucka, J., de Rooij, L. P. M. H., Goveia, J., Rohlenova, K., Dumas, S. J., Meta, E., ... & Carmeliet, P. (2020). Single-cell transcriptome atlas of murine endothelial cells. Cell, 180(4), 764-779.e20. 10.1016/j.cell.2020.01.015 | year: 2020 | if: 45.5 | weight: 42.5

## Notes

- `cell_type` child of [[endothelial_cell]] (`CL:0000115`); adult mouse **testis tissue cluster** of the Kalucka 2020 atlas — see [[kalucka2020_murine_endothelial_atlas]].
- **Anchor facts**: `Lcn2` tissue-unique lead marker (also the brain large-vein marker); `Hoxd9` regulon (SCENIC); transmembrane-transport / blood–tissue-barrier GSVA arm; pairs hierarchically with **brain**; T6 = testis member of the cross-tissue angiogenic pool[r1].
- **Barrier-pair framing**: brain↔testis is the atlas' transport-arm pair, mirroring liver↔spleen (scavenging/immunoregulation) and soleus/EDL↔heart (redox/lipid) — see [[tissue_dominant_over_vascular_bed_ec_identity]].
- **Open questions**: ① does the testis EC transport program overlap the brain BBB transporter panel (`Slc2a1`/`Slc3a2`/`Slc7a5`/`Bsg`) gene-by-gene, or only at the gene-set level? ② is `Lcn2` constitutive in testis ECs or an inflammatory-state artefact of dissociation? ③ does `Hoxd9` regulon activity mark a specific bed (interstitial vs peritubular) inside the testis?[r1]