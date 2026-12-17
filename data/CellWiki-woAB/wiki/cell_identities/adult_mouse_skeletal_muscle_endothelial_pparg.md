---
id: adult_mouse_skeletal_muscle_endothelial_pparg
type: cell_identity
granularity: cell_type
title: Adult Mouse Skeletal Muscle Endothelial Cell (Pparg regulon; redox homeostasis + membrane transport; lipid uptake)
aliases: [Adult mouse skeletal muscle EC, Skeletal muscle EC (Kalucka 2020), Muscle tissue cluster, EDL EC cluster, Soleus EC cluster, Pparg+ muscle endothelial cell]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_angiogenic_tip_apln_col4a2_cross_tissue, endothelial_interferon_activated_isg15_cross_tissue, endothelial_vein_fabp4_mhc2, endothelial_cell]
core_signature:
  rna:
    pos: [Pecam1, Cdh5, Fabp4, Aqp7]
    neg: [Prox1, Lyve1, Ptprc]
---

# Adult Mouse Skeletal Muscle Endothelial Cell (Pparg regulon)

> The **skeletal muscle tissue cluster** of the Kalucka 2020 adult mouse EC atlas (EDL and soleus): tissue-defining SCENIC regulon **`Pparg`**, with a functional signature of **redox homeostasis + membrane transport + lipid uptake/metabolism** — the signature the atlas attributes to the **oxidative microenvironment** of muscle. The same tissue cluster also contains the cross-tissue **IFN** (EDL5) and **angiogenic** (EDL6/So7) subclusters plus muscle-bed subclusters[r1].

## Contexts

### Mus musculus · Skeletal muscle (normal, adult; EDL and soleus)
- **RNA** (`10x single-tube scRNA-seq`, 11 tissues, >32,000 ECs, 78 subclusters): pan-endothelial gate +Pecam1[r1], +Cdh5[r1], -Ptprc[r1], -Prox1[r1] (lymphatics pooled separately)
- **Tissue marker set**: the muscle cluster carries a **tissue-specific marker set absent from brain and liver** — i.e. no brain (`Pglyrp1`/`Mfsd2a`) or liver (`Gata4`/`Nt5c3`) markers, and none of the three atlas-wide tissue-*unique* markers (`Pglyrp1`/`Lcn2`/`Tmem100`) is assigned to muscle; muscle is defined by the **GSVA arm + regulon**, not by a single unique gene[r1]
- **Conserved ≥2-tissue EC markers**: `Fabp4`, `Aqp7`, `Nkx2-3` are the only EC markers shared across ≥2 tissues in this panel — `Fabp4`/`Aqp7` are lipid-transport genes and are the natural muscle-side shared tokens[r1]
- **Chromatin/regulon** (`SCENIC`, RcisTarget mm9): **Pparg** is the tissue-defining regulon for muscle ECs[r1]
- **GSVA program** (`615 MSigDB vascular gene sets`): **membrane transport**, **redox homeostasis**, **lipid uptake/metabolism** — the oxidative-microenvironment arm[r1]
- **Hierarchical pairing**: muscle ECs (soleus, EDL) cluster **with heart** — the soleus↔EDL↔heart triad echoing the shared oxidative-microenvironment signature (see [[tissue_dominant_over_vascular_bed_ec_identity]])[r1]
- **Sub-states inside the same cluster**: the IFN-activated subcluster **EDL5** (see [[endothelial_interferon_activated_isg15_cross_tissue]]) and the angiogenic/tip-like subcluster **EDL6** (and soleus **So7** / **So6** counterparts) (see [[endothelial_angiogenic_tip_apln_col4a2_cross_tissue]]); muscle-bed subclusters are the remaining members[r1]
- **Metabolic arm** (`1,180 metabolic genes`, same tissue clustering): muscle metabolic genes group with heart in the lipid/redox arm, not with the brain/testis transport arm or the liver/spleen scavenging arm[r1]

## Distinguishing

- **vs [[endothelial_angiogenic_tip_apln_col4a2_cross_tissue]]**: EDL6/So7 are the muscle members of the cross-tissue tip-like pool (`Apln+ Col4a2+ Trp53i11+`); the muscle tissue identity (Pparg + redox/lipid) and the tip-like state are **orthogonal** — a muscle EC can be either[r1].
- **vs [[endothelial_interferon_activated_isg15_cross_tissue]]**: EDL5/So6 are the muscle members of the cross-tissue IFN hub (`Isg15+`, 8 shared ISGs) — again a state overlaid on the muscle cluster, not a muscle identity[r1].
- **vs [[endothelial_vein_fabp4_mhc2]]**: that page is a human pan-cancer tumour venous `FABP4`-high MHC-II state; `Fabp4` is shared as a **gene token** across ≥2 tissues here (mouse healthy muscle), but the human tumour venous state is a different frame — do not transfer the MHC-II venous gate[r1,r2].
- **vs [[adult_mouse_liver_endothelial_gata4]] / [[adult_mouse_lung_endothelial_tmem100_foxf1]]**: different regulon (`Gata4`, `Foxf1`), different GSVA arm; muscle does not pair with them hierarchically (it pairs with heart)[r1].
- **vs [[endothelial_cell]]**: the pan-endothelial gate is inherited; `Pparg` regulon + redox/lipid GSVA arm is the tissue addition[r1].

