# Dossier — Chu et al. 2022 (Front Mol Neurosci): Single-Cell Map & Transcriptional Network of Sporadic Vestibular Schwannoma

## 1. Study Framing and Context

**Disease/entity.** Sporadic (unilateral) vestibular schwannoma (VS; "acoustic neuroma"), a *benign* Schwann-cell tumor of the vestibular division of CN VIII arising in the cerebellopontine angle (CPA). Accounts for 80–90% of CPA tumors and ~8–10% of all intracranial benign neoplasms. The study is explicitly **sporadic/NF2-unrelated**, with **no pre-operative chemotherapy or radiotherapy**. Specimens were resected by translabyrinthine approach.

**Cohort size and hard limitation.** n = 3 tumors (VS1, VS2, VS3) with matched preoperative imaging (Suppl. Fig. 3B). This is a small, single-benign-lesion-type cohort; no normal vestibular-nerve scRNA-seq control is generated within the paper — bulk comparators are drawn from public data (GSE141801: 36 VS + 7 normal nerve; GSE54934: 31 VS + 3 normal meningeal/nerve). All "immune infiltrate / lymphocyte" framing therefore describes an *inflammatory benign* TME, not a carcinoma microenvironment; authors repeatedly import malignancy comparisons by citation rather than demonstration.

**Sample processing / platform.** 10x Chromium Single Cell 3′ v3; ~8,000 cells/lane; NovaSeq 6000; Cell Ranger 3.1.0, GRCh38; trypan-blue viability ≈90%. QC: 500 < nFeature_RNA < 5,000; 1,000 < nCount_RNA < 20,000; mito% < 30%; hemoglobin% < 0.01%; mitochondrial and ribosomal genes removed; **scDblFinder** doublet removal; Seurat integration + PCA/UMAP/tSNE; `FindClusters` → 18 clusters. Annotation by SingleR + CellMarker DB + literature markers (`FindAllMarkers`, only.pos, min.pct 0.25). Downstream: AddModuleScore (Hallmark, M1/M2 module scores), PROGENy, GSVA 1.34.0, clusterProfiler/goProfiler 3.14.3, DoRothea TF activity, SCENIC-style regulatory inference for macrophages, Monocle-style pseudotime for Schwann cells, CellPhoneDB (default parameters, p<0.05), cBioPortal, BiNGO 3.0.3.

**Reported cell counts — internal inconsistency (flag).** 32,011 raw cells → **22,309 high-quality cells** after QC + doublet removal. Two conflicting variants appear in the manuscript: "9,877 cell transcripts / 22,309 genes" in one passage and "224,309 cells" in a figure legend. **22,309 is the defensible primary number**; the 224,309 figure-legend value is almost certainly an OCR/label duplication artifact.

**Global composition (22,309 cells, 18 clusters, 6 cell types).**
- Myeloid: **55.10%** (clusters 1–5, 11; ~12,283 cells)
- Lymphocytes (T/NK + B): **~16.2%** T/NK plus ~1% B (CD79A+)
- Schwann cells: clusters 0, 9, 10, 16
- Fibroblast/CAF-like: **5.53%**
- Endothelial: 279 cells (**1.30%**)

Per-tumor composition (Fig 1C): VS1 = 53% myeloid / 20% Schwann / 17% T / 7% fibroblast / 2% endothelial / 1% B; VS2 = 77% myeloid / 8% Schwann / 13% T / 0% fibroblast / 1% endothelial / 1% B; VS3 = 43% myeloid / 30% Schwann / 17% T / 7% fibroblast / 2% endothelial / 1% B. **No sample-driven clustering** after integration — cell composition similar across VS1–VS3 (batch correction judged successful).

**Cross-compartment structure.** Pairwise cell-type correlation (Fig 1D) shows the stromal/vascular/Schwann axis co-varying tightly — Schwann–fibroblast 0.9, Schwann–endothelial 0.85, Schwann–B 0.7, Schwann–T 0.5 — while **myeloid is negatively correlated with all others (−0.7 to −0.9)**, i.e. the myeloid compartment is transcriptionally antithetical to the stromal block. GO enrichment (Fig 1F): Schwann = glial differentiation/gliogenesis/axonogenesis/myelination/ensheathment (p≈0.002); fibroblast + endothelial + Schwann shared = ECM organization, extracellular structure organization, cell–substrate adhesion, ameboidal/epithelial/tissue migration, endothelium development/differentiation; myeloid = neutrophil activation/degranulation, leukocyte cell–cell adhesion, ossification; T/B = SRP-dependent cotranslational protein targeting to membrane / protein targeting to ER (highest in B, ~0.4–0.5). GSVA of DEGs is enriched in asthma, autoimmune thyroid disease and rheumatoid arthritis — i.e. a chronic inflammatory/disease-pathway signature rather than a neoplastic one.

## 2. Schwann Cell Compartment (6 subgroups: SC-C1 … SC-C6)

**Label inconsistency (flag).** SC-C5 is variously written SC-C5_Myelin / SC-C5 / "SCC5"; SC-C6 = SC-C6_FBXW7. Figure 2B violin summary: SC-C1 = high L-CAM/NCAM, low GFAP/AQP4, low HLA-C/HLA-DR, low KCNJ10/GJB1/MBP; SC-C5_Myelin = high KCNJ10/GJB1/MBP, low L-CAM.

