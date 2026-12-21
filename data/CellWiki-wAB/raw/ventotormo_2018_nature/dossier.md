## Dossier: Vento-Tormo et al. 2018 — Single-Cell Reconstruction of the Early Human Maternal–Fetal Interface

### Scope and Study Design
Vento-Tormo et al. (Nature 2018; IF 50.5) profiled the first-trimester human maternal–fetal interface to resolve, at single-cell resolution, the cellular taxonomy and intercellular signalling architecture of the decidua and placenta at **6–14 gestational weeks**. The dataset comprises ~70,000 cells from **11 decidua** specimens (decidua compacta, spongiosa, and basalis) and **5 first-trimester placentas** (villous), with **6 matched peripheral blood mononuclear cell (PBMC)** samples as a maternal circulating comparator. Two complementary platforms were used: droplet-based **10x Genomics Chromium 3′ scRNA-seq** for census-level profiling, and plate-based **Smart-seq2** for full-length transcript sequencing of the rare and immunologically critical populations.

### Methodological Innovations
1. **Maternal–fetal genetic demultiplexing** — scRNA-seq reads were aligned against SNPs called from paired maternal and fetal genomic DNA, enabling unambiguous assignment of every cell to its genetic origin. This was essential because maternal leukocytes infiltrate the placenta while fetal trophoblasts invade the decidua.
2. **CellPhoneDB** — a curated ligand–receptor repository that explicitly encodes **multimeric subunit architecture** (heterodimers/heterotrimers for both secreted and cell-surface complexes). Cell-type-specific interaction significance is derived by **empirical permutation (label shuffling)** of cell-type identities, so only interactions supported by cell-type-restricted expression of the cognate partners are called.
3. **KIRid** — a donor-specific killer-cell immunoglobulin-like receptor (KIR) allele reference for mapping full-length Smart-seq2 reads across highly homologous, hyper-polymorphic KIR loci; without this, KIR mRNA cannot be robustly quantified.
4. Orthogonal validation: **immunohistochemistry (IHC)**, **multiplexed smFISH** on serial decidua parietalis/basalis sections, **flow cytometry** (6 deciduas), and **Giemsa morphology** for cytoplasmic granule assessment.

### Trophoblast Lineage and Differentiation
Two divergent differentiation trajectories originate from villous cytotrophoblast (VCT):
- **Villous path**: VCT → **syncytiotrophoblast (SCT)**, specialized for nutrient/gas exchange. Proliferation and differentiation of VCT is governed by receptors **EGFR, NRP2, MET**; cognate ligands come from the fetal stroma — **HBEGF** from Hofbauer cells, and **PGF** and **HGF** from distinct placental fibroblast subsets.
- **Invasive path**: VCT → **extravillous trophoblast (EVT)**. **Decidual EVT** sits at the trajectory terminus with **HLA-G high**, cell-cycle genes extinguished, and an epithelial-to-mesenchymal transition program driven by metalloproteinases **PAPPA, PAPPA2**; it is also **PD-L1 (CD274) high** (IHC-confirmed in decidua basalis) and **CD73 (NT5E) high**.

The **EVT HLA profile** is the canonical immune-evasion configuration: **HLA-A and HLA-B absent, MHC class II absent**, with retained expression of **HLA-G, HLA-E, and polymorphic HLA-C** — precisely the ligand set recognized by decidual NK receptors.

During invasion EVT upregulate receptor modules that engage the maternal niche: **ACKR2** (decoy receptor scavenging inflammatory CC chemokines), **CXCR6** (ligand CXCL16 from maternal macrophages), **TGFB1** and its receptor, **CCR1** (ligand CCL5 from dNK3), **CSF1R** (ligand CSF1 from dNK1), **PVR** (ligand TIGIT) and **CLEC2D** (ligand KLRB1).

### Fetal (Placental) Myeloid Compartment
The placenta contains a macrophage cluster (**M3**) characterized by **CD14, S100A9, CD163, CD68, CSF1R**, lacking maternal-marking SNPs — i.e., **fetal in origin** and most consistent with blood-monocyte derivation, subsequently incorporated into the villous syncytium where they participate in clearance and morphogenesis (consistent with the HBEGF source for VCT EGFR).

