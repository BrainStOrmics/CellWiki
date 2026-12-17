---
id: haber2017_mouse_small_intestinal_epithelium_atlas
type: context
title: Mouse Small Intestinal Epithelium Single-Cell Atlas (Haber 2017)
species: Mus musculus
tissue: Small intestine
uberon_id: UBERON:0002108
aliases: [Haber 2017 IEC atlas, Mouse small intestinal epithelium survey, Gut epithelium droplet atlas]
conditions: [homeostasis, salmonella_infection, helminth_infection, organoid, fae]
---

# Mouse Small Intestinal Epithelium Single-Cell Atlas (Haber 2017)

> Integrated mouse small-intestinal epithelial (IEC) cell atlas (53,193 single-cell profiles across all arms), integrating droplet 3' scRNA-seq, plate-based full-length SMART-Seq2, smFISH/RNAscope, IFA, FACS, intestinal organoids and two pathogen infection arms. Covers the absorptive, goblet, Paneth, enteroendocrine (EEC), tuft and microfold (M) lineages.

## Spatial Compartments

- **Crypt base**: [[intestinal_stem_cell_lgr5]] (Lgr5-EGFP-high), transit-amplifying progeny, [[intestinal_paneth_cell]] (Lyz1+ crypt-base niche; Paneth-1 ileum-enriched, Paneth-2 duodenum/jejunum-enriched) [r1]
- **Villus / interruption zone**: [[intestinal_enterocyte]] maturation gradient (stem → progenitor → immature → mature enterocyte; proximal duodenum/jejunum vs distal ileum) [r1]
- **Secretory compartment along the crypt–villus axis**: [[intestinal_goblet_cell]], [[intestinal_enteroendocrine_cell]] (with [[intestinal_eec_progenitor_neurog3]] precursors), [[intestinal_tuft_cell]] [r1]
- **Follicle-associated epithelium (FAE) over Peyer's patch**: [[intestinal_microfold_cell]] (RANKL-dependent; 0.38% of FAE; absent from the primary survey) [r1]

## Cell Roster

### homeostasis
- **Absorptive lineage**: [[intestinal_enterocyte]] (7 droplet maturation clusters; proximal duodenum/jejunum vs distal ileum poles, jejunum intermediate) [r1]
- **Stem / progenitor pool**: [[intestinal_stem_cell_lgr5]] (Lgr5-EGFP-high stem; regional identity foreshadowed at ISC level: Gkn3 proximal vs Bex1 distal) [r1]
- **Secretory lineage**: [[intestinal_goblet_cell]] (Klf4+), [[intestinal_paneth_cell]] (Lyz1+ Defa+, Mptx2+ Mptx1+, Klf15+), [[intestinal_tuft_cell]] (chemosensory; >10 enriched GPCRs) [r1]
- **Enteroendocrine compartment (533 EECs, 12 clusters)**: 4 precursors [[intestinal_eec_progenitor_neurog3]] + 8 mature subsets — [[intestinal_eec_sila_ghrl_gcg_cck]], [[intestinal_eec_gip_ffar4_sik]], [[intestinal_enterochromaffin_cell]], [[intestinal_enterochromaffin_reg4]] [r1]
- **Rare / niche-restricted**: [[intestinal_microfold_cell]] (requires RANKL organoid induction or FAE isolation) [r1]

### salmonella_infection
- **Expanded**: [[intestinal_enterocyte]] (mature 13.1% → 21.7%), [[intestinal_paneth_cell]] (1.1% → 2.3%, FDR < 0.01) [r1]
- **Depleted**: transit-amplifying compartment (52.9% → 18.3%) and [[intestinal_stem_cell_lgr5]] (20.7% → 6.4%, FDR < 10^-10), with stem-cell stress modules [r1]
- **Program change**: pan-epithelial Reg3b/Reg3g antimicrobial induction across all IEC types (see [[salmonella_pan_epithelial_reg_antimicrobial_induction]]) [r1]

