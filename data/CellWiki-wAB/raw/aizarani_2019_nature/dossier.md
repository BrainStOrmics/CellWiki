# Aizarani et al. 2019 — Human Liver Cell Atlas (Nature)

## 1. Study Scope & Design
Aizarani et al. map the non-diseased human liver at single-cell resolution using **mCEL-Seq2** (plate-based, ~150–200k reads/cell), yielding **~10,372 QC-passed cells across 9 donors** from non-diseased resection margins (colorectal metastasis / cholangiocarcinoma; no chronic liver disease). Fresh and cryopreserved suspensions co-cluster without pronounced differential signatures.

**Two critical sorting caveats** shape the atlas:
- *Unbiased sorting* returns almost exclusively hepatocytes + immune cells; **endothelial and EPCAM⁺ compartments required enrichment sorting**.
- *Mature bile-duct cells* require harsh digestion, so isolation likely **enriches TROP2^int KRT19^low/− immature ductal cells** — true KRT19^high tissue fraction is presumed higher.

Micro-anatomy reference axis: **portal triad (portal vein, hepatic artery, bile duct) → periportal → midzonal → central**.

## 2. Parenchymal Compartment — Hepatocyte Zonation
Hepatocyte zonation is quantitative: **41% (1,384/3,395) of expressed genes are significantly zonated** (BH-ANOVA P<0.01).
- **Periportal**: ALB, PCK1, CPS1 (peak)
- **Central/midzonal**: CYP1A2, CYP2E1; central-restricted: GLUL

The 41% zonated fraction establishes that zonation is a dominant axis of hepatocyte transcriptional identity, not a subtle gradient.

## 3. Non-Parenchymal Compartments
- **LSECs** — CLEC4G⁺, LYVE1, FCN3 (central/midzonal); **67% (806/1,198) of genes zonated**. Scavenger-receptor ligand binding/uptake is *co-zonated* with midzonal hepatocytes (shared, cross-lineage functional module).
- **MaVECs (macro-vascular ECs)** — CD34⁺, PECAM1^high, AQP1⁺; the second endothelial pole distinct from LSEC.
- **Hepatic stellate cells / myofibroblasts** — distinct populations resolved.
- **Kupffer cells** — CD163⁺ VSIG4⁺, heterogeneous subpopulations sharing gene programs/pathways with endothelial cells.
- **Lymphoid** — B cells: circulating MS4A1⁺ CD37⁺ (MHC-II-upregulating) vs liver-resident MZB1⁺ (DERL3, SSR4, IGHG4); NK/NKT: CD56⁺ NK (cluster 5), CD56⁻ (cluster 3), CD56⁺CD8A⁺ NKT (cluster 1) with divergent chemokine ligands, granzymes, KLR genes; clusters 12/18 heat-shock-high.

## 4. EPCAM⁺ Compartment — Putative Human Liver Progenitors
Validated novel markers: **TACSTD2 (TROP2), FGFR2, TM4SF4, CLDN1, ANXA4, WWTR1** (IHC-confirmed).

Three TROP2-graded subsets:
| Subset | Markers | Fate |
|---|---|---|
| **TROP2^low/−** | ALB, HP, HNF4A, ASGR1 | Hepatocyte-biased (no organoid capacity) |
| **TROP2^int** (clusters 1,2,5,6,7; MUC6^high in c7) | HES1, PROX1, SFRP5, FGFR2, FGFR3; lower KRT19/CFTR | **Putative bipotent progenitor** |
| **TROP2^high** | KRT19^high, CFTR^high; CXCL8⁺ (c8), MMP7⁺ (c4, c13) | Cholangiocyte-biased |

Key negative/stochastic findings: **MKI67/PCNA only stochastic; AFP-negative** (argues against a hepatoblast-like state). TROP2 gradient **anti-correlates with hepatocyte fate bias**, high in mature cholangiocytes; IHC restricts TROP2 to bile ducts/ductules.

**FateID** gives the central TROP2^int population ≈ equal hepatocyte vs cholangiocyte probability; **StemID2 + diffusion maps** support a bifurcation at this central point. **Organoid validation**: TROP2^int yields the highest organoid-forming capacity, TROP2^low/− none, TROP2^high smaller/fewer; single-cell TROP2^int cultures confirm clonal bipotency. Organoids recapitulate the TROP2^low/int/high axis plus SERPINA1^high (hepatocyte-biased) and KRT19^high (cholangiocyte-biased) subsets.

**Organoid fidelity caveats**: downregulate ALB, AQP1, SFRP5; upregulate MKI67, AGR2, MUC5AC, MUC5B and WNT signaling → a proliferative/intestinal-like state, not a faithful patient-cell surrogate. In vivo lineage potential remains undemonstrated.