### Decidual Stromal and Perivascular Compartment
- **Perivascular cells PV1 and PV2** share the smooth-muscle marker **MGP** and both express **ACTA2/TAGLN**; they differ in **MCAM (higher in PV1)** and **MMP11 (higher in PV2)**. IHC/smFISH localizes them to the smooth-muscle media of spiral arteries. Both are the source of angiogenic factors **ANGPT1 and VEGFA** acting on cognate endothelial receptors.
- **Stromal dS1**: **ACTA2+ TAGLN+ DKK1+** but **PRL− IGFBP1−**; anatomically **between glands in the decidua spongiosa**.
- **Stromal dS2 and dS3**: **DKK1+ IGFBP1+ IGFBP2+ IGFBP6+**, resident in **decidua compacta**. **dS3** is distinguished by **PRL** and steroid-biosynthesis genes (**CYP11A1 high**), and is more abundant in compacta than spongiosa — marking the decidualization gradient.
- **All stromal clusters express the WNT antagonist DKK1**, indicating a coordinated anti-Wnt tone across the decidual stroma.
- **Immunomodulatory output**: dS2/dS3 are high for **LGALS9** (engaging TIM3/HAVCR2 on dNK subsets) and **CLEC2D** (engaging KLRB1 on dNK subsets).

### Decidual NK (dNK) Cell States
dNK constitute **~70% of first-trimester decidual immune cells**, and all three subsets co-express the tissue-residency markers **CD49a (ITGA1)** and **CD9**.

| Subset | Defining markers | Functional program |
|---|---|---|
| **dNK1** | **CD39 (ENTPD1)+, CYP26A1+, B4GALNT1+, LILRB1+** (HLA-G high-affinity receptor, dNK1-only); highest **KIR2DL1/2DL2/2DL3/2DS1/2DS4** | Highest glycolytic enzyme expression (metabolic priming); highest granule proteins (**PRF1, GNLY, GZMA, GZMB**) and more cytoplasmic granules by Giemsa; **CSF1** and **SPINK2** high; predicted principal EVT-interacting subset |
| **dNK2** | **ANXA1+, ITGB2+** | **XCL1 high**; anti-inflammatory **SPINK2/ANXA1** |
| **dNK3** | **CD160+, KLRB1+, CD103 (ITGAE)+, ITGB2+**, **CD127 (IL7R)−** | **XCL1 high, CCL5 high**; **KLRB1 and TIGIT high** → engage CLEC2D and PVR on EVT |

**HLA-E receptors** — NKG2C (KLRC2), NKG2E (KLRC3), and NKG2A (KLRC1) — are expressed by **dNK1 and dNK2 but not dNK3**, delineating a clear receptor asymmetry among the subsets.

A crucial in vivo finding: **dNK cells show no substantial VEGFA or IFNG expression**, contradicting decades of in vitro IL-2/IL-15-cultured dNK work and explaining the discrepancy between culture-based cytokine claims and the physiological decidual milieu.

Flow cytometry (6 deciduas) confirmed CD49a with CD39/ITGB2/CD103/KIR2DL1, verified **KIR2DL1 enrichment in dNK1**, and showed granule protein content is higher in KIR+ than KIR− dNK. Clinically, lower proportions of **LILRB1+ dNK** associate with lower birth weight and pre-eclampsia, supporting a "dNK1 priming" model in which first-pregnancy priming of this subset is required for normal placentation.

### Immune Microenvironment and Niche Interactions
- **CSF1 (dNK1) → CSF1R** on EVT and macrophages.
- **XCL1 (dNK2/dNK3) → XCR1** on EVT and **conventional DC1**; DC1 is proportionally expanded over DC2 in decidua.
- **CCL5 (dNK3) → CCR1** on EVT — proposed to regulate the depth of invasion.
- **CD8 T cells** are expanded in decidua by TCR reconstruction, but **PDCD1 (PD-1) co-expression** indicates that local activation is held in check.
- **Decidual macrophages** include an **IL10**-expressing subset; its receptor is present on EVT, endothelium, stroma, and myeloid cells.
- **ATP → adenosine axis**: dNK1 **CD39 (ENTPD1)** plus epithelial gland and EVT **CD73 (NT5E)** generate adenosine, which acts on **ADORA3** on macrophages. KIR2DL1+ dNK1 are in physical contact with HLA-G+ EVT in situ.
- **Checkpoint/inhibitory circuitry**: KIR2DL1/2DL3–HLA-C, KLRB1–CLEC2D, TIGIT–PVR, LGALS9–TIM3/HAVCR2, and PD-L1–PD-1 collectively dampen anti-fetal innate and adaptive immunity — an architecture with clear parallels to the tumour microenvironment.

