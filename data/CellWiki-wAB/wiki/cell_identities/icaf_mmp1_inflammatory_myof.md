---
id: icaf_mmp1_inflammatory_myof
type: cell_identity
granularity: cell_state
title: MMP1+ Inflammatory-Myofibroblast Hybrid (c19-MMP1)
aliases: [c19-MMP1, c19, MMP1+ fibroblast, MMP1+ iCAF/myCAF hybrid, Inflammatory myofibroblast, iCAF-myoF hybrid]
cl_id: CL:0000057
parent: fibroblast
confused_with: [mycaf_sfrp2_intermediate, fibroblast_cd74_antigen_presenting, mycaf_lrrc15_terminal]
core_signature:
  rna:
    pos: [MMP1, SOD2, CXCL1, CCL11, CD74, ICAM1, ISG15, B2M]
    lo: [CXCL12]
    neg: [EPCAM, PECAM1, PTPRC]
  protein:
    pos: [PDPN, CD82, ICAM1]
    neg: [CD45, CD31]
  chromatin:
    motifs: [ETS2, TGIF1, HIF1A]
---

# MMP1+ Inflammatory-Myofibroblast Hybrid (c19-MMP1)

> Universal **hybrid** fibroblast state co-expressing myofibroblast matrix genes and inflammatory iCAF cytokines/ISGs; core gating in Gao 2024: `MMP1+ SOD2+ CXCL1+ CCL11+ CD74+ ICAM1+ ISG15+` with `HIF1A` regulon activity, FACS-sortable as `EPCAM- CD31- CD45- PDPN+ CD82+`[r1].

## Contexts

### Homo sapiens · Multi-tissue (Tumor / inflamed)
- **RNA** (`10x scRNA`, 517 samples, 11 tissues, 269,899 cells): +MMP1[r1], +SOD2[r1], +CXCL1[r1], +CCL11[r1], +CD74[r1], +ICAM1[r1], +ISG15[r1], +B2M[r1], hi:HIF1A[r1], -EPCAM[r1], -PECAM1[r1], -PTPRC[r1]
- **Chromatin** (`SCENIC regulon`): motif:ETS2[r1], motif:TGIF1[r1], motif:HIF1A[r1] — the c19-specific regulon set that separates it from c04/c11/c16[r1]
- **Protein / Spatial** (`mIHC`, `10x Visium`): locally co-distributed with CD4+FOXP3+ Tregs, LAMP3+ cDC3, LILRA4+ pDC and INHBA+/NLRP3+ macrophages in [[fibroblast_cellular_module_cm7_immunosuppressive]][r1]
- **Cell–cell inference** (`NicheNet`): unique upstream ligands **IFNA1, IFNG, TNF** specifically distinguish c19 from other myofibroblasts; TGFB1 also acts as a generic myofibroblast stimulator[r1]

### Homo sapiens · Colon (IBD) / Skin (tumor)
- **RNA** (`10x scRNA`): *inherits Multi-tissue (Tumor / inflamed)* — enriched in inflammatory bowel disease colon and in skin tumors, i.e. in the inflammation-prone tissues whose progenitor pool funnels through c19[r1]
- **In vitro validation** (`FACS-sorted fibroblast migration assay`): MMP1+ fibroblasts sorted as `EPCAM- CD31- CD45- PDPN+ CD82+` enhance CD4+CD25+ Treg migration; blocking exogenous CCL2 / CXCL16 / ICAM1 attenuates the effect[r1]

### Homo sapiens · Multi-tissue (Immunotherapy non-responder)
- **RNA** (`scRNA signature scoring`): both the c19-MMP1 signature and the [[mycaf_lrrc15_terminal]] signature are enriched in immunotherapy non-responders[r1]

## Distinguishing

- **vs [[mycaf_lrrc15_terminal]]**: c04 is the *terminal* myofibroblast (`+LRRC15, +FAP, +COL10A1, +ADAM12`) with the highest TGFβ/WNT score; c19 instead retains an ISG/cytokine module (`+ISG15, +CXCL1, +CCL11`) and `motif:HIF1A/r1`. Both are myofibroblast-signature–high and share the CM6/CM7 "immune-excluded, worst prognosis" behavior but occupy distinct niches (CM7 vs CM6)[r1].
- **vs [[mycaf_sfrp2_intermediate]]**: c16 is `+SFRP1/SFRP2/SFRP4, +IGF1/IGF2` with NFIA/NFIB/FOXP2 regulons and **IL1B** as its top NicheNet input; c19 is driven by **IFNA1/IFNG/TNF** and lacks the SFRP/IGF module[r1].
- **vs [[fibroblast_cd74_antigen_presenting]]**: both are `+CD74` and both carry the NFKB1-hi inflammatory flavor, but c20 lacks the myofibroblast matrix program, is TLS-associated (CM4) and confers *favorable* prognosis, whereas c19 is myofibroblast-signature–high, CM7-associated and adverse[r1]. Note the paper itself flags c13-HGF vs c20-CD74 nomenclature as inconsistent across figures, so `c19` should always be gated by `+MMP1/+ISG15` rather than by CD74 alone[r1].
- **vs [[fibroblast_cd74_antigen_presenting]] / c07-IL6 / c12-MSLN (inflammatory triad)**: the triad is defined by `motif:NFKB1` while c19 is defined by `ETS2/TGIF1/HIF1A`[r1].

## Annotation Pitfalls

- **History-dependent state, not a lineage.** c19 arises from the progenitor [[fibroblast_col15a1_progenitor]] (c03) **only when IFN and TGFβ act together**; TGFB1 alone drives the progenitor→myofibroblast transition, while CXCL12/IL6/LIF maintain the progenitor state and TNFα/IL1α divert progenitors to conventional iCAF[r1]. A c19 cluster is therefore evidence about the *cytokine milieu*, not about a distinct cell lineage.
- **`MMP1` is not c19-exclusive.** MMP11 marks the terminal c04 myofibroblast while MMP1 is the c19 hallmark; do not collapse the two as "MMP+ myofibroblast"[r1].
- **`CD74` overlap.** c19 and c20 both express CD74; use `+ISG15, +CXCL1, +CCL11, hi:HIF1A` versus `motif:NFKB1` + TLS localization to separate them[r1].
- **Niche evidence is computational.** CM7 composition, the CCL2–CCR4 / CXCL16–CXCR6 / ICAM1–IL2RA-IL2RG recruitment axes and the TGFB1–TGFBR2 / LGALS9–CD44 / IL11–IL6R tolerogenic axes come from NicheNet + Visium co-localization; only the Treg-migration effect has in-vitro validation, and that assay is 2D, small-n and FACS-gating dependent[r1].

## References

- [r1] Gao, Y., et al. (2024). Cross-tissue human fibroblast atlas reveals myofibroblast subtypes with distinct roles in immune modulation. Cancer Cell. 10.1016/j.ccell.2024.08.020 | year: 2024 | if: 48.8 | weight: 47.8

## Notes

- Part of the [[cross_tissue_human_fibroblast_atlas_gao2024]] context (20 FCs resolved by BBKNN across 11 tissues).
- Cluster label `c19-MMP1` is the paper's own cluster name and is kept as an alias per the de-prefixing rule.
- Immunosuppressive niche page: [[fibroblast_cellular_module_cm7_immunosuppressive]].