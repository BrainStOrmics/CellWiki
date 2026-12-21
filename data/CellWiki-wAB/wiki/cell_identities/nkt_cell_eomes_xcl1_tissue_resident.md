---
id: nkt_cell_eomes_xcl1_tissue_resident
type: cell_identity
granularity: cell_type
title: Tissue-Resident-Like NKT Cell (Chu NKT c4; EOMES+, XCL1/XCL2, CXCR6, TIGIT, LAG3, inhibitory KIRs)
aliases:
- NKT c4
- NKT_c4
- EOMES+ NKT
- XCL1+ NKT
- tissue-resident NKT
- resident-like NKT
- XCL1/2-high NKT
cl_id: CL:0000814
parent: t_cell
confused_with:
- nkt_cell_cd8_fcgr3a_cytotoxic
- mait_cell_trav1_2_slc4a10_gzmk
- nk_crem_xcl1_cdc1_recruiter
- cd8_t_trm_il7r_prdm1_itga1
- cd8_t_isg15
core_signature:
  rna:
    pos:
    - CD3D
    - CD3E
    - EOMES
    - XCL1
    - XCL2
    - CXCR6
    - TIGIT
    - LAG3
    lo:
    - FCGR3A
    neg:
    - CD4
---

# Tissue-Resident-Like NKT Cell (Chu NKT c4; EOMES+, XCL1/XCL2, CXCR6, TIGIT, LAG3, inhibitory KIRs)

> The **`c4` NKT cluster** of the pan-cancer T-cell atlas of Chu et al.: an `EOMES⁺` NKT cell carrying the **`XCL1`/`XCL2` chemokine program**, the residence/homing receptor **`CXCR6`**, the coinhibitory receptors **`TIGIT`** and **`LAG3`**, and **inhibitory KIRs** — read as a **tissue-resident-like** state of the NKT branch[r1].

## Contexts

### Homo sapiens · Pan-cancer (primary tumor / metastasis / adjacent normal)
- **RNA** (`scRNA`, 308,048 T cells, 486 samples, 324 individuals, 27 datasets, 16 cancer types + 9 normal tissues; Seurat v4 rPCA integration, SNN clustering): +CD3D[r1], +CD3E[r1], +EOMES[r1], +XCL1[r1], +XCL2[r1], +CXCR6[r1], +TIGIT[r1], +LAG3[r1], inhibitory KIRs (KIR2DL/KIR3DL family)[r1], -CD4[r1]
- **Cluster label**: `c4` within the NKT compartment of the atlas' 6-lineage / 32-state vocabulary — the cluster string stays in `aliases`, the identity `id` is the biological name[r1]
- **Residence, not recirculation**: the residency call rests on `CXCR6` (tissue-homing/retention chemokine receptor) plus `EOMES` and an `lo:FCGR3A` polarity, i.e. the state is **not** the `FCGR3A⁺` cytotoxic NKT arm ([[nkt_cell_cd8_fcgr3a_cytotoxic]], c0) — the two are the NKT compartment's yin-yang pair in this atlas[r1]
- **Coinhibitory profile**: `TIGIT` and `LAG3` with inhibitory KIRs place c4 at the **restrained** end; this is *not* the same as the atlas' exhausted CD8 state (TEX c1), which is defined by `HAVCR2`(TIM-3), `PDCD1`, `CTLA4`, `LAYN`, `CXCL13`, `ENTPD1`(CD39), `TNFRSF9`, `TOX`-high/`TCF7`-low on an **antigen-experienced CD8** backbone[r1]
- **`XCL1`/`XCL2` output**: c4's chemokine program is the `XCR1`-ligand pair, i.e. the cDC1-recruiting axis — the same chemokine biology recorded on the NK side in this KB ([[nk_crem_xcl1_cdc1_recruiter]]); the atlas does **not** report a ligand–receptor or spatial validation for the NKT-derived `XCL1`/`XCL2` in this cohort[r1]
- **Compartment dynamics**: the atlas' tumor-increase states are **TEX, TREG and TFH** (Treg U vs P FDR 4.1e-13, U vs M 4.0e-16; TFH U vs P 0.023, U vs M 9.0e-8) and its metastasis-increase states are **TEX and TISG** (HNSC, NSCLC, melanoma); the cytotoxic NKT c0 is reported as **decreased in primary tumors**. No c4-specific tumor/metastasis fold-direction is reported, so the residency-reading rests on the marker panel, not on a tissue-preference statistic[r1]
- **Heat-shock / IFN overlays are distinct states**: c4 is not the stress-response state — CD4/CD8 TSTR (c4 in both lineages) are `HSPA1A`/`HSPA1B`-high, and CD8 TISG (c5) is the IFN-stimulated state that **co-occurs with TSTR**; c4's anchor is the residency/inhibitory panel instead[r1]
- **No spatial readout for the NKT compartment**: the study's spatial validation resolves `CD3D` + `HSPA1A`/`HSPA1B` for TSTR in lymphocyte aggregates and hypoxic domains (CosMx NSCLC/HCC; Visium 6 cancer types, 33 sections; RNAscope melanoma LN metastasis); no in-situ signal (e.g. `CXCR6`/`XCL1`) is reported for the NKT clusters[r1]
- **Cohort caveats**: limited paired scTCR-seq across the 27 integrated datasets; no paired primary–metastatic design; Visium lacks single-cell resolution (may miss diffuse infiltrates)[r1]

