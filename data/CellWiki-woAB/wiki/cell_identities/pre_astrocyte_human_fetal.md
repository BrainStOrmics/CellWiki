---
id: pre_astrocyte_human_fetal
type: cell_identity
granularity: cell_type
title: Fetal Pre-Astrocyte (TNC+ BCAN+ AQP4+ GJA1+; ~half of glioblasts; diencephalon/midbrain/hindbrain)
aliases: [Pre-astrocyte, Preastrocyte, Astrocyte precursor, Astroblast-like glioblast]
cl_id: CL:0000127
parent: astrocyte
confused_with: [astrocyte, glioblast, pre_opc_early_gliogenic, radial_glia_neurogenic, bergmann_glia_cerebellar_astrocyte]
core_signature:
  rna:
    pos: [TNC, BCAN, AQP4, GJA1, SOX2, HOPX]
    lo: [PDGFRA, DLL3]
---

# Fetal Pre-Astrocyte (TNC+ BCAN+ AQP4+ GJA1+; ~half of glioblasts; diencephalon/midbrain/hindbrain)

> Astrocyte-committed glioblast state of the first-trimester human brain: `+TNC/+BCAN/+AQP4/+GJA1`, comprising roughly **half of all glioblasts** and already region-patterned[r1].

## Contexts

### Homo sapiens · Brain (normal / first trimester, ~6–14 p.c.w.)
- **RNA** (`10x Chromium 3' v2/v3 scRNA`, 26 embryos, 1.67M cells): +TNC[r1], +BCAN[r1], +AQP4[r1], +GJA1[r1], lo:PDGFRA[r1], lo:DLL3[r1]
- **Position in the lineage**: post-mitotic **glioblast** → pre-astrocyte branch, alongside the pre-OPC branch (`EGFR+ DLL3+`, cluster #510) — the two together partition the glioblast compartment[r1].
- **Proportion**: pre-astrocytes are **~half of the glioblast** compartment (the remainder being pre-OPC)[r1].
- **Regional distribution**: recovered in **diencephalon, midbrain, and hindbrain**; the telencephalon contributes little or none within this window[r1]. See [[regional_glial_identity_retention_human_fetal]].
- **Timing**: glioblasts appear from **6 p.c.w.**, timing set by the caudal-to-rostral radial-glia→glioblast switch (**hindbrain ~7.5 → midbrain ~9.5 → forebrain ~10.5 p.c.w.**)[r1]. See [[radial_glia_to_glioblast_switch_timing_cascade]].
- **Temporal program**: pre-astrocytes sit downstream of the late radial-glia/glioblast program (`TNC`, `HOPX`, `FAM107A` + ECM / focal adhesion / axon guidance; 728 late-vs-early DEGs, conserved in mouse)[r1]. See [[radial_glia_late_early_human_fetal_program]].
- **Glioblast heterogeneity is dominated by region, not time** — the same finding that makes pre-astrocytes region-distinguishable[r1].
- **Spatial** (`EEL FISH`, 440 genes; `10x Visium`, 8 sections): cluster-to-domain mapping (BoneFight/FISHscale) was used to place glioblast states on sagittal anatomy[r1]. See [[eel_fish_spatial]].
- **Protein**: not assayed — `AQP4`/`GJA1` are transcript-level calls only in this atlas[r1].

### Homo sapiens · Telencephalon (normal / first trimester)
- **RNA** (`scRNA`): late telencephalic glioblasts show **low `AQP4`**, so the `AQP4+ GJA1+` pre-astrocyte signature is not recovered there; the authors propose telencephalic pre-astrocytes arise **after 14 p.c.w.**, beyond the atlas window[r1].
- **Consequence**: absence of this cluster in cortical samples is a **sampling-window** limitation, not a refutation of a cortical astrocyte lineage[r1].

## Distinguishing

- **vs [[astrocyte]] (mature)**: pre-astrocytes carry the astroglial commitment program (`TNC`, `BCAN`, `AQP4`, `GJA1`) but are fetal glioblasts — full mature astrocyte gating (`AQP4`, `GFAP`, `SLC1A2`, `SLC1A3`, `ALDH1L1`, `SOX9`) belongs to the mature page and is not the discriminator here[r1].
- **vs [[pre_opc_early_gliogenic]]**: the oligodendrocyte branch of the glioblast is `EGFR+ DLL3+` and `PDGFRA`-committed; pre-astrocyte is `AQP4+ GJA1+ TNC+ BCAN+` and `PDGFRA`-low[r1]. See [[cop_committed_oligodendrocyte_precursor_human]] and [[opc_regional_patterning_human_fetal]] for the oligodendrocyte side.
- **vs [[radial_glia_neurogenic]]**: radial glia are `HES1+ SOX2+`, predominantly G1 and region-patterned across the whole neuraxis; glioblast/pre-astrocyte is post-mitotic and is the **gliogenic** output[r1].
- **vs [[bergmann_glia_cerebellar_astrocyte]]**: Bergmann glia is a cerebellar-specialised astroglial type defined in adult/reference taxonomy; it must not be used to re-label a hindbrain pre-astrocyte cluster[r1].

## Annotation Pitfalls

- **Region-restricted recovery is expected, not a dropout**: pre-astrocytes are a diencephalon/midbrain/hindbrain population on this window; a telencephalic sample without them is concordant with the atlas, not a failed annotation[r1].
- **`AQP4`-low telencephalic glioblasts**: do not call them "non-astrocytic" — the authors read `AQP4`-low late telencephalic glioblasts as immature astroglial states whose marker program has not yet turned on, with pre-astrocytes predicted post-14 p.c.w.[r1].
- **The radial-glia→glioblast boundary is explicitly arbitrary** in this atlas; "glioblast" versus "late radial glia" is a continuum cut, so `TNC/HOPX/FAM107A` should be read as a **late program**, not as a discrete type boundary[r1]. See [[radial_glia_late_early_human_fetal_program]].
- **Proportional language is compartment-relative**: "~half of glioblasts" is a within-glioblast fraction, not a fraction of brain cells; glioblasts themselves are 44 clusters present from 6 p.c.w.[r1].
- **Site-specific glioma relevance is a hypothesis**: regional glial programs (H3.1 K27M thalamus/pons; H3.3 G34V/R cortex/striatum) were proposed to map onto regional glial identity — this atlas does not test it[r1].

## References

- [r1] Braun, E., et al. (2023). Comprehensive cell atlas of the first-trimester developing human brain. Science. 10.1126/science.adf1226 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- `cl_id: CL:0000127` is inherited from the astrocyte class term as a **lineage anchor**; the pre-astrocyte is a fetal glioblast state, not a mature astrocyte. `parent: astrocyte`.
- **Developmental status on this window**: pre-astrocyte is the earliest astroglial-committed state recovered in the human brain (from ~6 p.c.w. in hindbrain), appearing immediately after glioblasts — the atlas argues the glioblast state *precedes* astrocyte/oligodendrocyte commitment causally[r1].
- **Cross-species**: the late program (`TNC`/`HOPX`/`FAM107A`, ECM/focal adhesion/axon guidance) is reported conserved between mouse and human[r1].