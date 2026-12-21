---
id: endothelial_ackr1_hev_like
type: cell_identity
granularity: cell_state
title: ACKR1+ Post-Capillary Venule Endothelial Cell (HEV-like; SELP/SELE/IL33/MADCAM1+)
aliases: [Endo-ACKR1, ACKR1+ EC, ACKR1+ endothelial cell, DARC+ EC, HEV-like EC, ACKR1_EC]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_cxcl12_perivascular, endothelial_lyve1_lymphatic]
core_signature:
  rna:
    pos: [ACKR1, SELP, SELE, IL33, MADCAM1, PECAM1]
    neg: [CHST4, LYVE1, CXCL12]
  protein:
    pos: [CD31, ACKR1]
---

# ACKR1+ Post-Capillary Venule Endothelial Cell (HEV-like; SELP/SELE/IL33/MADCAM1+)

> Recruitment-competent tumor endothelium: `ACKR1/SELP/SELE/IL33/MADCAM1`-positive but `CHST4`-negative, i.e. a **post-capillary venule / HEV-like** program rather than canonical high endothelial venule. It is the only tumor EC subset that expands specifically after total neoadjuvant therapy (TNT) and the subset most tightly coupled to [[cd8_t_tem_ifng]].

## Contexts

### Homo sapiens · Rectum (LARC / total neoadjuvant therapy)
- **RNA** (`10x 5' scRNA + scTCR-seq`): +ACKR1[r1], +SELP[r1], +SELE[r1], +IL33[r1], +MADCAM1[r1], +PECAM1(CD31)[r1], -CHST4[r1], -LYVE1[r1], -CXCL12[r1]
- **Cluster**: `Endo-ACKR1` — one of three tumor EC clusters together with [[endothelial_cxcl12_perivascular]] (`Endo-CXCL12`) and [[endothelial_lyve1_lymphatic]] (`Endo-LYVE1`); all three are `PECAM1/CD31+`[r1]
- **NOT canonical HEV**: the adhesion/recruitment module (`ACKR1/SELP/SELE/IL33/MADCAM1`) is present but `CHST4` (HEV sulfotransferase) is absent, so the HEV-like label is program-level, not a bona fide HEV annotation[r1]
- **Treatment dynamics** (`nCT` = FOLFOXIRI; `nRT` = 5 × 5 Gy; `TNT` = 5 × 5 Gy → 11–18 d gap → 6–8 cycles FOLFOXIRI):
  - **Increases only after TNT** — no significant change after nCT or nRT; the rise is most pronounced in **CR** tumors[r1]
  - Total ECs trend ↑ post-nRT and ↑ further post-TNT, with `CD31+` density validated by mIF[r1]
  - Public datasets (GSE94104 pre/post TNT) show stable ECs in responders versus decline in poor responders[r1]
  - **Caveat**: global proliferation signals fall post-treatment, so this increase is attributed to **recruitment/retention**, not local endothelial expansion[r1]
- **Spatial coupling to IFNG+ CD8+ Tem**:
  - ACKR1+ EC frequency **positively correlates** with [[cd8_t_tem_ifng]] frequency — the `Endo-CXCL12` and `Endo-LYVE1` subsets do not[r1]
  - `Stereo-seq` (bin 50×50 DNB, ~25 µm) colocalizes `ACKR1` with `CD8A` / `GZMH` / `CD69`[r1]
  - `mIF` (`CD8, CD31, DARC/ACKR1, IFNG, CD69`): the ACKR1+CD31+ EC ↔ IFNγ+CD8+ T distance **shortens post-TNT**, with more IFNγ+CD8+ T cells inside the **20 µm** interaction window versus 100–150 µm controls[r1]
- **Receptor–ligand interaction**: this subset has the **strongest** ligand–receptor interaction score with IFNG+CD8+ Tem among the three EC subsets[r1]
- **Antigen-presenting capacity**: carries the **strongest APC-activation signature** of the three subsets; post-TNT ECs collectively enrich adhesion plus antigen-presentation / T-cell-activation pathways and MHC-I/MHC-II genes (see [[ifng_endothelial_feedforward_antigen_presentation]])[r1]
- **`IL33` readout**: `IL33` is ↑ in ECs post-TNT and in CR, and correlates with CD8+ T `IFNG`; IL33 is a positive regulator of IFNγ[r1]

