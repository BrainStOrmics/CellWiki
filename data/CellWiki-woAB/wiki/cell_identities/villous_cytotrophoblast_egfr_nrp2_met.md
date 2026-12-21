---
id: villous_cytotrophoblast_egfr_nrp2_met
type: cell_identity
granularity: cell_type
title: Villous Cytotrophoblast (VCT) — Proliferative Progenitor Expressing EGFR, NRP2, MET
aliases: [VCT, Villous cytotrophoblast, Cytotrophoblast, Proliferative villous trophoblast, VCT-p, VCT-p (proliferative), Villous cytotrophoblast progenitor]
cl_id: CL:0000351
parent: null
confused_with: [syncytiotrophoblast, decidual_extravillous_trophoblast_hlag_pdl1, vct_fusing_syncytial_intermediate, vct_cell_column_cytotrophoblast]
core_signature:
  rna:
    pos: [TP63, EGFR, NRP2, MET, ITGA6, PEG10]
    neg: [HLA-G, CD274, CGB, CSH1]
  protein:
    pos: [EGFR, NRP2, MET]
    neg: [HLA-G]
  chromatin:
    motifs: [TP63, TEAD4]
---

# Villous Cytotrophoblast (VCT)

> Mononuclear, proliferative progenitor layer of the placental villus; the common origin of both the **villous path (VCT → SCT)** and the **invasive path (VCT → EVT)**. Gating: `EGFR+ NRP2+ MET+ TP63+ ITGA6+ HLA-G−` with intact cell-cycle program.

## Contexts

### Human · Placenta (normal first trimester, 6–14 gw)
- **RNA** (`10x Chromium 3′ scRNA`): +EGFR[r1], +NRP2[r1], +MET[r1], +TP63[r1], +ITGA6[r1], +PEG10[r1], -HLA-G[r1], -CD274[r1], -CGB[r1], -CSH1[r1]
- **RNA** (`Smart-seq2`, full-length): confirms `+EGFR/+NRP2/+MET` receptor module and proliferative cell-cycle gene expression; resolves the VCT subtree from both trajectories[r1]
- **RNA** (`trajectory`, whole-transcriptome diffusion): VCT occupies the **branch point** of two divergent differentiation trajectories — villous VCT → [[syncytiotrophoblast]] and invasive VCT → [[decidual_extravillous_trophoblast_hlag_pdl1]][r1]
- **Spatial** (`IHC`): VCT monolayer lies immediately beneath the outer [[syncytiotrophoblast]] layer in first-trimester villi[r1]

### Human · Placenta (normal first trimester) — niche inputs
- **Ligand–receptor** (`CellPhoneDB` predicted): VCT `EGFR` receives **HBEGF** from villous macrophages (Hofbauer cells, [[placental_maternal_macrophage_m3_monocyte_derived]])[r1]
- **Ligand–receptor** (`CellPhoneDB` predicted): VCT `NRP2` and `MET` receive **PGF** and **HGF** respectively from **distinct placental fibroblast subsets** (fetal villous stroma)[r1]