### Caveats
Ligand–receptor pairings are **computational predictions** from CellPhoneDB and require functional validation; KIR quantification demands donor-specific allele mapping because of extreme homology and polymorphism; and prior in vitro dNK cytokine findings are likely confounded by IL-2/IL-15 culture artefacts that the in vivo data do not reproduce.

---

```json entity-manifest
[
  {"type": "context", "id": "ventotormo2018_early_maternal_fetal_interface_atlas", "action": "create", "title": "Early Human Maternal–Fetal Interface scRNA-seq Atlas (Vento-Tormo 2018; ~70,000 cells, 6–14 gw, decidua + placenta + matched PBMC; 10x Chromium + Smart-seq2)", "cl_id": null, "parent": null, "notes": "Primary context for all entities in this paper. 11 deciduas (compacta/spongiosa/basalis) + 5 placentas + 6 matched PBMC; maternal-fetal SNP demultiplexing; CellPhoneDB; KIRid."},
  {"type": "cell_identity", "id": "decidual_extravillous_trophoblast_hlag_pdl1", "action": "create", "title": "Decidual Extravillous Trophoblast (dEVT) — HLA-G-high, Cell-Cycle-Off, PAPPA/PAPPA2+ EMT, PD-L1 (CD274)+ CD73 (NT5E)+", "cl_id": null, "parent": "t_cell", "notes": "Terminal state of invasive trophoblast trajectory; HLA-A/B absent, MHC-II absent, retains HLA-G, HLA-E, polymorphic HLA-C. NOTE: parent should be corrected to a trophoblast lineage node if created."},
  {"type": "cell_identity", "id": "villous_cytotrophoblast_egfr_nrp2_met", "action": "create", "title": "Villous Cytotrophoblast (VCT) — Proliferative Progenitor Expressing EGFR, NRP2, MET; Bifurcates to SCT vs EVT", "cl_id": "CL:0000351", "parent": null, "notes": "Receives HBEGF from Hofbauer cells, PGF and HGF from distinct placental fibroblast subsets."},
  {"type": "cell_identity", "id": "syncytiotrophoblast", "action": "create", "title": "Placental Syncytiotrophoblast (SCT) — Multinucleated Nutrient-Exchange Syncytium (VCT→SCT villous trajectory terminus)", "cl_id": "CL:0000525", "parent": null, "notes": "Incorporates fetal placental macrophages (M3) into the syncytium."},
  {"type": "cell_identity", "id": "decidual_nk_cell_dnk1_kir_lilrb1", "action": "create", "title": "Decidual NK Cell dNK1 — CD39 (ENTPD1)+ CYP26A1+ B4GALNT1+ LILRB1+; Highest KIR Repertoire, Glycolytic-Primed, Granule-High", "cl_id": "CL:0000623", "parent": "nk_cell", "notes": "KIR2DL1/2DL2/2DL3/2DS1/2DS4-highest; CSF1 and SPINK2 high; NKG2C/E/A expressed; predicted principal EVT-interacting subset; physically contacts HLA-G+ EVT in situ. Lower LILRB1+ dNK associates with low birth weight / pre-eclampsia."},
  {"type": "cell_identity", "id": "decidual_nk_cell_dnk2_anxa1_xcl1", "action": "create", "title": "Decidual NK Cell dNK2 — ANXA1+ ITGB2+ XCL1-high, SPINK2/ANXA1 Anti-Inflammatory", "cl_id": "CL:0000623", "parent": "nk_cell", "notes": "Expresses NKG2C/E/A (HLA-E receptors). XCL1 engages XCR1 on EVT and cDC1."},
  {"type": "cell_identity", "id": "decidual_nk_cell_dnk3_cd160_klrb1_ccl5", "action": "create", "title": "Decidual NK Cell dNK3 — CD160+ KLRB1+ CD103 (ITGAE)+ ITGB2+ CD127 (IL7R)−; XCL1/CCL5-high", "cl_id": "CL:0000623", "parent": "nk_cell", "notes": "KLRB1 and TIGIT high → engage CLEC2D and PVR on EVT; CCL5 → CCR1 on EVT (invasion regulation). Lacks NKG2A/C/E. All three dNK subsets co-express tissue-resident CD49a (ITGA1) and CD9; dNK ~70% of first-trimester decidual immune cells."},
  {"type": "cell_identity", "id": "perivascular_pv1_mcam_acta2", "action": "create", "title": "Decidual Perivascular Cell PV1 — MGP+ MCAM-high ACTA2/TAGLN+ (Spiral-Artery Smooth Muscle Media)", "cl_id": "CL:0000192", "parent": "smooth_muscle_cell", "notes": "ANGPT1 and VEGFA source acting on cognate endothelial receptors; MCAM distinguishes PV1 from PV2 (MMP11-high)."},
  {"type": "cell_identity", "id": "perivascular_pv2_mmp11_acta2", "action": "create", "title": "Decidual Perivascular Cell PV2 — MGP+ MMP11-high ACTA2/TAGLN+ (Spiral-Artery Smooth Muscle Media)", "cl_id": "CL:0000192", "parent": "smooth_muscle_cell", "notes": "PMGP shared with PV1; MMP11-high; ANGPT1/VEGFA angiogenic output."},
  {"type": "cell_identity", "id": "decidual_stromal_ds1_acta2_dkk1_spongiosa", "action": "create", "title": "Decidual Stromal Cell dS1 — ACTA2+ TAGLN+ DKK1+ PRL− IGFBP1−; Gland-Adjacent in Decidua Spongiosa", "cl_id": "CL:0000057", "parent": "fibroblast", "notes": "Distinct from dS2/dS3 by absence of PRL/IGFBP1 and localization between glands in decidua spongiosa."},
  {"type": "cell_identity", "id": "decidual_stromal_ds2_ds3_dkk1_igfbp1_prl", "action": "create", "title": "Decidual Stromal Cells dS2/dS3 — DKK1+ IGFBP1+ IGFBP2+ IGFBP6+; dS3 additionally PRL+ CYP11A1-high (Decidua Compacta)", "cl_id": "CL:0000057", "parent": "fibroblast", "notes": "All stromal clusters express DKK1 (WNT antagonist). dS2/dS3 high for LGALS9 (→TIM3/HAVCR2 on dNK) and CLEC2D (→KLRB1 on dNK). dS3 steroid-biosynthesis high, more abundant in compacta."},
  {"type": "cell_identity", "id": "placental_maternal_macrophage_m3_monocyte_derived", "action": "create", "title": "Placental Macrophage M3 (Maternal Monocyte-Derived) — CD14+ S100A9+ CD163+ CD68+ CSF1R+", "cl_id": "CL:0000235", "parent": "macrophage", "notes": "Maternal-genotype assignment in the placenta; incorporated into the syncytium. NOTE: the paper describes CD14/S100A9/CD163 macrophages incorporated into the syncytium; the notes ambiguously state both maternal and fetal origin — verify allele assignment before finalizing."},
  {"type": "assay", "id": "cellphonedb_ligand_receptor_interaction", "action": "create", "title": "CellPhoneDB — Curated Multimeric Ligand–Receptor Interaction Inference with Empirical Permutation Testing", "cl_id": null, "parent": null, "notes": "Encodes heteromeric subunit architecture for secreted and cell-surface complexes; cell-type-specific significance by label-shuffled permutations. Predictions are computational and require functional validation."},
  {"type": "feature", "id": "evt_hlag_hla_nonclassical_immune_evasion_profile", "action": "create", "title": "EVT Non-Classical HLA Profile — HLA-A/B Absent, MHC-II Absent, Retains HLA-G + HLA-E + Polymorphic HLA-C", "cl_id": null, "parent": null, "notes": "Ligand set engaging KIR2DL1/2DL3 (HLA-C), LILRB1 (HLA-G), and NKG2A/C/E (HLA-E) on dNK subsets."},
  {"type": "feature", "id": "dNK_cd39_cd73_adenosine_atp_axis", "action": "create", "title": "ATP→Adenosine Immunosuppressive Axis — dNK1 CD39 (ENTPD1) + Gland/EVT CD73 (NT5E) → Adenosine → Macrophage ADORA3", "cl_id": null, "parent": null, "notes": "Parallel to tumour microenvironment ectoenzyme axis; complements KIR–HLA-C, KLRB1–CLEC2D, TIGIT–PVR, LGALS9–TIM3, PD-L1–PD-1 checkpoint circuitry."}
]
```