## 5. Disease Perturbations
**HCC (3 patients, CD45⁺/CD45⁻ sorted, 1,282 cells)**: cancer cells **lose CYP2E1, CYP2C8, periportal CPS1** and the general hepatocyte metabolic signature; **gain AKR1B10, IL32** (IHC-confirmed) and **WNT + Hedgehog signaling** — converging on the normal EPCAM⁺ progenitor program. Tumor ECs upregulate COL4A2, SPARC (ECM organization), PECAM1, AQP1, CD34, PLVAP and **lose CLEC4G** (LSEC marker) → a MaVEC-like, less-permeable endothelium with possible lymphocyte/antigen exclusion.

**Humanized FRG mouse (Fah⁻/⁻Rag2⁻/⁻Il2rg⁻/⁻, Ad-uPA; 311 cells)**: human hepatocytes (ALB, PCK1) and ECs (CLEC4G, PECAM1, CD34) engraft retaining core identity, but upregulate **AKR1B10**, downregulate hemostasis, and upregulate **WNT/Hedgehog + cell-cycle** — a program **shared with HCC and organoid cells** (interpretation caveat for PDX work). Cross-dataset comparison rests on DGE, not joint embedding (datasets smaller, clustered separately).

## 6. Synthesis
The atlas defines two high-confidence organizing principles: (i) **zonation is pervasive and cross-lineage coupled** (41% hepatocyte, 67% LSEC genes; co-zonated scavenger-uptake module), and (ii) **a TROP2-graded EPCAM⁺ progenitor continuum** anchored at TROP2^int sits at an unbiased hepatocyte/cholangiocyte bifurcation, with organoid competence concentrated there. Both a hepatic malignancy program (HCC) and a model-adaptation program (organoids, humanized mice) converge onto that progenitor/WNT-Hedgehog state.