- **SC-C1 & SC-C3 — antigen-presentation/dedifferentiation axis.** HLA-DPB1, HLA-DRA and S100A6 high; GSVA enriched in hematopoiesis (i.e. a Schwann cell subpopulation co-opting MHC-II/leukocyte-like transcription). SC-C3 is additionally enriched in **MAPK signaling**, which the authors read as a dedifferentiation/transdifferentiation program (c-Jun/p38MAPK, the injury-response axis linked to demyelination/inflammation) and hypothesize to contribute to tumor vascular proliferation. SC-C3 also has the highest **FOS/JUNB** among SC subsets. IFI27 is high in SC-C1/2/3/6 and low in SC-C4/C5.
- **SC-C4 — chemokine-high subset.** Chemokine activity GO; CCL5 and FBXW7 scatter/dot plots show SC-C4 and SC-C6 at higher relative expression (~0.5).
- **SC-C5_Myelin — myelinating / axon-support state.** Myelination, promotion of damaged-neuron survival and axon regeneration; expresses the **non-dense myelin markers NCMAP and PRX**; MT-ATP6 and IFI27 also expressed (IFI27 being lupus-associated — a cited analogy, not evidence). Mostly **G2 phase** (active proliferation), and shows the highest activity of many TFs (NR2C2, TBP, USF1, E2F4, MYC, CREB3, SP1, NR2F1, BACH2, CREM, TEAD4, ZKSCAN1, PKNOX1, PRDM14, GABPA, ZNF384, MYOD1, KLF4, NFE2, ELF1, KLF1); SOX10-positive (shared with SC-C3). **Flag:** FOXA2 is claimed high in C5 in the text but scores low in the DoRothea heatmap — a text/figure discrepancy.
- **SC-C6_FBXW7 — DNA-damage-repair / ubiquitin-ligase state.** Uniquely positive for **FBXW7** (SCF-type ubiquitin-ligase substrate-recognition factor targeting cyclin E, c-MYC, c-JUN, Notch for proteasomal degradation; mutated/deleted in ovarian, breast and colorectal cancer). SC-C6 is uniquely positive on GSVA for mismatch repair, base excision repair, nucleotide excision repair and ABC transporters (negative in SC-C1/C2/C4). High TF activity: ETV4, NR2C2, TBP, USF1, E2F4, MYC, CREB3, SP1, NFE2, KLF4.
- **Pseudotime (Monocle-style).** **SC-C5_Myelin and SC-C6 sit at the origin** of the Schwann-cell trajectory with three divergent branches, and are proposed as the differentiation-competent/progenitor-like pole; the authors interpret them as cells maintaining normal vestibular-nerve myelin sheath biology. States 1–8 segregate onto specific branches (State1 upper-left, State5 right, State7 lower-left, State8 left, State4 bottom, State3 lower-right). All subclassifications of this trajectory (FBXW7 uniqueness, NCMAP/PRX non-dense myelin, PKNOX1) lack wet-lab functional validation.

External anchoring cited for the Schwann axis: FBXW7 loss permits myelinating Schwann cells to ensheath multiple axons (Harty 2019); ERK/MAPK-driven Schwann cell plasticity (Napoli 2012; Newbern 2011).

## 3. Myeloid Compartment (3 subgroups; intermediate monocytes re-subclustered into 4)

Three primary myeloid subgroups were resolved — **dendritic cells (mDC)**, **classical monocytes**, **intermediate monocytes**. Markers used for myeloid identity overall: LYZ, CD14.

- **mDC.** CLEC9A, TXNIP, AREG (classical markers); FCER1A ~1.0, RPS14/RPL13/BTG1/CCL4/CCL3L/CCL3 ~0.2; EGFR ~0.2; S100A8/S100A9/VCAN/FCN1/S100A10 low; PLAUR low.
- **Classical monocytes.** S100A8, S100A9, VCAN, FCN1, S100A10 and PLAUR all ~1.0; BTG1/RPL13 high; CCL4/CCL3L/CCL3 strongly negative (≈ −0.5 to −0.8). **Highest PI3K/AKT pathway score (0.6)** — proliferation/anti-apoptosis/chemoresistance axis (the PI3K/AKT–MDR link is imported by citation).
- **Intermediate monocytes.** CCL4, CCL3L, CCL3, CCL2 and EGFR all ~1.0; FCER1A −1.0; **highest NF-κB (0.6), TNFα (0.5), TGFβ (0.4), androgen (0.4)**, with hypoxia/EGFR/WNT/p53 (0.3), JAK-STAT (0.2), TRAIL/estrogen (0.2). The authors propose NF-κB-high intermediate monocytes drive p75NTR-dependent Schwann-cell survival plus an HGF/c-Met autocrine loop, MMP-2/-9/-14, COX-2, IL-1, IL-6, TNFα and STAT1. **Explicit caveat:** the authors themselves are unsure whether this is a genuine cluster or a *transition state* between classical and non-classical monocytes.
- **GSEA of differential myeloid genes.** Top pathways = cytokine–cytokine receptor interaction, chemokine signaling, viral protein–cytokine/receptor interaction — i.e. an activated inflammatory state.

**Intermediate-monocyte re-clustering (2,322 cells → 4 groups, re-annotated "monocyte-derived macrophages 1–4", MdM1–MdM4).**