## Distinguishing

- **vs [[nkt_cell_cd8_fcgr3a_cytotoxic]] (NKT c0)**: c0 is `FCGR3A⁺` with a full cytotoxicity + chemokine program and is *decreased* in primary tumors; c4 is `EOMES⁺ CXCR6⁺ XCL1/XCL2⁺ TIGIT⁺ LAG3⁺` (inhibitory KIRs) and is read as **tissue-resident-like**. Use the `FCGR3A`/`EOMES` polarity plus `CXCR6` to separate them[r1].
- **vs [[mait_cell_trav1_2_slc4a10_gzmk]]**: MAIT is anchored on the semi-invariant TCRα `TRAV1-2` plus the transporter `SLC4A10` with `GZMK` and `KLRB1`-high; c4 carries none of those anchors. Note the atlas' `MAIT-like` cluster (`c1`) is `TRAV1-2`-low and `SLC4A10`-absent — its marker absence must not be used to re-label it as an NKT cell[r1].
- **vs [[nk_crem_xcl1_cdc1_recruiter]]**: that NK subset is `CD3`-negative (`-CD3D/-CD3E/-CD3G`) `NCAM1^hi FCGR3A^lo` with `CREM` and `GZMK`; c4 is a `+CD3D/+CD3E` T cell. The **shared biology is `XCL1`/`XCL2`** — do not merge the recruiter (NK) with the CD3⁺ NKT cell on chemokine identity alone[r1].
- **vs [[cd8_t_trm_il7r_prdm1_itga1]] (CD8 TRM c12)**: the CD8 TRM cluster is anchored on `IL7R`/`PRDM1`/`TGFBR2`/`ITGA1`-high with `lo:S1PR1/CCR7/SELL`; c4's residency evidence is `CXCR6` + `EOMES` with the coinhibitory KIR module — different lineage (NKT vs CD8 αβ) and different residency panel[r1].
- **vs [[cd8_t_isg15]] (CD8 c5)**: the TISG state is an IFN-response signature that co-occurs with TSTR; c4's `TIGIT`/`LAG3`/inhibitory KIRs are not ISGs and are not the IFN-response signature[r1].
- **vs exhausted CD8 TEX**: `TIGIT`/`LAG3` are also terminal-exhaustion markers on CD8 T cells; the discriminator is the lineage (`CD8A`/`CD8B` + `CD4` gate) and the absence of the TEX anchor set (`HAVCR2`, `PDCD1`, `LAYN`, `CXCL13`, `ENTPD1`, `TOX`-hi, `TCF7`-lo)[r1].
- **Residency ≠ one marker**: `CXCR6` is also used by the ZNF683-anchored Trm record in this KB ([[cd8_t_trm_znf683]]) and by resident γδ T cells; the NKT call needs the `CD3⁺` lineage branch plus the `EOMES`/KIR polarity[r1].