```json entity-manifest
[
  {"type": "context", "id": "aizarani2019_human_liver_atlas", "action": "create", "title": "Human Liver Cell Atlas — Non-Diseased Liver mCEL-Seq2 (Aizarani 2019; 10,372 cells, 9 donors; + HCC and FRG humanized-mouse arms)", "cl_id": null, "parent": null, "notes": "Assay mCEL-Seq2 plate-based; RaceID3, diffusion pseudotime + SOM zonation, StemID2 lineage, FateID fate bias. Enrichment sorting required for endothelial and EPCAM+ compartments. Fresh vs cryopreserved co-cluster."},
  {"type": "cell_identity", "id": "hepatocyte", "action": "create", "title": "Hepatocyte (ALB+ PCK1+; 41% of expressed genes zonated)", "cl_id": "CL:0000182", "parent": "epithelial_cell", "notes": "Periportal ALB/PCK1/CPS1; central CYP1A2/CYP2E1/GLUL. 1,384/3,395 genes significantly zonated (BH-ANOVA P<0.01)."},
  {"type": "cell_identity", "id": "cholangiocyte_epcam_krt19_high", "action": "create", "title": "Mature Cholangiocyte (EPCAM+ KRT19high CFTRhigh CD24+; TROP2high)", "cl_id": "CL:0000068", "parent": "epithelial_cell", "notes": "TROP2-high, cholangiocyte-biased pole. Isolation under-samples this subset (harsh digestion; TROP2int KRT19low/- enriched instead)."},
  {"type": "cell_identity", "id": "epcam_trop2int_bipotent_progenitor", "action": "create", "title": "TROP2int EPCAM+ Putative Human Liver Bipotent Progenitor (HES1+ PROX1+ SFRP5+ FGFR2/3+; MUC6high in c7)", "cl_id": "CL:0000066", "parent": "epithelial_cell", "notes": "Central clusters 1,2,5,6,7. Equipotential hepatocyte vs cholangiocyte fate by FateID; StemID2/diffusion-map supported bifurcation. AFP-negative, MKI67/PCNA stochastic. Highest organoid-forming capacity; single-cell cultures confirm clonal bipotency. Validated markers TACSTD2/FGFR2/TM4SF4/CLDN1/ANXA4/WWTR1 by IHC."},
  {"type": "cell_identity", "id": "epcam_trop2low_hepatocyte_biased", "action": "create", "title": "TROP2low/− ASGR1+ Hepatocyte-Biased EPCAM+ Cell (ALB+ HP+ HNF4A+ ASGR1+)", "cl_id": "CL:0000066", "parent": "epcam_trop2int_bipotent_progenitor", "notes": "Hepatocyte-biased pole of the TROP2 gradient; zero organoid-forming capacity; SERPINA1high organoid counterpart."},
  {"type": "cell_identity", "id": "cholangiocyte_cxcl8_mmp7_subset", "action": "create", "title": "TROP2high KRT19high Cholangiocyte Subsets — CXCL8+ (c8) and MMP7+ (c4, c13)", "cl_id": "CL:0000068", "parent": "cholangiocyte_epcam_krt19_high", "notes": "Cholangiocyte-biased terminal pole of the EPCAM+ continuum; smaller, lower-frequency organoids."},
  {"type": "cell_identity", "id": "lssec_clec4g_lyve1", "action": "create", "title": "Liver Sinusoidal Endothelial Cell (LSEC; CLEC4G+ LYVE1+ FCN3+; 67% genes zonated)", "cl_id": "CL:0000180", "parent": "endothelial_cell", "notes": "Central/midzonal FCN3/CLEC4G; 806/1,198 genes zonated. Scavenger-receptor ligand binding/uptake co-zonated with midzonal hepatocytes — cross-lineage functional coupling."},
  {"type": "cell_identity", "id": "mavec_cd34_aqp1", "action": "create", "title": "Hepatic Macro-Vascular Endothelial Cell (MaVEC; CD34+ PECAM1high AQP1+)", "cl_id": "CL:0000115", "parent": "endothelial_cell", "notes": "Distinct from LSEC; tumor ECs shift to a MaVEC-like CD34+ PLVAP+ CLEC4G- state."},
  {"type": "cell_identity", "id": "hepatic_stellate_cell", "action": "create", "title": "Hepatic Stellate Cell / Myofibroblast (non-diseased liver)", "cl_id": "CL:0000632", "parent": "fibroblast", "notes": "Resolved as a distinct non-parenchymal population."},
  {"type": "cell_identity", "id": "kupffer_cell_cd163_vsig4", "action": "create", "title": "Kupffer Cell (CD163+ VSIG4+; heterogeneous)", "cl_id": "CL:0000863", "parent": "macrophage", "notes": "Heterogeneous subpopulations sharing gene expression/pathways with endothelial cells."},
  {"type": "cell_identity", "id": "b_cell_liver_resident_mzb1", "action": "create", "title": "Liver-Resident MZB1+ B Cell (DERL3+ SSR4+ IGHG4+) vs Circulating MS4A1+ CD37+ B Cell", "cl_id": "CL:0000236", "parent": "b_cell", "notes": "Circulating subset MHC-II-upregulating; resident subset secretory MZB1+."},
  {"type": "cell_identity", "id": "nk_nkt_cd56_cd8a_liver", "action": "create", "title": "Liver NK/NKT Cells — CD56+ NK (c5), CD56− (c3), CD56+CD8A+ NKT (c1)", "cl_id": "CL:0000623", "parent": "nk_cell", "notes": "Divergent chemokine ligands, granzymes, KLR genes; clusters 12/18 heat-shock-high."},
  {"type": "cell_identity", "id": "hepatocellular_carcinoma_cell_akr1b10_il32", "action": "create", "title": "Hepatocellular Carcinoma Cell (AKR1B10+ IL32+; CYP2E1/CYP2C8/CPS1 loss; WNT+Hedgehog)", "cl_id": "CL:0000182", "parent": "hepatocyte", "notes": "3 patients, 1,282 cells, CD45+/− sorted. Converges on the normal EPCAM+ progenitor transcriptional program."},
  {"type": "feature", "id": "hepatocyte_lsec_cozonation_scavenger_module", "action": "create", "title": "Hepatocyte–LSEC Co-Zonation Axis (41% hepatocyte / 67% LSEC genes zonated; co-zonated scavenger-uptake module)", "cl_id": null, "parent": null, "notes": "Periportal ALB/PCK1/CPS1 vs central CYP1A2/GLUL/FCN3/CLEC4G. Cross-lineage functional cooperation inferred from shared zonated scavenger-receptor ligand binding/uptake."},
  {"type": "feature", "id": "epcam_trop2_gradient_bifurcation_fateid", "action": "create", "title": "TROP2 Gradient → Bipotent Bifurcation (TROP2low hepatocyte-biased / TROP2int bipotent / TROP2high cholangiocyte)", "cl_id": null, "parent": null, "notes": "FateID equal hepatocyte/cholangiocyte probability at TROP2int; anti-correlation of TROP2 with hepatocyte fate bias; organoid-forming capacity peaks at TROP2int. Organoids upregulate MKI67/AGR2/MUC5AC/MUC5B/WNT and downregulate ALB/AQP1/SFRP5 — fidelity caveat."}
]
```