- **MdM1.** CCL4L2/CCL4 chemokine axis, IL1B high; GO = cell chemotaxis, lymphocyte chemotaxis/migration, cellular response to IL-1, chemokine-mediated signaling (all p = 0.002).
- **MdM2.** Mitotic spindle organization/assembly, receptor-mediated endocytosis, negative regulation of ERK1/ERK2 cascade; high TF activity: STAT5A, STAT5B, NR5A1, GLI2, THAP11, FOXJ2, TEAD1, MAFG, POU5F1, BHLHE40, HNF1A, BACH1, HNF4G, RFX5, USF1, USF2, KLF5, NFE2L2, NR1H3, NR2C2.
- **MdM3.** **GPNMB, HLA-DRB5, HLA-DRB6 (MHC-II-high)** → antigen presentation to CD8 T cells; GO = synapse pruning, complement activation and its regulation, cell-junction disassembly, platelet degranulation.
- **MdM4.** High HLA class II; GO = neutrophil activation/degranulation/neutrophil-mediated immunity, lipid catabolic process; high TFs MYC, ETV4, E2F4, TP53, HIF1A, PPARG, EGR1, SP1, CEBPD, BACH1, USF1, USF2. (USF1–lncRNA HAS2-AS1 glioma-invasion link is cited, not shown here.)

**M1/M2 module scores.** AddModuleScore (Hallmark + M1/M2 up/down sets) is used to argue that intermediate monocytes differentiate toward M1 and M2 macrophages. The "M2" state is described as highly encoding MHC class I/II and secreting IL-10/TGFβ (T-cell suppression, tumor proliferation, angiogenesis). Authors also import the nerve-bridge literature: macrophages release VEGF-A to guide migrating Schwann cells and axons (Cattin 2022). The paper acknowledges (by citation of Nahrendorf & Swirski 2016) that the M1/M2 binary has been superseded by a **network model** of macrophage function — so the M1/M2 scoring is reported as a heuristic, not a validated polarization axis.

## 4. Lymphocyte Compartment (T/NK + B; Supplementary-level resolution)

Four T/NK subgroups (all supplementary): **CD4 T** (ISG15, IFI6 — interferon-stimulated-like), **CD8 T** (GZMK), **NK** (GNLY), **CD8+ naive** (IL7R). **CD8 T is the dominant immune lineage** across all three tumors. T/NK overall ≈12.8–16.2% of total cells; B cells (~1%, CD79A+) are the smallest compartment (CD79a as B-lineage marker in paraffin tissue per Mason 1995).

## 5. Fibroblast / CAF-Like Stroma (FB-C1, FB-C2)

Markers: COL1A1, COL1A2 (plus the broader VS fibroblast signature DCN/LUM/CYP1B1/OGN in the wider KB).

- **FB-C1 and FB-C2 are the principal CXCL senders of the tumor.** FB-C1 has the broadest output: to CD8 T, CD8 naive, CD4 T, B, NK, mDC, classical and intermediate monocytes (weights high across nearly all recipients). FB-C2 is medium-to-high, peaking toward CD8 T and classical monocytes. Intermediate monocytes are the other heavy CXCL sender. Other strong edges: FB–myeloid (thickest link in the global communication graph), myeloid–Schwann, myeloid–endothelial, FB–Schwann.
- **Signaling-role matrix (Fig 4G).** FB-C2 high for MIF, GALE, ANNEXIN, COMPLEMENT, CCL21, CCL20, PDGF/PDGFB/PDGFRB, CHEMERIN (ADIPOQ), TREM2, CALCR, BMP3, WNT. FB-C1 medium-high for GAS6 and ANO6PT. Classical monocytes high for CD74, SDC1, SELE, RESISTIN, GAS, RPS, IL1R2, LIGHT, TNFSF13B. CD8 naive high for GAS/RPS/SELE; NK high for GAS/RPS/IL1R2; B cell medium IL1R2/RESISTIN/GAS6.
- **Conclusion (bounded).** Fibroblasts regulate the immune microenvironment via the CXCL pathway and are hypothesized pro-malignant/angiogenic — but the authors concede the tissue is a *benign* tumor, with all invasion/metastasis comparisons imported from citations. The vascular-permeability/growth link (antisense of vascular permeability correlating with VS growth) and anti-VEGF (bevacizumab) relevance come from the cited literature, not this dataset.

## 6. Ligand–Receptor Inference (CellPhoneDB, p<0.05; CD8 T as sender, Fig 4L)

- **ANXA1–FPR1:** the strongest detected signal, CD8 T → classical monocytes (p<0.01); also high to intermediate monocytes and FB-C2. (ANXA1 = Ca²⁺-dependent phospholipid-binding protein; authors gesture at malignancy and the COVID-19 cytokine-storm analogy by citation only.)
- **CCL5–CCR1:** high, CD8 T → classical monocytes, intermediate monocytes, FB-C1.
- **CCL2–CCR2:** CD8 T → classical monocytes.
- **MIF–(CD74+CXCR4):** high to classical/intermediate monocytes and FB-C2; MIF–(CD74+CD44) medium/high.
- **IFNG–(IFNGR1+IFNGR2):** medium to monocytes/mDC; low to FB-C1/FB-C2.
- **TNFSF14–TNFRSF14 / TNFSF14–LTBR:** p<0.01, minimal weight, broad across monocytes/mDC/FB-C1/FB-C2.
- **GZMA–F2R and GZMA–PARD3:** CD8 T → FB-C2 (medium).
- **GRN–SORT1:** CD8 T → intermediate monocytes (minimal).
- **IL16–CD4:** low to monocytes, minimal to FB-C1.

