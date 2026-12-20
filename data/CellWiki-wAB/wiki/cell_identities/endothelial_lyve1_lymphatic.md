---
id: endothelial_lyve1_lymphatic
type: cell_identity
granularity: cell_type
title: LYVE1+ Lymphatic Endothelial Cell (Endo-LYVE1)
aliases: [Endo-LYVE1, LYVE1+ EC, LYVE1+ lymphatic EC, LEC, lymphatic endothelial cell, E18-lymphatics-PROX1, E18-lymphatics-prox1, PROX1+ lymphatic EC]
cl_id: CL:0002138
parent: endothelial_cell
confused_with: [endothelial_ackr1_hev_like, endothelial_cxcl12_perivascular, endothelial_vein_fabp4_mhc2]
core_signature:
  rna:
    pos: [LYVE1, PROX1, CCL21, PECAM1]
    neg: [ACKR1, CXCL12, SELP, SELE]
  protein:
    pos: [CD31]
---

# LYVE1+ Lymphatic Endothelial Cell (Endo-LYVE1 / E18-lymphatics-PROX1)

> Lymphatic endothelial subset of the tumour vasculature: `LYVE1+` on a `PECAM1/CD31+` backbone, `-ACKR1` and `-CXCL12`. Its abundance **does not** correlate with [[cd8_t_tem_ifng]] frequency, which is the key contrast with the recruitment-competent [[endothelial_ackr1_hev_like]] subset of the same cohort. In the pan-cancer TEC compendium this is cluster `E18-lymphatics-PROX1` — the only lymphatic subset of the 18 EC subsets, `PROX1/LYVE1/CCL21`-positive with a `FLT4/NRP2/TIE1`-high lymphatic receptor module and **depleted** in tumor[r2].

## Contexts

### Homo sapiens · Rectum (LARC / total neoadjuvant therapy)
- **RNA** (`10x 5' scRNA + scTCR-seq`): +LYVE1[r1], +PECAM1(CD31)[r1], -ACKR1[r1], -CXCL12[r1], -SELP[r1], -SELE[r1]
- **Cluster**: `Endo-LYVE1` — one of three tumour EC clusters together with [[endothelial_ackr1_hev_like]] (`Endo-ACKR1`) and [[endothelial_cxcl12_perivascular]] (`Endo-CXCL12`); all three are `PECAM1/CD31+`[r1]
- **Lineage**: lymphatic endothelial identity (`CL:0002138`) rather than blood vascular endothelium, hence this page is filed at `cell_type` granularity under [[endothelial_cell]] rather than as a tumour activation state[r1]
- **No coupling to the effector axis**: `Endo-LYVE1` frequency **does NOT correlate** with IFNG+CD8+ Tem frequency — the direct contrast with `Endo-ACKR1`, which does[r1]
- **Treatment dynamics**: does not show the TNT-specific expansion of the ACKR1+ subset; the post-TNT increase in total ECs (and the validated rise in `CD31+` density by mIF) is attributed to the recruitment endothelium[r1]
- **Context on proliferation**: proliferation signals fall globally post-treatment, so compositional changes in EC subsets reflect recruitment/retention or selective loss, not local expansion[r1]
- **Stroma context**: stroma overall expands after nRT and TNT (ECs, glial cells, SMC ↑ post-TNT; fibroblasts ↑ post-nRT); LYVE1+ LECs are part of that stroma-level expansion but not of the effector-coupled fraction[r1]

### Homo sapiens · Rectum (LARC / nCT and nRT arms)
- **RNA** (`10x 5' scRNA`): no significant frequency shift after nCT (FOLFOXIRI) or nRT (5 × 5 Gy), matching the null results for the other two EC subsets in these arms[r1]

### Homo sapiens · Pan-cancer (Pan-cancer / E18-lymphatics-PROX1)
- **RNA** (`scRNA-seq`, 149,854 ECs, 19 solid tumor types, 575 patients, 723 T/NT samples; two-round unsupervised clustering, no prior cell sorting): +PROX1[r2], +LYVE1[r2], +CCL21[r2], +PECAM1[r2], hi:FLT4[r2], hi:NRP2[r2], hi:TIE1(TEK)[r2], +NT5E[r2], +CCL2[r2]
- **Cluster label**: `E18-lymphatics-PROX1` — the **only lymphatic** subset among the 18 pan-cancer EC subsets (E01–E18), and the direct counterpart of the LARC `Endo-LYVE1` cluster; full taxonomy in [[pan_cancer_tec_atlas_li2024]][r2]
- **Lineage confirmation**: `PROX1` (the master lymphatic transcription factor), `LYVE1`, `CCL21`, plus the lymphatic receptor trio `FLT4`(VEGFR3)/`NRP2`/`TIE1`-high — a positive lymphatic signature, where the LARC cohort could only define this subset as `+LYVE1` on a `PECAM1+` backbone[r1,r2]
- **T/NT polarity**: **depleted in tumor vs NT**, together with capillaries, arteries and the hypoxia-stress state — lymphatics are one of the four compartments that shrink as a fraction of the vasculature in tumor[r2]
- **Functional axis (AUCell)**: **low angiogenesis** score — consistent with a non-angiogenic, drainage/immune-trafficking identity rather than a tip/stalk program[r2]
- **Cancer-type enrichment**: enriched in **lymph-rich / head-and-neck organ sites** — HNSC and cutaneous SCC (cSCC) — i.e. the states follow the lymphatic density of the tissue of origin[r2]
- **Chemokine output**: `CCL21` (the CCR7 ligand that organises T-zone/lymphatic trafficking) plus `CCL2`, and `NT5E`(CD73) — an adenosine-pathway ectoenzyme co-expressed with the lymphatic program; note this is a chemokine/ectoenzyme profile, **not** the `ACKR1/SELP/SELE/MADCAM1` post-capillary-venule recruitment program of [[endothelial_ackr1_hev_like]][r2]
- **No clinical axis membership**: E18 is **not** one of the two clinical poles — survival, AAT and ICB associations were carried by [[endothelial_tip_cxcr4_angiogenic]] (E02) and [[endothelial_vein_sele_proinflammatory]] (E06) only; see [[e02_e06_ratio_therapeutic_selection_axis]][r2]
- **Spatial caveat**: MERFISH spatial validation in this atlas targeted the CXCR4⁺ tip (malignant-adjacent core) and ICAM1⁺ vein (T-cell-adjacent) niches; the lymphatic state has no subset-level spatial validation[r2]
- **Organ identity retention**: organ-specific EC programs are retained but diminished in tumor (see [[organ_specific_ec_program_retention]])[r2]
- **TEC signature**: the tumor-upregulated [[pan_cancer_tec_signature]] is defined across the four **blood vascular** compartments (arteries, capillaries, veins, tip cells); the lymphatic compartment is **not** part of that signature's compartment set[r2]

