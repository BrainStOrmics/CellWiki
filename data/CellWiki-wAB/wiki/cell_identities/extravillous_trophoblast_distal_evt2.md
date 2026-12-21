---
id: extravillous_trophoblast_distal_evt2
type: cell_identity
granularity: cell_state
title: Distal Extravillous Trophoblast (EVT-2) — Non-Proliferative Invasion Bifurcation Point (ADAMTS20+ ITGA1+ CSF1R+ PVR+ CCR1+ CXCR6+ PLXND1+)
aliases: [EVT-2, EVT2, Distal EVT, Distal extravillous trophoblast]
cl_id: CL:0000351
parent: extravillous_trophoblast_proliferative_evt1
confused_with: [extravillous_trophoblast_proliferative_evt1, interstitial_evt_invasion_front, endovascular_evt_spiral_artery]
core_signature:
  rna:
    pos: [ADAMTS20, ITGA1, CSF1R, PVR, PLXND1, HLA-G]
    lo: [JAG1, HES4]
    neg: [MKI67, TP63]
  protein:
    pos: [HLA-G, ITGA1]
  chromatin:
    motifs: [GATA3]
---

# Distal Extravillous Trophoblast (EVT-2)

> Post-mitotic, distally migrated EVT sitting at the **molecular bifurcation** of the invasive branch: from here cells commit to either the **interstitial** ([[interstitial_evt_invasion_front]] → [[placental_bed_giant_cell_fused_myometrial]]) or the **endovascular** ([[endovascular_evt_spiral_artery]]) trajectory. Gating: `ADAMTS20+ ITGA1+ CSF1R+ PVR+ CCR1+ CXCR6+ PLXND1+ HLA-G+` and **cell-cycle-exit**[r1].

## Contexts

### Homo sapiens · Decidua (normal first trimester, 5–13 PCW)
- **RNA** (`snRNA-seq`, ME3 decidual invasion front): +ADAMTS20[r1], +ITGA1[r1], +CSF1R[r1], +PVR[r1], +CCR1[r1], +CXCR6[r1], +PLXND1[r1], +HLA-G[r1], lo:JAG1[r1], lo:HES4[r1], -MKI67[r1], -TP63[r1]
- **Chromatin** (`10x Multiome`, joint RNA+ATAC, MEFISTO): EVT-2 anchors the **transition between the early-invasion (F4) and late-invasion (F6) latent factors**; accessibility opens at `CSF1R`, `PVR`, `CXCR6` and `PLXND1` loci while proliferation-associated accessibility closes[r1]
- **Spatial** (`Visium + cell2location`): deconvoluted across **ME2/ME3**, peaking at the **decidual invasion front**; the same cluster is detected in the distal anchoring villi[r1]
- **Trajectory** (`StOrder`, PAGA + spatial Gaussian process): EVT-2 is the **last common node** before the iEVT/eEVT split — see [[evt_bifurcation_evt2_ievt_eevt_isevt_trajectory]][r1]
- **Ligand–receptor** (`CellPhoneDB v4`, `smFISH`-validated): EVT-2 `CSF1R` receives **CSF1** from decidual NK cells; `CXCR6` receives **CXCL16** from `CD14+` decidual macrophages; `PLXND1` receives **SEMA4A**; `CCR1` receives **CCL3** (see [[maternal_decidual_myeloid_trophoblast_crosstalk]])[r1]
- **Ligand–receptor** (`CellPhoneDB v4`): EVT-2 `PVR` engages **TIGIT**/**CD96** on dNK cells; `CXCL16`–`CXCR6` engagement was tested functionally and **upregulates motility genes** in EVT[r1]

## Distinguishing

- **vs [[extravillous_trophoblast_proliferative_evt1]]**: EVT-1 is cycling and `JAG1`/`HES4`-high; EVT-2 has **exited the cell cycle** and swapped to the `ADAMTS20`/`ITGA1`/`CSF1R` module[r1].
- **vs [[interstitial_evt_invasion_front]]**: iEVT adds `PLAC8`, `SERPINE1`/`SERPINE2`, `ASCL2`, `GATA3`, `NFKBIZ`, `TGFB1`/`TGFBR1`/`TGFBR2` and downregulates Wnt targets (`AXIN2` low); EVT-2 lacks the `PLAC8`-high/SERPINE program[r1].
- **vs [[endovascular_evt_spiral_artery]]**: eEVT switches on `NCAM1`, `GGT1`, `MMP12`, `FLT4`, `HMGA2`, `PAX8`, `PLAGL1`, `MYCN`, `PBX3` and a `JAG1`/`JAG2`–`NOTCH2`/`NOTCH3`–`HES4` program; EVT-2 is `NCAM1`-negative[r1].
- **`CSF1R` is the cleanest maternal-cue marker**: it distinguishes EVT-2 (and iEVT) from the upstream proliferative states and is the receptor for the smFISH-validated dNK `CSF1` axis[r1].

## Annotation Pitfalls

- **EVT-2 is a *state*, not a location**: the cluster spans ME2 distal villi through ME3; do not annotate by spatial compartment alone[r1].
- **`CSF1R` is a myeloid gene**: ambient RNA or doublets with decidual macrophages can create false `CSF1R+` trophoblast calls — require co-expression of `HLA-G` and absence of `CD14`/`CD163`/`PTPRC`[r1].
- **`PLXND1`/`CXCR6` are shared with immune cells**: verify with `smFISH` rather than relying on snRNA-seq cluster averages[r1].
- **Bifurcation is not a branch probability**: the atlas supports spatial proximity plus `NCAM1` `smFISH`/`IHC` for the endovascular arm; the iEVT arm is supported by trajectory ordering — treat the split as a model, not a measured fate map[r1].
- **`ADAMTS20` is lowly expressed**: it is a specific but sparse marker; absence of detection does not exclude EVT-2[r1].

## References

- [r1] Arutyunyan, A., Roberts, K., Troulé, K., Wong, F. C. K., Pritykin, Y., Hoo, R., ... & Vento-Tormo, R. (2023). Spatial multiomics map of trophoblast development in early pregnancy. Nature, 616(7955), 143-151. 10.1038/s41586-023-05869-0 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **Cell Ontology anchor**: `CL:0000351` (trophoblast); `granularity: cell_state` (non-proliferative bifurcation state).
- **Lineage slot**: child of [[extravillous_trophoblast_proliferative_evt1]]; parent of [[interstitial_evt_invasion_front]] and [[endovascular_evt_spiral_artery]][r1].
- **Nomenclature**: corresponds to "distal EVT" in earlier atlases; reuse this page rather than creating a sibling `distal EVT` entity[r1].
- **Model benchmark**: PTOs generate an expanded **EVT-2-early**-like population while TSCs produce an immature iEVT-like state; both fail to complete the eEVT arm — see [[organoid_tsc_model_benchmark_limits_gc_eevt_absent]][r1].
- **Evidence weight**: ligand–receptor claims from `CellPhoneDB v4` are computational; only `CSF1`–`CSF1R` and `CXCL16`–`CXCR6` received spatial/functional validation, and the CXCL16 assay was in vitro[r1].