## Annotation Pitfalls

- **`XCL1`/`XCL2` are not NKT-specific**: they are produced by NK cells ([[nk_crem_xcl1_cdc1_recruiter]]), activated CD8 T cells, and γδ T cells — a `XCL1⁺` gate without `+CD3D/+CD3E` will pull in NK cells.
- **`EOMES` is a broad TF**: it marks NK cells, CD8 effector/memory cells and exhausted CD8 cells as well; it is a *polarity* marker against `FCGR3A` within the NKT compartment, not a lineage gate.
- **`TIGIT`/`LAG3`/inhibitory KIRs are not exhaustion proof**: the same receptors appear on CD8 TEX and on activated CD8 T cells; "restrained/inhibited" in this cluster is a marker reading, not a functional demonstration.
- **"Tissue-resident-like" is an inference, not a measurement**: no CD69/CD103(ITGAE)/ITGA1 panel or in-situ residence assay is reported for c4; the residency reading rests on `CXCR6` + `EOMES` + `lo:FCGR3A`. Treat it as a hypothesis-grade label and say so.
- **Not a proven invariant NKT**: this atlas has no CD1d-tetramer, `TRAV11`/`TRAJ18` or MR1-tetramer evidence for the NKT compartment; "NKT" here is an operational cluster label on a `CD3⁺` T-cell branch.
- **Cluster numbering collides across lineages**: `c4` is the NKT cluster here, but `c4` is also the **TSTR** cluster in both the CD4 and CD8 partitions of the same atlas — always qualify the cluster string with its lineage.
- **No c4-specific tissue-preference statistic**: the atlas' tissue comparisons (tumor vs adjacent normal, primary vs metastasis) are reported for the compartments/states that moved (TEX, TREG, TFH, TISG; c0 NKT decreased in primary tumors); do not attribute those odds ratios to c4.
- **Integration-driven boundaries**: Seurat v4 rPCA across 27 datasets, HVG selection with cell-cycle genes removed, cycling cells clustered separately, SNN clustering — a `CXCR6⁺EOMES⁺` cluster adjacent to the CD8 resident and NK compartments on the SNN graph is resolution-sensitive.
- **Automatic annotation dependence**: labels were assigned with TCellMap automatic alignment, so the reference vocabulary decides whether an `EOMES⁺CXCR6⁺` cell lands here or in a CD8 resident/Trm cluster.
- **Dissociation heat-shock confound**: dissociation-induced `HSPA1A`/`HSPA1B` overlays clusters across the atlas and is the TSTR discriminator, not a c4 feature — never assign stress-response status to c4 cells from heat-shock signal (see [[dissociation_heat_shock_artifact_in_situ_control]])[r1].

## References

- [r1] Chu, Y., et al. (2023). Pan-cancer T cell atlas links a cellular stress response state to immunotherapy resistance. Nature Medicine. 10.1038/s41591-023-02371-y | year: 2023 | if: 58.7 | weight: 57.2

## Notes

- `cell_type` child of [[t_cell]] (innate-like / unconventional T branch); one of the two resolved NKT states of the pan-cancer atlas context [[pan_cancer_t_cell_atlas_chu2023]].
- Sibling: [[nkt_cell_cd8_fcgr3a_cytotoxic]] (NKT c0, `FCGR3A⁺` cytotoxic, decreased in primary tumors).
- Shared chemokine biology across lineages: [[nk_crem_xcl1_cdc1_recruiter]] (XCL1/XCL2-high cDC1-recruiting NK subset) — same ligand pair, different lineage.
- Companion pan-cancer states used as contrasts: [[mait_cell_trav1_2_slc4a10_gzmk]], [[cd8_t_trm_il7r_prdm1_itga1]], [[cd4_t_tstr_hspa1a_stress_response]], [[cd8_t_tstr_hspa1a_stress_response]].