### Homo sapiens · Placenta (normal first trimester, 5–13 PCW)
- **RNA** (`snRNA-seq`, ME1 placental villi): +TP63[r2], +CDH1[r2], +BCAM[r2], +LGR5[r2], +L1TD1[r2], +WLS[r2], +TNIK[r2], +EGFR[r2], +NRP2[r2], +MET[r2], +ITGA6[r2], -HLA-G[r2], -CGB[r2]
- **RNA** (`snRNA-seq`, this paper's label **VCT-p**): the *proliferative* VCT substate carrying the full `TP63+ CDH1+ BCAM+ LGR5+ L1TD1+ WLS+ TNIK+` signature; `TP63`/`ITGA6`/`LGR5` mark the self-renewing pool, `WLS`/`TNIK` mark Wnt-competence[r2]
- **Chromatin** (`10x Multiome`, joint RNA+ATAC, MEFISTO): VCT-p occupies the **cycling latent factor (F2)** of the trophoblast trajectory; motif:TEAD4-driven accessibility co-occurs with motif:TP63 at this early villous anchor point[r2]
- **Spatial** (`Visium + cell2location`, `smFISH`, `IHC`): VCT-p is confined to **ME1 (placental villi)**, immediately beneath the [[syncytiotrophoblast]]; absent from ME2–ME5 (shell/decidua/myometrium/spiral arteries)[r2]
- **Trajectory** (`StOrder`, PAGA + spatial Gaussian process): VCT is the root of **two diverging branches** — toward [[vct_fusing_syncytial_intermediate]] → SCT (syncytial route) and toward [[vct_cell_column_cytotrophoblast]] → [[extravillous_trophoblast_proliferative_evt1]] (invasive route); the VCT→VCT-CCC step is gated by the [[foxm1_notch1_axis_vct_to_cell_column_transition]][r2]
- **Ligand–receptor** (`CellPhoneDB v4`): the VCT `NRP2` receptor pairs with **SEMA3F** in a signalling-competent complex (`SEMA3F`–`NRP2`), consistent with the plexin/neuropilin guidance module reused later on the invasive branch[r2]

## Distinguishing

- **vs [[syncytiotrophoblast]]**: SCT is multinucleated and cell-cycle-extinguished, and expresses `CGB`/`CSH1`; VCT retains `TP63`, `ITGA6` and proliferation, and is the direct precursor rather than the terminus[r1].
- **vs [[decidual_extravillous_trophoblast_hlag_pdl1]]**: the invasive terminus flips to `+HLA-G`, `+CD274` (PD-L1), `+NT5E` (CD73) with `PAPPA`/`PAPPA2`-driven EMT and **extinguished cell-cycle genes** — opposite polarity to the proliferative `EGFR+ NRP2+ MET+` VCT[r1].
- **Branch decision**: allocation between the two trajectories is read out from the trajectory/whole-transcriptome embedding plus proliferation state, **not** from any single receptor gene — `EGFR`, `NRP2`, `MET` mark VCT itself, not its chosen fate[r1].
- **vs [[vct_fusing_syncytial_intermediate]]**: the syncytial intermediate keeps the VCT core but **loses** `WLS`/`TNIK`/`LGR5` and switches on `GREM2` plus the ERV fusogens `ERVW-1`/`ERVFRD-1`/`ERVV-1`; VCT-p is `GREM2`-low and retrovirus-fusogen-low[r2].
- **vs [[vct_cell_column_cytotrophoblast]]**: the cell-column state drops `TP63` (NOTCH1-driven `IRF6`/`TP63` downregulation) and upregulates `NOTCH1`/`ITGB6`/`ITGA2`/`LPCAT1`/`CDH5`; retained `TP63+ WLS+ TNIK+` therefore argues against column exit[r2].
- **Proliferation is not a fate marker**: both VCT-p and the column/EVT-1 states are cycling; use the full `TP63+ CDH1+ BCAM+ LGR5+ L1TD1+` module plus ME1 spatial confinement rather than cell-cycle score alone[r2].

## References

- [r1] Vento-Tormo, R., Efremova, M., Botting, R. A., Turco, M. Y., Vento-Tormo, M., Meyer, K. B., ... & Teichmann, S. A. (2018). Single-cell reconstruction of the early maternal–fetal interface in humans. Nature, 563(7731), 347-353. 10.1038/s41586-018-0698-6 | year: 2018 | if: 50.5 | weight: 46.5
- [r2] Arutyunyan, A., Roberts, K., Troulé, K., Wong, F. C. K., Pritykin, Y., Hoo, R., ... & Vento-Tormo, R. (2023). Spatial multiomics map of trophoblast development in early pregnancy. Nature, 616(7955), 143-151. 10.1038/s41586-023-05869-0 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **Cell Ontology anchor**: `CL:0000351` (trophoblast). `parent` is left `null` in this batch — see the trophoblast lineage note in [[decidual_extravillous_trophoblast_hlag_pdl1]].
- **Origin of the receptor module**: the `EGFR`/`NRP2`/`MET` programs are supported by **inferred ligand–receptor pairings** ([[cellphonedb_ligand_receptor_interaction]]) rather than by functional perturbation; treat the HBEGF/PGF/HGF inputs as predictions pending validation[r1].
- **Maternal–fetal assignment**: villous cells were assigned fetal origin by **SNP demultiplexing** against paired genomic DNA, which is what separates fetal villous stroma/macrophages from infiltrating maternal leukocytes[r1].
- **Placental macrophage identity caveat**: the same paper describes cluster **M3** (`CD14+ S100A9+ CD163+ CD68+ CSF1R+`) as fetal blood-monocyte-derived and incorporated into the villous syncytium, but the allele/lineage attribution of the M3 cluster is not resolved consistently across statements — verify genetic assignment before using it as an `HBEGF` source (see [[placental_maternal_macrophage_m3_monocyte_derived]])[r1].
- **Two VCT nomenclatures, one identity**: `r1` labels the progenitor simply "VCT"; `r2` splits the same population into a proliferative **VCT-p** and a fusion-committed **VCT-fusing** state. This page holds VCT-p; VCT-fusing is a separate `cell_identity` ([[vct_fusing_syncytial_intermediate]])[r2].
- **Child pages on the invasive branch**: [[vct_cell_column_cytotrophoblast]] → [[extravillous_trophoblast_proliferative_evt1]] → [[extravillous_trophoblast_distal_evt2]] → [[interstitial_evt_invasion_front]] / [[endovascular_evt_spiral_artery]]; see [[evt_bifurcation_evt2_ievt_eevt_isevt_trajectory]][r2].
- **Annotation pitfall — nuclear capture**: `r2` profiles **nuclei**, so `TP63`/`CDH1`/`BCAM`/`LGR5`/`L1TD1` are nucleus-quantified and cytoplasmic markers (e.g. `CGB`, `CSH1` in SCT) are under-detected; do not read absent `CGB` as a VCT-only finding[r2].
- **Annotation pitfall — `WLS`/`TNIK`**: Wnt-competence (`WLS`, `TNIK`) is shared with other villous trophoblast states but is specifically *reduced* in VCT-fusing and VCT-CCC; it is therefore a state-transition readout, not a lineage gate[r2].
- **Model benchmark**: primary trophoblast organoids (PTOs) and TSCs both recapitulate a VCT-like compartment and EVT-1/EVT-2/iEVT-like states but do **not** generate GC or eEVT, implying maternal cues are required after the VCT stage (see [[organoid_tsc_model_benchmark_limits_gc_eevt_absent]])[r2].
- **Evidence weight**: `r2` is a snRNA-seq + multiome + Visium atlas; ligand–receptor calls (`SEMA3F`–`NRP2`, `HBEGF`–`EGFR`) are computational predictions, with only selected axes validated by `smFISH`/`IHC`[r2].