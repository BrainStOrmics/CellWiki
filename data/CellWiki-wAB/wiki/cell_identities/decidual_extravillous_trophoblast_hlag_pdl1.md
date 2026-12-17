---
id: decidual_extravillous_trophoblast_hlag_pdl1
type: cell_identity
granularity: cell_type
title: Decidual Extravillous Trophoblast (dEVT) — HLA-G-high, Cell-Cycle-Off, PD-L1+ CD73+
aliases: [dEVT, Decidual EVT, Extravillous trophoblast, EVT, Invasive trophoblast]
cl_id: null
parent: t_cell
confused_with: [villous_cytotrophoblast_egfr_nrp2_met, syncytiotrophoblast]
core_signature:
  rna:
    pos: [HLA-G, PAPPA, PAPPA2, CD274, NT5E, ACKR2, HLA-E]
    neg: [HLA-A, HLA-B, MKI67, TP63, ITGA6]
  protein:
    pos: [HLA-G, PD-L1, CD73]
    neg: [HLA-A, HLA-B]
  chromatin:
    motifs: [TFAP2A, ASCL2]
---

# Decidual Extravillous Trophoblast (dEVT)

> Fetal-origin invasive trophoblast at the **terminus of the invasive trajectory** (`VCT` → `EVT` → decidual EVT). Gating: `HLA-G-hi`, cell-cycle genes **extinguished**, `PAPPA`/`PAPPA2`-driven EMT program, `CD274` (PD-L1) high and `NT5E` (CD73) high.

## Contexts

### Human · Decidua (normal first trimester, 6–14 gw)
- **RNA** (`10x Chromium 3′ scRNA`): hi:HLA-G[r1], +PAPPA[r1], +PAPPA2[r1], +CD274[r1], +NT5E[r1], +ACKR2[r1], +HLA-E[r1], +HLA-C[r1], -HLA-A[r1], -HLA-B[r1], -TP63[r1], -ITGA6[r1], -MKI67[r1]
- **RNA** (`Smart-seq2`, full-length): confirms the non-classical HLA configuration and the EMT/matrix-remodelling program at the trajectory terminus[r1]
- **Protein** (`IHC`): **PD-L1 (CD274)** confirmed in situ in **decidua basalis**[r1]
- **Genetic origin** (`SNP demultiplexing`): fetal — assigned against paired maternal/fetal genomic DNA, distinguishing decidual EVT from the surrounding maternal leukocytes and stroma[r1]
- **Trajectory** (whole-transcriptome diffusion): decidual EVT sits at the terminus of the invasive branch from [[villous_cytotrophoblast_egfr_nrp2_met]], cell-cycle genes extinguished relative to the progenitor[r1]

### Human · Decidua (normal first trimester) — receptor module engaging the maternal niche
- **RNA** (`10x`/`Smart-seq2`): +ACKR2[r1] (decoy receptor scavenging inflammatory CC chemokines), +CXCR6[r1] (ligand `CXCL16` from maternal macrophages), +TGFB1[r1] and its receptor, +CCR1[r1] (ligand `CCL5` from [[decidual_nk_cell_dnk3_cd160_klrb1_ccl5]]), +CSF1R[r1] (ligand `CSF1` from [[decidual_nk_cell_dnk1_kir_lilrb1]]), +PVR[r1] (ligand `TIGIT`), +CLEC2D[r1] (ligand `KLRB1`)[r1]
- **Ligand–receptor** (`CellPhoneDB` predicted): EVT `XCR1` receives `XCL1` from [[decidual_nk_cell_dnk2_anxa1_xcl1]] / [[decidual_nk_cell_dnk3_cd160_klrb1_ccl5]]; EVT `CCR1` receives `CCL5` from dNK3 (proposed to regulate depth of invasion)[r1]
- **Ligand–receptor** (`CellPhoneDB` predicted): EVT `NT5E` (CD73) together with `ENTPD1` (CD39) on [[decidual_nk_cell_dnk1_kir_lilrb1]] and on maternal gland epithelium generates **adenosine** acting on `ADORA3` on macrophages — see [[dnk_cd39_cd73_adenosine_atp_axis]][r1]
- **Spatial** (`multiplexed smFISH`/`IHC`): `KIR2DL1+` dNK1 are in **physical contact** with `HLA-G+` EVT in situ in decidua basalis[r1]

## Distinguishing

- **vs [[villous_cytotrophoblast_egfr_nrp2_met]]**: VCT is proliferative (`TP63+ ITGA6+ MKI67+`, `-HLA-G`, `-CD274`); decidual EVT is `HLA-G-hi` with **cell-cycle extinguished** and `PAPPA`/`PAPPA2+` EMT[r1].
- **vs [[syncytiotrophoblast]]**: SCT is multinucleated, `CGB+ CSH1+`, `HLA-G−`; EVT is mononuclear, `HLA-G-hi`, and expresses the non-classical HLA ligand set for dNK receptors[r1].
- **HLA polarity is the key discriminator**: EVT retains **HLA-G, HLA-E and polymorphic HLA-C** while **HLA-A, HLA-B and MHC class II are absent** — the immune-evasion configuration that engages `KIR2DL1/2DL3` (HLA-C), `LILRB1` (HLA-G) and `NKG2A/C/E` (HLA-E) on dNK subsets[r1].
- **`HLA-G` dropout caution**: `HLA-G` is the single most specific EVT marker but is lowly captured in droplet 3′ data; require corroboration by `PAPPA`/`PAPPA2`, `ACKR2`, `ITGA5`/EMT genes or, better, protein-level HLA-G before negative gating (see [[scrna_10x_3p]])[r1].

## References

- [r1] Vento-Tormo, R., Efremova, M., Botting, R. A., Turco, M. Y., Vento-Tormo, M., Meyer, K. B., ... & Teichmann, S. A. (2018). Single-cell reconstruction of the early maternal–fetal interface in humans. Nature, 563(7731), 347-353. 10.1038/s41586-018-0698-6 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **LINEAGE PARENT IS PROVISIONAL / WRONG**: this page is currently attached to `parent: t_cell` because no trophoblast lineage node exists in the workspace at batch time. Trophoblast is **not** a lymphoid lineage — the assignment is a placeholder and must be **corrected to a trophoblast lineage node** (e.g. `trophoblast` / `extravillous_trophoblast`) as soon as one is created, at which point the `VCT → EVT` relation in [[villous_cytotrophoblast_egfr_nrp2_met]] should also be wired as parent/child rather than prose only.
- **Predicted, not validated, interactions**: every ligand–receptor pairing above is a [[cellphonedb_ligand_receptor_interaction]] prediction derived from curated multimeric complexes plus label-shuffled empirical permutation; none is functionally perturbed here[r1].
- **Parallels to the tumour microenvironment**: the KIR–HLA-C, KLRB1–CLEC2D, TIGIT–PVR, LGALS9–TIM3/HAVCR2 and PD-L1–PD-1 circuit described here mirrors tumour immune-evasion architecture[r1].
- **No cell-cycle state**: unlike the proliferative VCT, decidual EVT at the terminus has cell-cycle genes extinguished, so `-MKI67` must not be read as a lineage-negative gate — it is the expected terminal state[r1].