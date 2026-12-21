---
id: interstitial_evt_invasion_front
type: cell_identity
granularity: cell_state
title: Interstitial Extravillous Trophoblast (iEVT) — Decidual Invasion-Front State (PLAC8+ SERPINE1/2+ ASCL2+ GATA3+ NFKBIZ+ TGFB1/TGFBR1/2^hi; Wnt-inhibited AXIN2 low)
aliases: [iEVT, Interstitial EVT, Interstitial extravillous trophoblast, Decidual invasion-front EVT, ME3 iEVT]
cl_id: CL:0000351
parent: extravillous_trophoblast_distal_evt2
confused_with: [extravillous_trophoblast_distal_evt2, endovascular_evt_spiral_artery, placental_bed_giant_cell_fused_myometrial]
core_signature:
  rna:
    pos: [PLAC8, SERPINE1, SERPINE2, ASCL2, GATA3, NFKBIZ, TGFB1, HLA-G]
    lo: [AXIN2, JAG1]
    neg: [NCAM1, MKI67]
  protein:
    pos: [HLA-G, SERPINE1]
  chromatin:
    motifs: [GATA3, GRHL1, ELK3]
---

# Interstitial Extravillous Trophoblast (iEVT)

> The **decidual invasion-front** state of the interstitial trajectory — the cells that migrate through the decidual stroma toward the myometrium. Gating: `PLAC8+ SERPINE1/2+ ASCL2+ GATA3+ NFKBIZ+ TGFB1/TGFBR1/TGFBR2^hi HLA-G+` with **Wnt output off** (`AXIN2` low)[r1].

## Contexts

### Homo sapiens · Decidua (normal first trimester, 6–13 PCW)
- **RNA** (`snRNA-seq`, ME3 decidual invasion front): +PLAC8[r1], +SERPINE1[r1], +SERPINE2[r1], +ASCL2[r1], +GATA3[r1], +NFKBIZ[r1], +TGFB1[r1], +TGFBR1[r1], +TGFBR2[r1], +HLA-G[r1], lo:AXIN2[r1], lo:JAG1[r1], -NCAM1[r1], -MKI67[r1]
- **Chromatin** (`10x Multiome`, joint RNA+ATAC, MEFISTO): iEVT dominates the **late-invasion latent factor (F6)**; `ELK3`-driven accessibility at `GATA3`/`GRHL1`/`NFKBIZ` loci defines the invasion-front program[r1]
- **Spatial** (`Visium + cell2location`): deconvoluted to **ME3** (decidua) and extending toward **ME4** (decidual–myometrial border); absent from ME1 villi and ME5 arterial plugs[r1]
- **Trajectory** (`StOrder`): iEVT is the terminal state of the **interstitial arm** `EVT-2 → iEVT → [[placental_bed_giant_cell_fused_myometrial]]` — see [[evt_bifurcation_evt2_ievt_eevt_isevt_trajectory]][r1]
- **Ligand–receptor** (`CellPhoneDB v4`, partial `smFISH`): iEVT `PLXND1` receives **SEMA4A** from decidual macrophages `dM1`/`dM2`; iEVT `CXCR6` receives **CXCL16** from `CD14+` macrophages; iEVT `CCR1` receives **CCL3** — see [[maternal_decidual_myeloid_trophoblast_crosstalk]][r1]
- **Ligand–receptor** (`CellPhoneDB v4`): iEVT **`EFNB1`** signals to perivascular `EPHB6` on [[decidual_perivascular_pv1_steap4_ephb6]] and to myometrial `EPHB1`/`EPHB4`; iEVT **`PTPRS`/`NTN4`** signal to perivascular `NTRK2`/`NTRK3` — see [[spiral_artery_remodeling_crosstalk_axes]][r1]

## Distinguishing

- **vs [[extravillous_trophoblast_distal_evt2]]**: EVT-2 is `ADAMTS20`/`CSF1R`/`PVR`-high and lacks the `PLAC8`/SERPINE/`ASCL2` program; iEVT is the post-bifurcation interstitial derivative[r1].
- **vs [[endovascular_evt_spiral_artery]]**: eEVT is `NCAM1+ GGT1+ MMP12+ FLT4+ HMGA2+ PAX8+` and **TGFβ-attenuated**, whereas iEVT is `TGFB1`/`TGFBR1`/`TGFBR2`-high and `NCAM1`-negative — a direct polarity flip on the TGFβ axis[r1].
- **vs [[placental_bed_giant_cell_fused_myometrial]]**: GCs are multinucleated, `PRG2+ AOC1+ PAPPA+ JAM2+ SEMA4C+ RAC1+`, have a type I IFN program (`IFI27^hi`, `IFNAR1`/`IFNAR2`), and **downregulate `CXCR6`/`CSF1R`** relative to iEVT[r1].
- **Wnt/TGFβ seesaw**: iEVT is the state where canonical Wnt output falls (`AXIN2` low) while TGFβ signalling rises — the mirror image of the `WLS`/`TNIK`-competent VCT[r1].

## Annotation Pitfalls

- **`SERPINE1`/`SERPINE2` are not iEVT-specific**: they are expressed by decidual stromal cells and endothelium; require `HLA-G` co-expression and absence of `PTPRC`/`PECAM1`/`COL1A1`[r1].
- **`GATA3` is broader than iEVT**: it is also used by eEVT/GC; combine with `PLAC8`/`SERPINE` for the interstitial call[r1].
- **`TGFB1` may be maternal ambient**: TGFβ ligands are abundant in decidua; snRNA-seq reads cannot assign ligand origin reliably — treat iEVT `TGFB1` as suggestive and rely on `TGFBR1`/`TGFBR2` (receptor side) for the autocrine claim[r1].
- **Nuclear capture**: `PLAC8` and `SERPINE1` are cytoplasmic-biased transcripts and are under-detected in snRNA-seq; `smFISH` is preferred for spatial assignment[r1].
- **Don't conflate with [[decidual_extravillous_trophoblast_hlag_pdl1]]**: that page holds the earlier `HLA-G+ CD274(PD-L1)+ NT5E(CD73)+ PAPPA/PAPPA2+` interstitial description from scRNA-seq; the current atlas adds the `PLAC8`/`ASCL2`/`NFKBIZ` invasion-front refinement — keep both, they are not contradictory, only differently resolved[r1].

## References

- [r1] Arutyunyan, A., Roberts, K., Troulé, K., Wong, F. C. K., Pritykin, Y., Hoo, R., ... & Vento-Tormo, R. (2023). Spatial multiomics map of trophoblast development in early pregnancy. Nature, 616(7955), 143-151. 10.1038/s41586-023-05869-0 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **Cell Ontology anchor**: `CL:0000351` (trophoblast); `granularity: cell_state` (spatially defined invasion-front state).
- **Lineage slot**: child of [[extravillous_trophoblast_distal_evt2]], parent of [[placental_bed_giant_cell_fused_myometrial]][r1].
- **Anti-inflammatory framing**: the `ELK3`–`GATA3`/`GRHL1`/`NFKBIZ` module is described as an **anti-inflammatory / tissue-remodelling** program at the decidual interface, distinguishing iEVT from the NOTCH-high arterial program of eEVT[r1].
- **Model benchmark**: PTOs and TSCs yield only an **immature iEVT-early**-like state; the terminal iEVT/GC steps are not reached in vitro — see [[organoid_tsc_model_benchmark_limits_gc_eevt_absent]][r1].
- **Evidence weight**: spatial assignment by deconvolution (cell2location) plus targeted `smFISH`; ligand–receptor axes are computational unless noted, and no iEVT-specific perturbation was performed[r1].