---
id: syncytiotrophoblast
type: cell_identity
granularity: cell_type
title: Syncytiotrophoblast (SCT) — Multinucleated Nutrient-Exchange Syncytium
aliases: [SCT, Syncytiotrophoblast, Villous syncytiotrophoblast, Placental syncytium]
cl_id: CL:0000525
parent: null
confused_with: [villous_cytotrophoblast_egfr_nrp2_met, decidual_extravillous_trophoblast_hlag_pdl1]
core_signature:
  rna:
    pos: [CGB, CGA, CSH1, PSG1, GCM1, ERVFRD-1]
    neg: [TP63, ITGA6, HLA-G, MKI67]
  protein:
    pos: [hCG-beta, hPL]
    neg: [HLA-G]
  chromatin:
    motifs: [GCM1, TFAP2A]
---

# Syncytiotrophoblast (SCT)

> Multinucleated, cell-cycle-extinguished syncytium forming the outer villous surface of the placenta; **terminus of the villous trajectory** (`VCT` → `SCT`) specialized for nutrient/gas exchange and hormone output.

## Contexts

### Human · Placenta (normal first trimester, 6–14 gw)
- **RNA** (`10x Chromium 3′ scRNA`): +CGB[r1], +CGA[r1], +CSH1[r1], +PSG1[r1], +GCM1[r1], +ERVFRD-1[r1], -TP63[r1], -ITGA6[r1], -HLA-G[r1], -MKI67[r1]
- **RNA** (`trajectory`, whole-transcriptome diffusion): SCT is the **differentiation terminus** of the villous branch originating from [[villous_cytotrophoblast_egfr_nrp2_met]]; the alternative branch yields [[decidual_extravillous_trophoblast_hlag_pdl1]][r1]
- **Morphology** (`Giemsa` / imaging): multinucleated syncytium with no individual cell boundaries; nuclei are pooled from fused cytotrophoblasts[r1]
- **Spatial** (`IHC`): the outermost trophoblast layer of the first-trimester villus, directly bathed by maternal blood in the intervillous space[r1]

### Human · Placenta (normal first trimester) — syncytial incorporation
- **Fetal macrophages**: placental macrophages (cluster M3, `CD14+ S100A9+ CD163+ CD68+ CSF1R+`) are **incorporated into the villous syncytium**, where they participate in clearance and morphogenesis; a source of `HBEGF` acting on VCT `EGFR`[[villous_cytotrophoblast_egfr_nrp2_met]][r1]
- **Maternal-fetal genetics**: attribution of the M3 cluster rests on SNP demultiplexing against paired genomic DNA; the paper's statements on M3 lineage are not internally consistent (fetal monocyte-derived vs maternal monocyte-derived) — see the conflict logged for [[placental_maternal_macrophage_m3_monocyte_derived]][r1]

## Distinguishing

- **vs [[villous_cytotrophoblast_egfr_nrp2_met]]**: VCT is mononuclear, `TP63+ ITGA6+` and proliferative with `EGFR+ NRP2+ MET+`; SCT is multinucleated, `CGB+ CSH1+ PSG1+ GCM1+` and `-MKI67`, i.e. the post-mitotic fusion product[r1].
- **vs [[decidual_extravillous_trophoblast_hlag_pdl1]]**: both are terminally differentiated and cell-cycle-off, but SCT is `HLA-G− CD274−` and hormone-producing, while decidual EVT is `+HLA-G`, `+CD274` (PD-L1), `+NT5E` (CD73) and `PAPPA`/`PAPPA2`-positive with an EMT program[r1].
- **Fusion-dependent identity**: the SCT transcriptional profile is a **population-level** readout of a syncytium, so single-cell deconvolution of "one SCT cell" is not biologically meaningful — nuclei counts, not cell counts, are the appropriate unit[r1].

## References

- [r1] Vento-Tormo, R., Efremova, M., Botting, R. A., Turco, M. Y., Vento-Tormo, M., Meyer, K. B., ... & Teichmann, S. A. (2018). Single-cell reconstruction of the early maternal–fetal interface in humans. Nature, 563(7731), 347-353. 10.1038/s41586-018-0698-6 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **Cell Ontology anchor**: `CL:0000525` (syncytiotrophoblast). `parent` left `null` in this batch — see the trophoblast lineage note in [[decidual_extravillous_trophoblast_hlag_pdl1]].
- **Trajectory, not lineage tracing**: the `VCT → SCT` ordering comes from whole-transcriptome diffusion/pseudotime on transcriptome similarity, which carries no directionality evidence; it is consistent with, but not proof of, the classical fusion model[r1].
- **Assay caveat**: droplet 3′ scRNA-seq of a syncytium mixes transcripts from many nuclei and from incorporated macrophages; `CGB`/`CSH1` are extremely high-abundance transcripts and a common **ambient RNA** source — check ambient correction before calling any neighbouring cluster hormone-positive (see [[scrna_10x_3p]])[r1].