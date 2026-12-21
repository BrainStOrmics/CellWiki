---
id: nkt_cell_cd8_fcgr3a_cytotoxic
type: cell_identity
granularity: cell_type
title: Cytotoxic CD8+ NKT Cell (Chu NKT c0; FCGR3A+, cytotoxicity/activation genes, chemokines)
aliases: [NKT c0, NKT_c0, CD8+ NKT, cytotoxic NKT, FCGR3A+ NKT, CD8+ NKT cell (Chu 2023)]
cl_id: CL:0000814
parent: t_cell
confused_with: [mait_cell_trav1_2_slc4a10_gzmk, nkt_cell_eomes_xcl1_tissue_resident, cd8_t_cell, nk_cell, cd8_t_senescent_tsen_state]
core_signature:
  rna:
    pos: [CD3D, CD3E, CD8A, FCGR3A, NKG7, PRF1, CCL4]
    neg: [CD4, TRAV1-2]
---

# Cytotoxic CD8+ NKT Cell (Chu NKT c0; FCGR3A+, cytotoxicity/activation genes, chemokines)

> The **`c0` NKT cluster** of the pan-cancer T-cell atlas of Chu et al.: a `CD3⁺ CD8⁺ FCGR3A(CD16)⁺` T cell carrying **cytotoxicity and activation genes plus chemokine output** — an innate-like, cytotoxic NKT/natural-killer-T compartment that is **decreased in primary tumors** relative to adjacent/uninvolved tissue[r1].

## Contexts

### Homo sapiens · Pan-cancer (primary tumor / metastasis / adjacent normal)
- **RNA** (`scRNA`, 308,048 T cells, 486 samples, 324 individuals, 27 datasets, 16 cancer types + 9 normal tissues; Seurat v4 rPCA integration, SNN clustering, cycling vs non-cycling clustered separately): +CD3D[r1], +CD3E[r1], +CD8A[r1], +FCGR3A[r1], cytotoxicity program (`NKG7`, `PRF1`) and activation genes[r1], chemokines (`CCL4`/`CCL5`-family output)[r1], -CD4[r1]
- **Cluster label**: `c0` within the NKT compartment of the atlas' 6-lineage / 32-state vocabulary (CD4, CD8, Tgd, NKT, MAIT, proliferative) — the cluster string is kept in `aliases`, the identity `id` is the biological name[r1]
- **Compartment position — decreased in primary tumors**: c0 is the NKT state reported as **reduced in primary tumors** versus adjacent/uninvolved normal tissue; the atlas' tumor-increase states are TEX, TREG and TFH, and its metastasis-increase states are TEX and TISG (HNSC, NSCLC, melanoma) — the cytotoxic NKT cluster moves in the **opposite** direction[r1]
- **Why the cytotoxic NKT arm is the one to keep separate**: its effector output (`FCGR3A`, `NKG7`, `PRF1`, chemokines) overlaps the CD8 TEFF cluster (c2/c8/c10/c11, `FGFBP2`/`CX3CR1`/`FCGR3A`/`KLRG1`) but the lineage assignment (NKT) rests on the atlas' hierarchical clustering of the CD3⁺ T compartment, which separated a distinct NKT branch from the CD4/CD8/Mgd/MAIT branches[r1]
- **Trajectory context**: the Monocle3 CD8 path (TN c3/c13 → t-TEFF c0 → terminal TEFF | p-TEX → TEX | divergent TSTR) is a **CD8** path; the NKT cluster is not a node on it, so a `FCGR3A⁺` cytotoxic cell should not be assigned terminal-TEFF status from that trajectory[r1]
- **Co-occurrence structure**: the atlas' positively co-occurring module is **TEX + TREG + TFH** (negatively correlated with **TN / TEFF / CD4 CTL** in primary tumors); the cytotoxic NKT c0 shares the `TN/TEFF`-side negative correlation structure of its compartment rather than the TEX/TREG/TFH block[r1]
- **Not the resistance axis**: the immunotherapy-resistance signature of the atlas is **high CD4/CD8 TSTR + low CD4 TFH** (RCC, melanoma; confirmed in BCC, NSCLC, RCC, breast and in MANA-specific CD8 cells of non-MPR tumors); no single state separated responders from non-responders at baseline, and no NKT-specific response association is reported[r1]
- **No spatial readout**: spatial validation in this study (CosMx NSCLC/HCC; Visium 6 cancer types, 33 sections; RNAscope melanoma LN metastasis) resolves `CD3D` + `HSPA1A`/`HSPA1B` for the TSTR state; the NKT cluster has no reported in-situ localization, and no clonality analysis is reported for it (paired scTCR-seq was limited across the 27 source datasets)[r1]

## Distinguishing

