---
id: decidual_nk_cell_dnk1_kir_lilrb1
type: cell_identity
granularity: cell_state
title: Decidual NK Cell dNK1 — CD39 (ENTPD1)+ CYP26A1+ B4GALNT1+ LILRB1+, KIR-Highest
aliases: [dNK1, Decidual NK 1, KIR-hi dNK, LILRB1+ dNK, dNK1 (Vento-Tormo 2018)]
cl_id: CL:0000623
parent: nk_cell
confused_with: [decidual_nk_cell_dnk2_anxa1_xcl1, decidual_nk_cell_dnk3_cd160_klrb1_ccl5]
core_signature:
  rna:
    pos: [ENTPD1, CYP26A1, B4GALNT1, LILRB1, KIR2DL1, ITGA1, CD9, CSF1, SPINK2]
    neg: [CD3D, CD3E, TRAC, ITGAE]
  protein:
    pos: [CD49a, CD39, KIR2DL1]
    neg: [CD3]
  chromatin:
    motifs: [TBX21, EOMES]
---

# Decidual NK Cell dNK1

> First-trimester decidual NK subset gated by `CD39 (ENTPD1)+ CYP26A1+ B4GALNT1+ LILRB1+` with the **highest KIR repertoire**, a **glycolytic-primed** metabolism and the **highest granule protein content**; the predicted principal EVT-interacting subset.

## Contexts

### Human · Decidua (normal first trimester, 6–14 gw)
- **RNA** (`10x Chromium 3′ scRNA`): +ENTPD1(CD39)[r1], +CYP26A1[r1], +B4GALNT1[r1], +LILRB1[r1], hi:KIR2DL1[r1], hi:KIR2DL2[r1], hi:KIR2DL3[r1], hi:KIR2DS1[r1], hi:KIR2DS4[r1], +ITGA1(CD49a)[r1], +CD9[r1], +KLRC1(NKG2A)[r1], +KLRC2(NKG2C)[r1], +KLRC3(NKG2E)[r1], hi:CSF1[r1], hi:SPINK2[r1], -CD3D[r1], -CD3E[r1], -TRAC[r1]
- **RNA** (`Smart-seq2`, full-length + **KIRid** allele-aware mapping): required to quantify the hyper-polymorphic, highly homologous KIR loci — `KIR2DL1/2DL2/2DL3/2DS1/2DS4` are **highest in dNK1**[r1]
- **Protein** (`flow cytometry`, 6 deciduas): `CD49a` co-stained with `CD39`/`ITGB2`/`CD103`/`KIR2DL1`; **KIR2DL1 enrichment in dNK1 verified**; granule protein content higher in `KIR+` than `KIR−` dNK[r1]
- **Morphology** (`Giemsa`): most cytoplasmic granules among the three dNK subsets[r1]
- **Spatial** (`multiplexed smFISH`/`IHC` on decidua basalis): `KIR2DL1+` dNK1 in **physical contact with `HLA-G+` [[decidual_extravillous_trophoblast_hlag_pdl1]]**[r1]

### Human · Decidua (normal first trimester) — functional program
- **Metabolism**: highest expression of **glycolytic enzymes** among dNK subsets (metabolic priming)[r1]
- **Cytotoxic granule module**: highest `PRF1`, `GNLY`, `GZMA`, `GZMB`[r1]
- **Ligand output**: `CSF1` → `CSF1R` on [[decidual_extravillous_trophoblast_hlag_pdl1]] and macrophages; `SPINK2` high[r1]
- **Adenosine axis**: `ENTPD1` (CD39) on dNK1 plus `NT5E` (CD73) on EVT and on maternal gland epithelium generate adenosine acting on `ADORA3` on macrophages — see [[dnk_cd39_cd73_adenosine_atp_axis]][r1]
- **HLA-G sensing**: `LILRB1` is the high-affinity HLA-G receptor and is **dNK1-restricted** among the three subsets[r1]
- **In vivo cytokine absence**: **no substantial `VEGFA` or `IFNG`** expression in dNK — contradicting IL-2/IL-15-cultured dNK literature[r1]

### Human · Decidua (clinical association)
- **Lower proportions of `LILRB1+` dNK** associate with **lower birth weight and pre-eclampsia**, supporting a "dNK1 priming" model in which first-pregnancy priming of this subset is required for normal placentation[r1]

## Distinguishing

- **vs [[decidual_nk_cell_dnk2_anxa1_xcl1]]**: dNK2 is `ANXA1+ ITGB2+ XCL1-hi` and lacks the dNK1-only `LILRB1`; dNK1 is `ENTPD1+ CYP26A1+ B4GALNT1+`[r1].
- **vs [[decidual_nk_cell_dnk3_cd160_klrb1_ccl5]]**: dNK3 is `CD160+ KLRB1+ ITGAE(CD103)+` with `IL7R(CD127)−` and `XCL1`/`CCL5` high; dNK1 lacks this combination[r1].
- **Shared residency markers**: all three dNK subsets co-express `ITGA1` (CD49a) and `CD9`, so these two genes are **not** subset discriminators — they are only usable as a dNK-vs-conventional-NK gate[r1].
- **Receptor asymmetry**: `NKG2C` (KLRC2), `NKG2E` (KLRC3) and `NKG2A` (KLRC1) are expressed by **dNK1 and dNK2 but not dNK3**; do not use HLA-E receptor positivity to separate dNK1 from dNK2[r1].
- **vs conventional NK** ([[nk_cell]]): dNK carry `+ITGA1(CD49a)`, `+CD9`, `+LILRB1` and a decidual-specific KIR repertoire while retaining `-CD3D/-CD3E/-TRAC`[r1].

## References

- [r1] Vento-Tormo, R., Efremova, M., Botting, R. A., Turco, M. Y., Vento-Tormo, M., Meyer, K. B., ... & Teichmann, S. A. (2018). Single-cell reconstruction of the early maternal–fetal interface in humans. Nature, 563(7731), 347-353. 10.1038/s41586-018-0698-6 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **Cell Ontology anchor**: `CL:0000623` (NK cell, shared with the other two dNK subsets); subclassified as a `cell_state` inheriting `parent: nk_cell`.
- **Abundance**: dNK constitute **~70% of first-trimester decidual immune cells**, dominating the decidual leukocyte compartment[r1].
- **KIR quantification caveat**: KIR transcripts cannot be robustly quantified without the donor-specific **KIRid** allele reference; typical short-read/droplet pipelines collapse `KIR2DL1/2DL2/2DL3` — the "highest KIR repertoire" claim is a **Smart-seq2 + KIRid** result[r1].
- **EVT-interaction claims are predictions**: the "principal EVT-interacting subset" status comes from [[cellphonedb_ligand_receptor_interaction]] label-shuffled permutation testing, not from functional assays; only the `KIR2DL1+` dNK1–`HLA-G+` EVT apposition is direct in situ evidence[r1].
- **Culture artefact warning**: in vitro dNK studies using IL-2/IL-15 report `VEGFA`/`IFNG` production that this in vivo dataset does not reproduce — do not use cultured-dNK cytokine profiles as dNK1 annotation features[r1].