## 7. Cross-Dataset DEGs, Hub Genes and IHC Validation

**GEO-verified DEG intersection.** |log₂FC| > 1, adj. P < 0.05 across three datasets: **131 overlapping DEGs** (own scRNA-seq DEGs ∩ GSE141801 [2,711 DEGs] ∩ GSE54934 [795 DEGs]). Venn structure: GSE141801-only 1,739; own-only 1,095; GSE54934-only 361; GSE141801 ∩ own 594; GSE141801 ∩ GSE54934 247; own ∩ GSE54934 56; all three **131**.

**Module scoring of the 131 DEGs.** Highest in myeloid (median ~0.2) and Schwann (~0.1); low in T and B (negative medians); fibroblast/endothelial ~0.05. An alternative scoring (Fig 5C) shows high in Schwann (1.1), myeloid (1.2), fibroblast (1.0), endothelial (1.0), B (0.9) and near-zero in T (0.0) — the robust, repeated finding is **T-cell restriction of low module score**.

**Functional annotation of the 131 DEGs.** BP = protein activation cascade, complement activation, defense response, mitotic cell cycle/cell-cycle process. MF = carbohydrate binding, oxidoreductase activity, mannose binding, scavenger receptor activity, monosaccharide binding. CC = extracellular region, membrane attack complex, chromosomes. KEGG: upregulated = signal receptor pathway, MHC class II; downregulated = cell phagocytosis, glycolysis/gluconeogenesis, metabolic pathways. Other enriched: complement and coagulation cascades, *Staphylococcus aureus* infection, myelin structure formation, MHC class II receptor activity/activation; BP hub themes = intestinal IgA network, lipid metabolism, brain development.

**Three hub genes (network degree 10).**
- **HLA-DPB1** — MHC class II; partner cluster HLA-DMA/DPA1/DPB1/DMB.
- **VSIG4** — partners TLR1, CSF1R, TREM2, TLR7, IRF8, CYBB, CX3CR1, CD86, CD4, LY86, FCGR3A, MS4A6A, C1QA, C1QB, C3AR1, CD14 — a macrophage/complement module.
- **TGFBR1** — network with MET, LAMC1, CAV1, COL1A1 (CAV1 as hub).

**IHC validation (FFPE, Envision 2-step, EDTA 100 °C 20 min; Abcam rabbit EPR11226 for HLA-DPB1, EPR22576-70 for VSIG4; two blinded pathologists).** Widespread brown HLA-DPB1 staining; VSIG4 staining resolves distinct high- vs low-expression areas. Both are proposed as **candidate biomarkers and potential therapeutic targets** in sporadic VS. Biological rationale for VSIG4 (cited, not shown here): expressed on M2 macrophages/TAMs; binds CD8 T-cell ligand and inhibits T-cell cytotoxicity; VSIG4 blockade relieves inhibition, repolarizes M2→M1, stimulates CD8 T proliferation; associated with lung cancer and poor prognosis in high-grade glioma.

## 8. Supplementary Validation (Suppl. Fig. 3)

Three patients (n = 3): (A) clinical information, (B) preoperative radiologic imaging, (C) **expression level of three target genes** in the patient samples. The specific gene identities are not named in the retrieved text and the assay is not systematically quantified. This is a small-n confirmation panel, not cohort-level validation. Key biological themes imported by the reference list (not primary data): TAM-driven inflammatory/vascular-permeability niche correlating with VS growth; VSIG4⁺ immunosuppressive macrophage axis (Nlrp3/IL-1β suppression); CSF, M-CSF and IL-34 as growth biomarkers; COX-2 associated with proliferation and extension; Schwann-cell ERK-driven plasticity; ERK/FBXW7 control of myelination.

## 9. Evidence-Quality Ledger (what must be carried as caveats)

1. **n = 3 tumors**, benign lesion, no in-study normal nerve control; all "malignancy" framing is imported.
2. **Cell count internally inconsistent** — 22,309 (primary), "9,877"/"224,309" (contradictory passages); report 22,309.
3. **Label inconsistency** for SC-C5/SC-C5_Myelin/"SCC5"; SC-C6 = SC-C6_FBXW7.
4. **FOXA2 TF-activity text/figure contradiction** (text high in C5, heatmap low).
5. **Intermediate monocyte status uncertain** — authors explicitly raise the "distinct cluster vs transition state" question.
6. **M1/M2 scoring is heuristic** — authors cite the network model superseding the M1/M2 binary.
7. **Zero wet-lab functional validation** of FBXW7, NCMAP, PKNOX1, the MAPK dedifferentiation program, or the intermediate-monocyte state; authors state functional experiments are still required.
8. **CellPhoneDB edges** are inference-only (permutation p<0.05) and mostly low-to-medium weights; ANXA1–FPR1 is the single strongest edge and is heavily over-interpreted via COVID-19/cancer analogy.
9. **VSIG4/HLA-DPB1 IHC** = two blinded pathologists, semi-quantitative visual description; no cohort-level quantification, no survival analysis.

---