- **vs [[mait_cell_trav1_2_slc4a10_gzmk]]**: MAIT is `TRAV1-2⁺ SLC4A10⁺ GZMK⁺ KLRB1-hi` — a semi-invariant TCRα lineage with a `TCF7`/`IL7R`-leaning resting core and **low** `GZMB`/`PRF1`; this NKT cluster is `FCGR3A⁺` with an active **cytotoxicity + chemokine** program and no `TRAV1-2`/`SLC4A10` anchor. The `MAIT-like` companion cluster (`c1`, `TRAV1-2`-low, `SLC4A10`-absent) must not be re-labelled as NKT on the absence of those two genes[r1].
- **vs [[nkt_cell_eomes_xcl1_tissue_resident]] (NKT c4)**: c4 is the **tissue-resident-like** NKT state — `EOMES⁺`, `XCL1`/`XCL2`-high, `CXCR6`, `TIGIT`, `LAG3`, inhibitory KIRs — i.e. a restrained/retained state, whereas c0 is `FCGR3A⁺` cytotoxic with chemokine output and no reported KIR-inhibitory or XCL1 anchor[r1].
- **vs [[cd8_t_cell]] / CD8 TEFF**: conventional CD8 TEFF share `FCGR3A`/`NKG7`/`PRF1`, so the cytotoxic genes alone cannot separate them; the NKT assignment rests on the atlas' lineage branch and on the absence of `CD8B`-anchored conventional-memory markers — treat the boundary as a co-embedding/clustering decision and do not defend it with a single marker[r1].
- **vs [[nk_cell]]**: NK cells are `CD3`-negative (`-CD3D/-CD3E/-TRAC`) with `NCAM1`/`KLRF1`/`NCR1`; this cluster retains `+CD3D/+CD3E`, i.e. it is a T cell with NK-like effector output[r1].
- **vs [[cd8_t_senescent_tsen_state]] (CD8 c9)**: TSEN has the highest senescence signature with `lo:CD27` and **low** cytotoxicity; c0 is cytotoxicity-high[r1].
- **vs [[cd8_t_tstr_hspa1a_stress_response]] (CD8 c4)**: TSTR is `HSPA1A`/`HSPA1B`-high with the highest NF-κB signaling and is *enriched* in lymphocyte aggregates/hypoxic domains and in ICB non-responders; c0 is heat-shock-low by definition and decreased in primary tumors[r1].
- **NKT ≠ a single marker**: `FCGR3A`(CD16) is also on NK cells, monocytes and a subset of CD8 TEMRA; require `+CD3D/+CD3E/+CD8A` with `-CD4` before calling this an NKT cell[r1].

## Annotation Pitfalls

- **`FCGR3A` is heavily shared**: CD16 is expressed by NK cells, non-classical monocytes and `FCGR3A⁺` CD8 effector cells — a `FCGR3A⁺` gate without a `CD3` lineage check will pull in all three[r1].
- **Cytotoxicity genes cannot carry the lineage**: `NKG7`/`PRF1`/`GZMB`/`CCL4` are the shared effector module of CD8 TEFF, NK cells and NKT cells; the NKT label in this atlas is a **branch assignment**, and cross-cohort transfer of the label requires the full lineage gate.
- **"NKT" is an operational, panel-based label here**: this atlas has no CD1d-tetramer or invariant `TRAV11`/`TRAJ18` evidence for the NKT clusters — the label describes a `CD3⁺CD8⁺` T-cell branch with NK-like effector genes, not a proven invariant-NKT population.
- **Direction of change is tissue-preference, not abundance**: "decreased in primary tumors" is a compartment-level proportion statement (tumor vs adjacent/uninvolved normal), and the atlas' tissue-preference calls are odds-ratio style comparisons computed within the same patients; it does not give an absolute per-cell count.
- **No paired primary–metastatic data**: the primary-vs-metastasis comparison is cross-patient, so the decrease cannot be tracked longitudinally in this cohort[r1].
- **Integration and clustering choices move this boundary**: the 27-dataset Seurat v4 rPCA integration removed cell-cycle genes from HVG selection and clustered cycling cells separately; the cytotoxic NKT cluster sits adjacent to the CD8 TEFF and proliferative compartments on the SNN graph, so resolution changes can re-absorb it[r1].
- **Automatic annotation dependence**: labels were assigned with TCellMap automatic alignment against reference atlases — the reference vocabulary decides whether a `FCGR3A⁺CD8⁺` cell lands in this NKT cluster or in CD8 TEFF.
- **Dissociation heat-shock confound**: a dissociation-induced heat-shock program (`HSPA1A`/`HSPA1B`) overlays many clusters in this atlas and is not a state marker here — never assign TSTR status to a c0 cell from heat-shock signal (see [[dissociation_heat_shock_artifact_in_situ_control]])[r1].
- **Bulk deconvolution caveat**: heat-shock and cytotoxicity genes are expressed by non-T lineages (cancer cells, NK, myeloid), so bulk-based attempts to quantify this compartment are unreliable in this atlas' framework[r1].
- **Cluster strings are paper-internal**: `c0`/`c4` numbering belongs to the NKT sub-partition only; it must never be confused with the CD8 `c0` (t-TEFF) or the CD4 `c0` (TCM) of the same atlas.

## References

- [r1] Chu, Y., et al. (2023). Pan-cancer T cell atlas links a cellular stress response state to immunotherapy resistance. Nature Medicine. 10.1038/s41591-023-02371-y | year: 2023 | if: 58.7 | weight: 57.2

## Notes

- `cell_type` child of [[t_cell]] (innate-like / unconventional T branch), per the atlas' 6-lineage resolution (CD4, CD8, Tgd, NKT, MAIT, proliferative).
- The NKT `c0` state of the pan-cancer atlas context [[pan_cancer_t_cell_atlas_chu2023]]; its sibling in the same compartment is [[nkt_cell_eomes_xcl1_tissue_resident]] (c4, tissue-resident-like).
- Companion states used as contrasts: [[mait_cell_trav1_2_slc4a10_gzmk]], [[cd8_t_tstr_hspa1a_stress_response]], [[cd8_t_senescent_tsen_state]].
- XCL1/XCL2-high, cDC1-recruiting chemokine biology is recorded on the NK side in this KB ([[nk_crem_xcl1_cdc1_recruiter]]) and, on the NKT side, in [[nkt_cell_eomes_xcl1_tissue_resident]].