## Annotation Pitfalls

- **`Pparg` is a regulon, and PPARγ is the adipocyte master TF**: high `Pparg` regulon activity in ECs should not be read as adipogenic transdifferentiation. In a muscle dissociation, adipocytes/adipocyte-lineage stromal cells (and `Fabp4+` stroma) are present and share these genes — the pan-endothelial gate `+Pecam1/+Cdh5` with `-Ptprc/-Prox1` is mandatory[r1].
- **`Fabp4`/`Aqp7` are not EC-specific**: both are classic adipocyte/lipid-handling genes; `Aqp7` is the glycerol channel of adipocytes and is also the marker of the gut capillary state ([[intestinal_capillary_aqp7_cd36_fabp5]]) in this same atlas. `Aqp7+` alone cannot distinguish muscle EC from gut EC or from adipocytes[r1].
- **"Oxidative microenvironment" is an interpretation of a GSVA score**: no oxygen measurement, no fibre-type-resolved sampling (EDL is glycolytic-fast, soleus is oxidative-slow, and they cluster *together* with heart, which the authors read as the redox/lipid axis)[r1].
- **No tissue-unique marker = weaker identity claim**: unlike brain/testis/lung, muscle's cluster identity rests on a *combination* (regulon + GSVA arm). Absence of a muscle-unique marker is a statement about the marker-ranking procedure (rank-product) at this depth, not proof of no unique gene[r1].
- **Subcluster membership is not a gate**: EDL5 (IFN) and EDL6 (angiogenic) are subclusters of the same tissue cluster; a per-cell annotator that trains on the tissue cluster will fold them into "muscle EC". Report the subcluster label if you claim an IFN or tip state[r1].
- **Muscle dissociation is harsh**: skeletal muscle requires enzymatic digestion with high collagenase; myofibre-associated ECs are prone to loss and to ambient myofibre RNA (Actb/Acta1-type ambient) — the atlas pools EDL and soleus and does not report fibre-type-resolved EC proportions[r1].
- **No protein validation, no spatial validation**: the four atlas immunostains (AQP7, ESM1, ISG15, MKI67) do not target muscle markers; bed topography is inferred in silico[r1].
- **Mouse-only, healthy adult, 11 tissues**: no exercise, denervation, ischaemia or regeneration (injured muscle is where a `Pparg`/lipid-uptake EC program would be most testable)[r1].

## References

- [r1] Kalucka, J., de Rooij, L. P. M. H., Goveia, J., Rohlenova, K., Dumas, S. J., Meta, E., ... & Carmeliet, P. (2020). Single-cell transcriptome atlas of murine endothelial cells. Cell, 180(4), 764-779.e20. 10.1016/j.cell.2020.01.015 | year: 2020 | if: 45.5 | weight: 42.5
- [r2] Li, J., et al. (2024). Pan-cancer integrative analyses dissect the remodeling of endothelial cells in human cancers. National Science Review, nwae231. 10.1093/nsr/nwae231 | year: 2024 | if: 16.3 | weight: 15.3

## Notes

- `cell_type` child of [[endothelial_cell]] (`CL:0000115`); adult mouse **skeletal muscle tissue cluster** (EDL + soleus) of the Kalucka 2020 atlas — see [[kalucka2020_murine_endothelial_atlas]].
- **Anchor facts**: `Pparg` regulon (SCENIC); membrane transport + redox homeostasis + lipid uptake (GSVA); tissue-marker set absent from brain/liver; soleus↔EDL↔heart hierarchical pairing; same tissue cluster contains EDL5 (IFN), EDL6/So7 (angiogenic) and muscle-bed subclusters[r1].
- **Cross-reference policy**: [[endothelial_vein_fabp4_mhc2]] and [[endothelial_capillary_tmem100_scavenging]] are **related by shared gene tokens** (`FABP4`, `TMEM100`-family lipid/scavenging logic) but belong to a human tumour compendium — not identical to this healthy-mouse muscle cluster[r1,r2].
- **Where the organ-first principle puts this page**: muscle EC sits in the muscle tissue cluster before it is an arterial/capillary/venous cell — see [[tissue_dominant_over_vascular_bed_ec_identity]].
- **Open questions**: ① do soleus and EDL ECs differ at all (they collapse into one tissue cluster here) — the oxidative-versus-glycolytic fibre axis is not resolved? ② does the `Pparg`/lipid-uptake program mark a capillary bed or is it spread across beds? ³ does it overlap the heart EC fatty-acid program gene-by-gene, or only as a GSVA arm?[r1]