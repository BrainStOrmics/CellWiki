---
id: extravillous_trophoblast_proliferative_evt1
type: cell_identity
granularity: cell_state
title: Proliferative Extravillous Trophoblast (EVT-1) — Cell-Column Exit Proliferative State (JAG1/HES4 Notch, GATA6)
aliases: [EVT-1, EVT1, Proliferative EVT, EVT-1 (proliferative)]
cl_id: CL:0000351
parent: vct_cell_column_cytotrophoblast
confused_with: [vct_cell_column_cytotrophoblast, extravillous_trophoblast_distal_evt2, interstitial_evt_invasion_front]
core_signature:
  rna:
    pos: [JAG1, HES4, GATA6, ITGA5, HLA-G]
    lo: [TP63, NOTCH1]
    neg: [LGR5, CSH1]
  protein:
    pos: [HLA-G, ITGA5]
  chromatin:
    motifs: [GATA6, RBPJ]
---

# Proliferative Extravillous Trophoblast (EVT-1)

> Still-cycling extravillous trophoblast that has **just exited the cell column**: the first HLA-G-acquiring state on the invasive branch. Gating: `JAG1+ HES4+ GATA6+ HLA-G+` with residual proliferation and `TP63`-low[r1].

## Contexts

### Homo sapiens · Decidua (normal first trimester, 5–13 PCW)
- **RNA** (`snRNA-seq`, ME2 trophoblast shell / cell columns): +JAG1[r1], +HES4[r1], +GATA6[r1], +ITGA5[r1], +HLA-G[r1], lo:NOTCH1[r1], lo:TP63[r1], -LGR5[r1], -CSH1[r1]
- **RNA** (`snRNA-seq`, cycling score): EVT-1 remains **proliferative** (cell-cycle program retained), unlike the post-mitotic distal EVT-2 and termina[r1]
- **Chromatin** (`10x Multiome`, joint RNA+ATAC, MEFISTO): EVT-1 maps to the **early-invasion latent factor (F4)**; motif:RBPJ (NOTCH effector) accessibility co-occurs with motif:GATA6[r1]
- **Spatial** (`Visium + cell2location`): assigned to **ME2 (trophoblast shell / proximal cell columns)**, immediately distal to [[vct_cell_column_cytotrophoblast]]; only sparse detection in ME3[r1]
- **Trajectory** (`StOrder`): ordered as `[[vct_cell_column_cytotrophoblast]] → EVT-1 → [[extravillous_trophoblast_distal_evt2]]`, i.e. EVT-1 is the **obligate bridge** between the column and the distal bifurcation[r1]

## Distinguishing

- **vs [[vct_cell_column_cytotrophoblast]]**: the column state is `NOTCH1+ ITGB6+ ITGA2+ LPCAT1+ CDH5+` and `HLA-G`-negative; EVT-1 has **switched to `HLA-G+`** and to `JAG1`/`HES4`-driven NOTCH output, with `TP63` further reduced[r1].
- **vs [[extravillous_trophoblast_distal_evt2]]**: EVT-2 has **exited the cell cycle** and turns on `ADAMTS20`/`ITGA1`/`CSF1R`/`PVR`/`CCR1`/`CXCR6`/`PLXND1`; EVT-1 is `ADAMTS20`-low and cycling[r1].
- **vs [[interstitial_evt_invasion_front]]**: the decidual invasion-front state is `PLAC8+ SERPINE1/2+ ASCL2+ GATA3+ NFKBIZ+` and spatially in ME3, not ME2[r1].
- **NOTCH, not Wnt, defines this step**: Wnt-competence (`WLS`/`TNIK`/`LGR5`) is already lost before EVT-1; the dominant signalling readout at the column exit is `JAG1`/`HES4` (see [[foxm1_notch1_axis_vct_to_cell_column_transition]])[r1].

## Annotation Pitfalls

- **EVT-1 vs VCT-CCC are adjacent and both cycling**: cluster boundaries between them are driven by `HLA-G`, `JAG1`, `HES4`, `GATA6` — a `NOTCH1`-only boundary will merge them[r1].
- **`HLA-G` is nuclear-capture-sensitive**: in snRNA-seq the `HLA-G` signal is weak; use `GATA6`/`JAG1` corroboration before calling any trophoblast "EVT"[r1].
- **Do not treat EVT-1 as the invasion terminus**: it is a proliferative transit state; terminal states are [[interstitial_evt_invasion_front]], [[placental_bed_giant_cell_fused_myometrial]] and [[endovascular_evt_spiral_artery]][r1].
- **Bifurcation is downstream**: allocation to interstitial vs endovascular occurs at EVT-2, not at EVT-1 (see [[evt_bifurcation_evt2_ievt_eevt_isevt_trajectory]])[r1].

## References

- [r1] Arutyunyan, A., Roberts, K., Troulé, K., Wong, F. C. K., Pritykin, Y., Hoo, R., ... & Vento-Tormo, R. (2023). Spatial multiomics map of trophoblast development in early pregnancy. Nature, 616(7955), 143-151. 10.1038/s41586-023-05869-0 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **Cell Ontology anchor**: `CL:0000351` (trophoblast); `granularity: cell_state` (proliferative transit state of the EVT path).
- **Lineage slot**: child of [[vct_cell_column_cytotrophoblast]], parent of [[extravillous_trophoblast_distal_evt2]][r1].
- **Nomenclature**: this atlas uses the numbered **EVT-1 / EVT-2** scheme; earlier scRNA-seq atlases call the same cells "proliferative EVT" — reuse this page instead of creating a sibling[r1].
- **Model benchmark**: trophoblast organoids (PTOs) and TSCs do generate EVT-1-like cells, so EVT-1 is *not* the state that in vitro models fail to produce — see [[organoid_tsc_model_benchmark_limits_gc_eevt_absent]][r1].
- **Evidence**: snRNA-seq + multiome with Visium deconvolution; NOTCH assignments are motif-based accessibility plus expression, not functional perturbation[r1].