## Distinguishing

- **vs [[endothelial_ackr1_hev_like]]**: `ACKR1+` ECs carry `+SELP/+SELE/+IL33/+MADCAM1` (with `CHST4-`), expand only post-TNT, shorten distance to IFNγ+CD8+ T to <20 µm, and correlate with [[cd8_t_tem_ifng]] — this subset has none of these[r1].
- **vs [[endothelial_cxcl12_perivascular]]**: both are uncoupled from the effector axis, but `Endo-CXCL12` is `+CXCL12`/blood-vascular while this subset is `+LYVE1`/lymphatic[r1].
- **vs [[macro_lyve1_resident]] (LYVE1+ macrophage)**: `LYVE1` is shared with tissue-resident macrophages; `Endo-LYVE1` must be gated on `+PECAM1(CD31)` and `-PTPRC(CD45)`, `-CD68`, `-MRC1`[r1].
- **vs canonical HEV**: HEV is `CHST4+`/`MADCAM1+` blood-vascular endothelium; `Endo-LYVE1` is lymphatic and `CHST4-`[r1].
- **vs [[endothelial_vein_fabp4_mhc2]] / [[endothelial_vein_sele_proinflammatory]] (pan-cancer blood veins)**: the pan-cancer venous states and `E18` all sit in the same `PECAM1+` EC compartment, but E18 is separated positively by `PROX1/LYVE1/CCL21` and `FLT4/NRP2/TIE1`-high, whereas the vein states are `-PROX1` and carry MHC-II (`E08`/`E07`) or `SELE/ICAM1/VCAM1` adhesion programs (E06)[r2].
- **vs [[endothelial_capillary_tmem100_scavenging]] (E11)**: both are NT-enriched, low-angiogenesis non-tip EC states; E11 is a `TMEM100/HPGD` scavenging-capillary program with complement + MHC-I genes, not a lymphatic program[r2].
- **vs blood vascular endothelium generally**: `FLT4`(VEGFR3) can also be induced on tip cells during angiogenesis; the lymphatic call must combine `PROX1` with `LYVE1/CCL21` rather than relying on `FLT4` alone[r2].

## Annotation Pitfalls

- **`LYVE1` is a shared macrophage/EC marker**: it is one of the highest-confusion markers in tumour scRNA-seq; the EC call requires `+PECAM1` and `-PTPRC` (CD45) co-gating[r1].
- **Lymphatic ECs are fragile and low-abundance**: enzymatic digestion preferentially loses LECs, so their relative frequency across treatment arms is sensitive to dissociation batch effects; the study mitigated this with `CD31+` mIF density rather than LEC-specific staining[r1].
- **No LEC-specific protein validation**: the mIF panel (`CD8, CD31, DARC/ACKR1, IFNG, CD69`) does not include `LYVE1` or `PROX1`, so this subset is scRNA-only in this cohort[r1].
- **A null correlation is not proof of exclusion**: n=26 patients with a very small post-TNT CR stratum; "does not correlate with IFNG+CD8+ Tem" should be read as "no detectable coupling", not as a demonstrated antagonism[r1].
- **Granularity choice**: filed at `cell_type` because lymphatic identity is a lineage property; if a future study resolves tumour-specific LEC activation states, those should become child `cell_state` pages under this id[r1].

## References

- [r1] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3
- [r2] Li, J., et al. (2024). Pan-cancer integrative analyses dissect the remodeling of endothelial cells in human cancers. National Science Review, nwae231. 10.1093/nsr/nwae231 | year: 2024 | if: 16.3 | weight: 15.3

## Notes

- Child of [[endothelial_cell]]; third member of the LARC tumour EC taxonomy with [[endothelial_ackr1_hev_like]] and [[endothelial_cxcl12_perivascular]].
- Serves as the second internal negative control (with `Endo-CXCL12`) for the ACKR1+ recruitment axis; see [[ifng_endothelial_feedforward_antigen_presentation]].
- Cohort design and treatment arms: [[larc_total_neoadjuvant_therapy_gao2025]].