### Homo sapiens · bloodstream / PBMC (LARC, matched peripheral blood)
- **RNA** (`10x 5' scRNA`, 44 blood samples): blood ECs are too scarce for a dedicated ACKR1+ cluster in this cohort; recruitment of IFNG+CD8+ Tem from blood was tracked through TCR sharing with [[cd8_t_temra_cx3cr1]], [[cd8_t_tm_gpr183]] and [[cd8_nk_like_tyrobp]] instead[r1]

## Distinguishing

- **vs [[endothelial_cxcl12_perivascular]]**: `Endo-CXCL12` is `+CXCL12`, lacks the `ACKR1/SELP/SELE/MADCAM1` adhesion module, and **does not correlate** with IFNG+CD8+ Tem frequency; interpreted as a presumptive pro-motogenic/anergic EC state[r1].
- **vs [[endothelial_lyve1_lymphatic]]**: `Endo-LYVE1` is `+LYVE1` (lymphatic, `CL:0002138`), `-ACKR1`, and likewise does not correlate with IFNG+CD8+ Tem[r1].
- **vs canonical HEV (lymph node / BALT-type)**: `CHST4`-negative here; an HEV annotation requires `CHST4` plus `MADCAM1/CCL21` and a TLS follicular address, whereas this subset is a tumor post-capillary venule state[r1].
- **vs `ACKR1+` capillary EC in normal colorectum**: normal-mucosa `ACKR1+` venules do not co-express `SELE/SELP/IL33/MADCAM1` at these levels; the activated recruitment program is a tumor + therapy-induced state[r1].

## Annotation Pitfalls

- **`ACKR1` is also called `DARC`** — the mIF antibody used in this study targets DARC, so a `DARC+` protein label and an `ACKR1+` RNA label describe the same marker; do not treat them as two genes[r1].
- **`ACKR1` dropout in 10x 5' scRNA-seq** is appreciable for ECs: gate on the collective `+SELP/+SELE/+MADCAM1/+IL33` panel and confirm with `DARC` mIF rather than on `ACKR1` alone (see [[scrna_10x_5p]])[r1].
- **"HEV-like" ≠ HEV**: absence of `CHST4` is the discriminating negative; annotations that propagate "HEV" into a lymphoid-organ ontology term are wrong[r1].
- **Correlation is not recruitment proof**: the EC–IFNG+CD8+ Tem coupling is spatial/proximity and receptor–ligand inference; only the HUVEC/SVEC4-10 experiments (see [[ifng_endothelial_feedforward_antigen_presentation]]) provide functional evidence, and those were done on generic EC lines, not on sorted ACKR1+ tumor ECs[r1].
- **Treatment attribution is confounded**: post-TNT samples include a 11–18 d gap and 6–8 cycles chemotherapy, so the increase may reflect delayed radiation inflammation plus consolidation chemotherapy rather than a TNT-specific effect; n=26 patients overall and the CR/non-CR post-TNT stratum is very small[r1].
- **Snapshot sampling**: Pre / nRT / TNT timepoints are not a continuous per-patient trajectory for most patients; only 4 patients gave the longitudinal Pre→nRT→TNT series used for the CD8 dynamics[r1].

## References

- [r1] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3

## Notes

- Child state of [[endothelial_cell]]; the recruitment-competent pole of the three-subset LARC tumor EC taxonomy (see [[endothelial_cxcl12_perivascular]], [[endothelial_lyve1_lymphatic]]).
- Functional partner of [[cd8_t_tem_ifng]]; mechanism detailed in [[ifng_endothelial_feedforward_antigen_presentation]]; cohort design in [[larc_total_neoadjuvant_therapy_gao2025]].
- Proposed to underlie TNT-over-nRT/nCT benefit through ACKR1-dependent CD8+ T recruitment plus MHC-I/II antigen presentation and IL33 positive feedback.