### helminth_infection
- **Expanded**: [[intestinal_goblet_cell]] (anti-parasitic Retnlb/Wars/Pnlipr2 program), [[intestinal_tuft_cell]] (1.9% → 6.3% day 3 → 8.5% day 10, FDR < 10^-10) [r1]
- **Skewed**: [[intestinal_tuft2_tslp_cd45_hybrid]] rises from 17.2% to 43.0% of tuft cells (FDR < 0.05) [r1]
- **Depleted**: [[intestinal_enterocyte]] relative fraction [r1]

### organoid
- **RANKL-induced M-cell differentiation**: 5,434 organoid epithelial cells with 384 M cells at day 3–6 (see [[fae_follicle_associated_epithelium_isolation]]) [r1]

## Annotation Pitfalls

- **Crypt-enriched dissociation**: post-mitotic mature enterocytes undergo anoikis, so [[intestinal_enterocyte]] mature states are systematically under-represented relative to crypt progenitors [r1].
- **Paneth under-recovery**: [[intestinal_paneth_cell]] is only 3.6% of standard sorts but 13.9% (1,449/10,396) after large-cell-enriched sorting (see [[intestinal_large_cell_enriched_epithelial_sort]]) [r1].
- **Lenient CD45 gate**: the EpCAM+/CD45+ FACS arm used to capture [[intestinal_tuft2_tslp_cd45_hybrid]] pulled in T cells, removed post hoc — a reminder that a `Ptprc+` epithelial read needs an epithelial marker and orthologous validation (see [[tuft2_cd45_positive_nonhematopoietic_state]]) [r1].
- **EEC doublets**: 16 Chga/Chgb+ clusters co-expressing Lyz1/Defa5/Defa22 were removed as Paneth–EEC doublets before the 533-cell EEC analysis; see [[intestinal_eec_hormone_agnostic_taxonomy]] for the resulting hormone-agnostic re-clustering [r1].
- **Detection-power floor**: the negative-binomial sampling model guarantees 99% detection only for cell types above ~0.75% prevalence, so rare states (M cells at 0.38% of FAE, small EEC subsets) require targeted enrichment (see [[negative_binomial_sampling_power_model_iec]]) [r1].
- **Small-n arms**: the regional (duodenum/jejunum/ileum) and infection arms rest on n = 2 mice each; per-mouse frequency tests (Wald) therefore carry wide intervals — treat direction as hypothesis-generating [r1].
- **Regional stems are inferential**: proximal/distal ISC markers (Gkn3 vs Bex1) come from diffusion-map separation, not lineage tracing [r1].
- **Jejunum is an intermediate**: jejunal [[intestinal_enterocyte]] cells mix proximal and distal programs; do not use jejunum as a pure proximal reference [r1].
- **M-cell in vivo signature**: the in vivo FAE cluster is 18 cells with Fisher-combined inference across in vitro/in vivo arms [r1].

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Herbst, R. H., Shekhar, K., Smillie, C., ... & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46

## Notes

- Arm-by-arm dataset architecture: primary droplet survey 7,216 cells (n = 6 mice); regional duodenum/jejunum/ileum 11,665 cells (n = 2, 8,988 used for diffusion maps); EEC 533 cells (553 pre-doublet, n = 8); tuft 166 cells (n = 6) plus 102 CD24a+-sorted full-length tuft cells; organoid 5,434 cells (384 M cells); FAE 4,700 cells (n = 5, 18-cell in vivo M cluster); infection arms control n = 4, *Salmonella* SL1344 48 h n = 2 (1,770 cells), *H. polygyrus* day 3 n = 2 (2,121 cells) / day 10 n = 2 (2,711 cells); SMART-Seq2 validation 1,522 cells (n = 8); large-cell-enriched sort 10,396 cells [r1].
- Reporter mice: Lgr5-EGFP-IRES-CreERT2 (stem/TA gating) and Gfi1b-eGFP knock-in (tuft-2 reporter co-staining) [r1].
- Gut-specific tuft lineage is modeled separately from the airway tuft pages ([[airway_tuft_cell]], [[airway_tuft1_pou2f3_gng13]], [[airway_tuft2_alox5ap_gfi1b_spib]]) — do not transfer airway tuft markers to the intestinal lineage [r1].
- Regional identity appears to be imprinted at the ISC stage and inherited by descendants; this is a prediction of this atlas rather than a lineage-trace result [r1].