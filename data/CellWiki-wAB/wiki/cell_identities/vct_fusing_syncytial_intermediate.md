---
id: vct_fusing_syncytial_intermediate
type: cell_identity
granularity: cell_state
title: Fusing Villous Cytotrophoblast (VCT-fusing) — Syncytial-Fusion Intermediate (GREM2^hi ERVW-1/ERVFRD-1/ERVV-1^hi)
aliases: [VCT-fusing, VCT-fusion, Fusing cytotrophoblast, Syncytial fusion intermediate]
cl_id: CL:0000351
parent: villous_cytotrophoblast_egfr_nrp2_met
confused_with: [villous_cytotrophoblast_egfr_nrp2_met, syncytiotrophoblast, vct_cell_column_cytotrophoblast]
core_signature:
  rna:
    pos: [GREM2, ERVW-1, ERVFRD-1, ERVV-1, GCM1, CDH1]
    lo: [WLS, TNIK, LGR5]
    neg: [HLA-G, NOTCH1, CGB]
  protein:
    pos: [CDH1, GCM1]
    neg: [HLA-G]
---

# Fusing Villous Cytotrophoblast (VCT-fusing)

> Fusion-competent, mononuclear-to-binuclear intermediate on the **villous (syncytial) route**: [[villous_cytotrophoblast_egfr_nrp2_met]] → **VCT-fusing** → [[syncytiotrophoblast]]. Gating: `GREM2^hi ERVW-1/ERVFRD-1/ERVV-1^hi CDH1+ HLA-G−` with **dropping** `WLS`/`TNIK`/`LGR5`[r1].

## Contexts

### Homo sapiens · Placenta (normal first trimester, 5–13 PCW)
- **RNA** (`snRNA-seq`, ME1 placental villi): hi:GREM2[r1], hi:ERVW-1[r1], hi:ERVFRD-1[r1], hi:ERVV-1[r1], +GCM1[r1], +CDH1[r1], +TP63(lo-to-mid)[r1], lo:WLS[r1], lo:TNIK[r1], lo:LGR5[r1], -HLA-G[r1], -NOTCH1[r1], -CGB[r1]
- **Chromatin** (`10x Multiome`, joint RNA+ATAC, MEFISTO): VCT-fusing sits on the **short villous arm** of the trophoblast trajectory, between VCT-p and SCT; accessibility at the `GCM1` and ERV fusogen loci increases while the Wnt-effector (`WLS`/`TNIK`) program closes[r1]
- **Spatial** (`Visium + cell2location`): deconvoluted to **ME1 (placental villi)** only, at the villous surface where fusion occurs; absent from ME2–ME5[r1]
- **Trajectory** (`StOrder`, PAGA + spatial Gaussian process): the transition `VCT-p → VCT-fusing → SCT` is the **syncytial branch**, distinct from the [[foxm1_notch1_axis_vct_to_cell_column_transition]] branch that produces [[vct_cell_column_cytotrophoblast]][r1]

## Distinguishing

- **vs [[villous_cytotrophoblast_egfr_nrp2_met]]**: VCT-p is `GREM2`-low, ERV-fusogen-low, `WLS+ TNIK+ LGR5+`; VCT-fusing flips exactly these three axes (`GREM2^hi`, fusogens^hi, Wnt-effectors low) while retaining `CDH1`[r1].
- **vs [[syncytiotrophoblast]]**: SCT is multinucleated, cell-cycle-extinguished and `+CGB`/`+CSH1`/`+CYP19A1`/`+MFSD2A`; VCT-fusing is still mononuclear/binuclear, `CGB`-low and `CDH1+`, i.e. the **pre-fusion** state rather than the product — scored as a transitional state, not a stable cell type[r1].
- **vs [[vct_cell_column_cytotrophoblast]]**: the column state is `NOTCH1+ ITGB6+ ITGA2+` and drives the invasive branch; VCT-fusing is `NOTCH1`-negative and retains a villous (`ME1`) location[r1].
- **BMP antagonism as the switch**: `GREM2` (a BMP antagonist) is the most specific marker of this state and is the molecular correlate of the exit from the self-renewing VCT pool toward fusion[r1].

## Annotation Pitfalls

- **Fusogen genes are repetitive/ERV-derived**: `ERVW-1` (syncytin-1), `ERVFRD-1` (syncytin-2) and `ERVV-1` are endogenous retroviral envelope genes; short-read multi-mapping and incomplete annotation can suppress their counts — treat low counts as possible technical dropout rather than true negativity[r1].
- **Nuclear capture**: this atlas is **snRNA-seq**-based; `GCM1` and ERV transcripts are nucleus-detectable here, but cytoplasmic fusion readouts require `smFISH`/`IHC` confirmation[r1].
- **Do not over-split**: `VCT-fusing` is a **state** of the VCT identity, not a new lineage; `parent` is set to [[villous_cytotrophoblast_egfr_nrp2_met]][r1].

## References

- [r1] Arutyunyan, A., Roberts, K., Troulé, K., Wong, F. C. K., Pritykin, Y., Hoo, R., ... & Vento-Tormo, R. (2023). Spatial multiomics map of trophoblast development in early pregnancy. Nature, 616(7955), 143-151. 10.1038/s41586-023-05869-0 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **Cell Ontology anchor**: `CL:0000351` (trophoblast); `granularity: cell_state` because it is a transient fusion intermediate.
- **Lineage slot**: child of [[villous_cytotrophoblast_egfr_nrp2_met]] (parent) and the direct precursor of [[syncytiotrophoblast]]; see [[evt_bifurcation_evt2_ievt_eevt_isevt_trajectory]] for the opposite (invasive) branch[r1].
- **Prior naming**: the same population is described in scRNA-seq atlases as "villous cytotrophoblast" without a separate fusion label — reuse this page rather than creating a sibling `syncytin+ VCT` entity[r1].
- **Model benchmark**: PTOs/TSCs can generate SCT-like cells, so this intermediate is *not* the stage that in vitro models fail to reach (that failure is at GC/eEVT) — see [[organoid_tsc_model_benchmark_limits_gc_eevt_absent]][r1].