```json entity-manifest
[
  {
    "type": "cell_identity",
    "id": "schwann_sc1_sc3_hla_dpb1_dra_antigen_presentation",
    "action": "create",
    "title": "Vestibular Schwannoma Schwann Cell Subgroup SC-C1/SC-C3 — HLA-DPB1+ HLA-DRA+ S100A6+ MHC-II-Expressing Antigen-Presentation-Like State (SC-C3 additionally MAPK-enriched, FOS/JUNB-high)",
    "cl_id": "CL:0002573",
    "parent": "schwann_cell",
    "notes": "Chu 2022 VS scRNA-seq; 6 SC subgroups. SC-C1 = high L-CAM/NCAM, low GFAP/AQP4, low KCNJ10/GJB1/MBP, low HLA-C, IFI27; SC-C3 = MAPK signaling GSVA, highest FOS/JUNB among SC subsets, SOX10+. Both HLA-DPB1/HLA-DRA/S100A6-high with hematopoiesis GSVA — Schwann cells co-opting MHC-II/leukocyte transcription. Dedifferentiation/transdifferentiation axis hypothesized to contribute to tumor vascular proliferation. No functional validation (authors state wet-lab experiments still needed)."
  },
  {
    "type": "cell_identity",
    "id": "schwann_sc4_ccr5_ccl5_chemokine_high",
    "action": "create",
    "title": "Vestibular Schwannoma Schwann Cell Subgroup SC-C4 — Chemokine-Activity-High State (CCL5+; IFI27-low)",
    "cl_id": "CL:0002573",
    "parent": "schwann_cell",
    "notes": "Chu 2022 VS; SC-C4 is the chemokine-activity GO-enriched Schwann subgroup, IFI27-low/lowest, high relative CCL5 (~0.5) by dot/violin. Shares high relative FBXW7-like expression with SC-C6. Resolution is supplementary-level; no wet-lab validation."
  },
  {
    "type": "cell_identity",
    "id": "schwann_sc5_myelin_ncmap_prx_myelinating",
    "action": "create",
    "title": "Vestibular Schwannoma Schwann Cell Subgroup SC-C5_Myelin — KCNJ10+ GJB1+ MBP+ NCMAP+ PRX+ Non-Dense-Myelin Myelinating State (G2-phase-enriched, TF activity highest, pseudotime origin; SOX10+)",
    "cl_id": "CL:0002573",
    "parent": "schwann_cell",
    "notes": "Chu 2022 VS; SC-C5_Myelin = KCNJ10/GJB1/MBP-high, L-CAM-low, non-dense myelin markers NCMAP + PRX, MT-ATP6 and IFI27 positive, SOX10+, mostly G2 phase. Highest DoRothea TF activity of any SC subgroup (NR2C2, TBP, USF1, E2F4, MYC, CREB3, SP1, NR2F1, BACH2, CREM, TEAD4, ZKSCAN1, PKNOX1, PRDM14, GABPA, ZNF384, MYOD1, KLF4, NFE2, ELF1, KLF1). Pseudotime origin with SC-C6 → proposed differentiation-competent pole maintaining normal vestibular-nerve myelin biology. Label written inconsistently as SC-C5 / SCC5. FOXA2 text-high vs heatmap-low discrepancy."
  },
  {
    "type": "cell_identity",
    "id": "schwann_sc6_fbxw7_dna_damage_repair_state",
    "action": "create",
    "title": "Vestibular Schwannoma Schwann Cell Subgroup SC-C6_FBXW7 — FBXW7+ SCF-Ubiquitin-Ligase State with Unique DNA-Damage-Repair GSVA (MMR/BER/NER, ABC Transporters; pseudotime origin)",
    "cl_id": "CL:0002573",
    "parent": "schwann_cell",
    "notes": "Chu 2022 VS; SC-C6 uniquely expresses FBXW7 (SCF-type substrate recognition; targets cyclin E, c-MYC, c-JUN, Notch) and is uniquely GSVA-positive for mismatch repair, base excision repair, nucleotide excision repair, ABC transporters (negative in SC-C1/C2/C4). High TF activity ETV4, NR2C2, TBP, USF1, E2F4, MYC, CREB3, SP1, NFE2, KLF4. Shares pseudotime origin with SC-C5_Myelin. Cited anchor: Fbxw7 loss → myelinating Schwann cells ensheath multiple axons (Harty 2019). No functional validation in this paper."
  },
  {
    "type": "cell_identity",
    "id": "vs_mdc_clec9a_txnip_areg_dendritic",
    "action": "create",
    "title": "Vestibular Schwannoma Dendritic Cell (mDC) — CLEC9A+ TXNIP+ AREG+ FCER1A-high, FCGR1A/S100A8/9-low",
    "cl_id": "CL:0000990",
    "parent": "dendritic_cell",
    "notes": "Chu 2022 VS myeloid subgroup 1 of 3. CLEC9A, TXNIP, AREG classical markers; FCER1A ~1.0; RPS14/RPL13/BTG1/CCL4/CCL3L/CCL3 ~0.2; EGFR ~0.2; S100A8/S100A9/VCAN/FCN1/S100A10 low; PLAUR low. CellPhoneDB: FB-C2/classical-monocyte MIF-CD74+CXCR4 sender edge only medium; IFNG-IFNGR medium to mDC. 3-tumor cohort."
  },
  {
    "type": "cell_identity",
    "id": "vs_classical_monocyte_s100a8_vcan_fcn1_pi3k_high",
    "action": "create",
    "title": "Vestibular Schwannoma Classical Monocyte — S100A8+ S100A9+ VCAN+ FCN1+ S100A10+ PLAUR+; Highest PI3K/AKT Score; CCL3/CCL4-Negative",
    "cl_id": "CL:0000576",
    "parent": "monocyte",
    "notes": "Chu 2022 VS myeloid subgroup; myeloid is 55.1% of 22,309 high-quality cells across 3 tumors. S100A8/S100A9/VCAN/FCN1/S100A10/PLAUR ~1.0; BTG1/RPL13 high; CCL4/CCL3L/CCL3 negative (−0.5 to −0.8). Highest PROGENy PI3K/AKT score (0.6) — proliferation/anti-apoptosis/chemoresistance axis (MDR link imported by citation). Primary recipient of CD8 T ANXA1-FPR1, CCL5-CCR1, CCL2-CCR2 CellPhoneDB edges."
  },
  {
    "type": "cell_identity",
    "id": "vs_intermediate_monocyte_ccl4_ccl3_ccr2_nfkb_high",
    "action": "create",
    "title": "Vestibular Schwannoma Intermediate Monocyte — CCL4+ CCL3/CCL3L+ CCL2+ EGFR+ FCER1A−; Highest NF-κB/TNFα/TGFβ Pathway Scores; Identity as Distinct Cluster vs Transition State Explicitly Uncertain",
    "cl_id": "CL:0000576",
    "parent": "monocyte",
    "notes": "Chu 2022 VS myeloid subgroup (2,322 cells re-subclustered into MdM1-4). CCL4/CCL3L/CCL3/CCL2/EGFR ~1.0; FCER1A −1.0. Highest NF-κB (0.6), TNFα (0.5), TGFβ (0.4), androgen (0.4); hypoxia/EGFR/WNT/p53 (0.3), JAK-STAT (0.2), TRAIL/estrogen (0.2). Proposed NF-κB-high program driving p75NTR-dependent Schwann cell survival, HGF/c-Met autocrine loop, MMP-2/-9/-14, COX-2, IL-1, IL-6, TNFα, STAT1 — all hypothesis-level. AUTHOR CAVEAT: uncertain whether a distinct cluster or a transition between classical and non-classical monocytes. Major CXCL sender; heaviest weighted communication link in the graph is FB-myeloid."
  },
  {
    "type": "cell_identity",
    "id": "vs_monocyte_derived_macrophage_mdm1_ccl4_il1b_chemotaxis",
    "action": "create",
    "title": "Monocyte-Derived Macrophage MdM1 — CCL4L2+ CCL4+ IL1B-high Chemotaxis / Lymphocyte-Migration State",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Chu 2022 VS intermediate-monocyte re-cluster (2,322 cells → MdM1-4, annotated 'monocyte-derived macrophages 1-4'). GO: cell chemotaxis, lymphocyte chemotaxis/migration, cellular response to IL-1, chemokine-mediated signaling — all p=0.002. CellPhoneDB recipient: ANXA1-FPR1 high, CCL5-CCR1 high, MIF-CD74+CXCR4 high."
  },
  {
    "type": "cell_identity",
    "id": "vs_monocyte_derived_macrophage_mdm3_gpnmb_mhc2_antigen_presentation",
    "action": "create",
    "title": "Monocyte-Derived Macrophage MdM3 — GPNMB+ HLA-DRB5+ HLA-DRB6+ MHC-Class-II-High Antigen-Presentation State (Complement Activation, Synapse Pruning)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Chu 2022 VS MdM3: GPNMB, HLA-DRB5, HLA-DRB6 (MHC-II-high) — authors conclude increased MHC-II in MdM3/MdM4 represents an activated macrophage state with tumor-antigen-presentation capacity (hypothesis). GO: synapse pruning, complement activation and regulation, cell junction disassembly, platelet degranulation. MdM4 companion state is HLA-class-II-high with neutrophil-activation/lipid-catabolic GO and MYC/ETV4/E2F4/TP53/HIF1A/PPARG/EGR1/SP1/CEBPD/BACH1/USF1/USF2 TF activity."
  },
  {
    "type": "cell_identity",
    "id": "vs_fibroblast_fbc1_cxcl_sender_broadest_output",
    "action": "create",
    "title": "Vestibular Schwannoma Fibroblast FB-C1 — Principal Broadest CXCL Sender (CD8 T, CD8 naive, CD4 T, B, NK, mDC, classical/intermediate monocyte recipients; GAS6+ ANO6PT+)",
    "cl_id": "CL:0000057",
    "parent": "vs_fibroblast_sc_niche_stromal",
    "notes": "Chu 2022 VS fibroblast/CAF-like compartment (5.53% of cells; FB-C1, FB-C2). FB-C1 has high CellPhoneDB weights toward nearly all immune recipients and is the principal CXCL sender; signaling-role matrix medium-high for GAS6 and ANO6PT. Fibroblast-myeloid is the strongest weighted global link; fibroblasts carry the broadest intercellular interaction network overall. Benign tumor: pro-malignant/angiogenic interpretation is hypothesized, not demonstrated."
  },
  {
    "type": "cell_identity",
    "id": "vs_fibroblast_fbc2_mif_complement_ccl21_pdgf_wnt",
    "action": "create",
    "title": "Vestibular Schwannoma Fibroblast FB-C2 — MIF+ COMPLEMENT+ CCL21+ CCL20+ PDGF/PDGFRB+ ADIPOQ(CHEMERIN)+ TREM2+ CALCR+ BMP3+ WNT+ Sender",
    "cl_id": "CL:0000057",
    "parent": "vs_fibroblast_sc_niche_stromal",
    "notes": "Chu 2022 VS FB-C2. High signaling-role for MIF, GALE, ANNEXIN, COMPLEMENT, CCL21, CCL20, PDGF/PDGFB/PDGFRB, CHEMERIN (ADIPOQ), TREM2, CALCR, BMP3, WNT. CellPhoneDB weights medium-to-high, peaking toward CD8 T and classical monocytes; also recipient of GZMA-F2R and GZMA-PARD3 from CD8 T (medium) and MIF-CD74+CXCR4 (high)."
  },
  {
    "type": "cell_identity",
    "id": "vs_cd8_t_gzmk_dominant_immune_lineage",
    "action": "create",
    "title": "Vestibular Schwannoma CD8+ T Cell — GZMK+ Dominant Immune Lineage (largest lymphocyte population across all 3 tumors; 12.8–16.2% of total cells)",
    "cl_id": "CL:0000625",
    "parent": "cd8_t_cell",
    "notes": "Chu 2022 VS lymphocyte compartment (supplementary resolution): CD4 T = ISG15/IFI6 (interferon-stimulated-like); CD8 T = GZMK (dominant, ~17% T fraction in VS1 and VS3, 13% VS2); NK = GNLY; CD8 naive = IL7R; B = CD79A (~1%). CD8 T is the CellPhoneDB 'sender' used for all reported L-R pairs (ANXA1-FPR1 max to classical monocytes p<0.01; CCL5-CCR1; CCL2-CCR2; MIF; IFNG; TNFSF14; GZMA-F2R/PARD3; GRN-SORT1; IL16-CD4). The 131-DEG module score is near-zero/negative in T cells."
  },
  {
    "type": "cell_identity",
    "id": "vs_myeloid_complement_tlr_csf1r_module_hub_vsig4",
    "action": "create",
    "title": "VSIG4-High Myeloid / Macrophage Module in Vestibular Schwannoma — VSIG4 Partner Network TLR1 CSF1R TREM2 TLR7 IRF8 CYBB CX3CR1 CD86 CD4 LY86 FCGR3A MS4A6A C1QA C1QB C3AR1 CD14 (IHC-Validated High/Low Regions)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Chu 2022 hub gene (network degree 10) validated by IHC (Abcam EPR22576-70) with distinct high- vs low-expression areas, scoring by two blinded pathologists. Functions as a macrophage/complement restriction-point module. Biological rationale imported by citation: VSIG4 on M2/TAMs binds a CD8 T-cell ligand to inhibit cytotoxicity; blockade repolarizes M2->M1 and stimulates CD8 proliferation (Liao 2014; Xu 2015 glioma). Semiquantitative IHC only; no cohort quantification or survival analysis."
  },
  {
    "type": "cell_identity",
    "id": "vs_mhc2_hla_dpb1_antigen_presentation_hub",
    "action": "create",
    "title": "Vestibular Schwannoma MHC-Class-II / HLA-DPB1 Hub Module — HLA-DMA DPA1 DPB1 DMB Partner Cluster (degree-10 hub; widespread IHC positivity)",
    "cl_id": "CL:0000990",
    "parent": "dendritic_cell",
    "notes": "Chu 2022 second hub gene (degree 10): HLA-DPB1 with HLA-DMA/DPA1/DPB1/DMB partners. IHC (Abcam EPR11226) shows widespread brown staining in FFPE VS sections. Expressed highest in Schwann SC-C1/SC-C3, MdM3/MdM4 macrophages, and mDC. Proposed candidate biomarker/therapeutic target in sporadic VS."
  },
  {
    "type": "feature",
    "id": "vs_131_deg_cross_dataset_module_matrix_and_myeloid_complement_hubs",
    "action": "create",
    "title": "VS 131 Overlapping DEG Module (own scRNA-seq ∩ GSE141801 ∩ GSE54934; complement activation, MHC class II, mitotic cycle, scavenger receptor, mannose binding) with T-Cell-Low Module Score and 3 Hub Genes",
    "cl_id": "null",
    "parent": "null",
    "notes": "Venn: GSE141801 2,711 DEGs, own 1,095, GSE54934 795; all-three intersection = 131 (|log2FC|>1, adj P<0.05). Module score highest in myeloid (~0.2) and Schwann (~0.1), negative median in T/B; Fig 5C alt scoring high in Schwann 1.1 / myeloid 1.2 / fibroblast 1.0 / endothelial 1.0 / B 0.9 / T 0.0 — robust recurring finding = T-cell restriction. GO BP: protein activation cascade, complement activation, defense response, mitotic cell cycle; MF carbohydrate/mannose binding, oxidoreductase, scavenger receptor; CC extracellular region + membrane attack complex. KEGG up: signal receptor pathway, MHC class II; down: phagocytosis, glycolysis, metabolic pathways. Hubs: HLA-DPB1, VSIG4, TGFBR1 (CAV1)."
  },
  {
    "type": "feature",
    "id": "vs_schwann_fbxw7_proteasomal_degradation_dna_repair_axis",
    "action": "create",
    "title": "FBXW7–SCF Proteasomal Degradation / DNA-Repair Axis in Vestibular Schwannoma (SC-C6 unique FBXW7 + MMR/BER/NER/ABC-transporter GSVA; FBXW7 targets cyclin E, c-MYC, c-JUN, Notch)",
    "cl_id": "null",
    "parent": "null",
    "notes": "Chu 2022 SC-C6_FBXW7 state descriptor. Cited anchor: Fbxw7 deletion permits myelinating Schwann cells to ensheath multiple axons (Harty 2019); FBXW7 mutated/deleted in ovarian, breast, colorectal cancer. SC-C6 is uniquely GSVA-positive for mismatch repair, base excision repair, nucleotide excision repair, ABC transporters; negative in SC-C1/C2/C4. No functional validation in this paper — authors explicitly call for experiments ."
  },
  {
    "type": "feature",
    "id": "vs_cxcl_chemokine_axis_fibroblast_to_immune_sender_matrix",
    "action": "create",
    "title": "Vestibular Schwannoma CXCL/CCL Communication Axis — Fibroblasts (FB-C1/FB-C2) and Intermediate Monocytes as Principal Senders to CD8 T/CD4 T/Naive CD8/B/NK/cDC/Classical Monocyte Recipients; ANXA1–FPR1 Strongest Edge",
    "cl_id": "null",
    "parent": "null",
    "notes": "Chu 2022 CellPhoneDB (default, p<0.05). FB-C1 broadest output, high weight across nearly all recipients; FB-C2 medium-high peaking on CD8 T + classical monocytes; intermediate monocytes heavy CXCL sender. Strongest edge = CD8 T ANXA1-FPR1 → classical monocytes (p<0.01), also high to intermediate monocytes and FB-C2 (COVID-19 cytokine-storm and malignancy analogies are cited, not shown). CCL5-CCR1 (classical/intermediate mono, FB-C1), CCL2-CCR2 (classical mono), MIF-(CD74+CXCR4) high, MIF-(CD74+CD44) med/high, IFNG-(IFNGR1+IFNGR2) med to myelo+cDC, TNFSF14-TNFRSF14/LTBR p<0.01 minimal weight, GZMA-F2R/PARD3 to FB-C2, GRN-SORT1 minimal, IL16-CD4 minimal."
  },
  {
    "type": "context",
    "id": "chu2022_sporadic_vestibular_schwannoma_scrna_3tumor",
    "action": "create",
    "title": "Sporadic Vestibular Schwannoma 3-Tumor 10x Chromium scRNA-seq Atlas (Chu 2022; 32,011 raw → 22,309 high-quality cells, 18 clusters, 6 cell types; no normal vestibular nerve control; GSE141801/GSE54934 bulk comparators)",
    "cl_id": "null",
    "parent": "null",
    "notes": "Benign CPA tumor, NF2-unrelated, no prior chemo/radiotherapy; translabyrinthine resection. 10x 3' v3, ~8,000 cells/lane, NovaSeq 6000, Cell Ranger 3.1.0, GRCh38, viability ~90%. QC 500<nFeature<5,000; 1,000<nCount<20,000; mito%<30%; hb%<0.01%; mito+ribo genes removed; scDblFinder; Seurat; FindAllMarkers only.pos min.pct 0.25; SingleR + CellMarker. Proportions: myeloid 55.10%, T/NK ~16.2%, fibroblast 5.53%, endothelial 1.30% (279), Schwann + B remainder. INTERNAL INCONSISTENCY: cell number reported as 22,309 / 9,877 / 224,309 in different passages — use 22,309. No sample-driven clustering; per-tumor composition similar. GSVA enriched in asthma, autoimmune thyroid disease, rheumatoid arthritis. Myeloid negatively correlated with all other compartments (−0.7 to −0.9); Schwann-fibroblast 0.9, Schwann-endothelial 0.85. Limits: n=3, benign lesion, no own normal nerve scRNA control, no functional validation; Suppl Fig 3 = 3-patient clinical/imaging + 3-gene expression."
  },
  {
    "type": "assay",
    "id": "scrna_10x_3p_vs_qc_scdblfinder_progeny_dorothea_workflow",
    "action": "create",
    "title": "VS scRNA-seq Analysis Pipeline — scDblFinder Doublet Removal + Seurat Integration + AddModuleScore/PROGENy/GSVA + DoRothea TF Activity + Monocle Pseudotime + CellPhoneDB",
    "cl_id": "null",
    "parent": "null",
    "notes": "Chu 2022 computational stack: scDblFinder; Seurat (PCA/UMAP/tSNE, FindClusters → 18 clusters, FindAllMarkers only.pos min.pct 0.25); SingleR + CellMarker DB annotation; AddModuleScore (Hallmark, M1/M2 up-down gene sets); PROGENy pathway activity; GSVA 1.34.0 (MSigDB); clusterProfiler/goProfiler 3.14.3; DoRothea TF activity; SCENIC-type regulatory inference for macrophages; Monocle-style pseudotime for Schwann cells; CellPhoneDB default parameters p<0.05; cBioPortal + BiNGO 3.0.3 network/BP. Flag: text/figure-scored TF contradictions (FOXA2 in SC-C5) and cell-count discrepancies."
  }
]
```