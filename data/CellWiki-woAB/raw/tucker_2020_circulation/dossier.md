# Tucker et al. (2020) — *Transcriptional and Cellular Diversity of the Human Heart* (Circulation)

## 1. Study Design & Technical Framework

**Cohort.** Seven deceased, neurologically-declared organ donors (4 female, 3 male) with no structural heart disease. Myocardium was sampled from the **lateral wall of all four chambers** (LA, RA, LV, RV), arrested with ice-cold crystalloid cardioplegia and cryopreserved within 4 h (MAGNet protocol). This is the first chamber-stratified adult human heart nuclear atlas of its scale and the reference companion to Litviňuková 2020 and Hocker 2021.

**Assay.** Single-nucleus RNA-seq (10x Genomics 3′ v2). Of 56 generated libraries, 44 passed QC → **287,269 nuclei**. Pipeline: CellRanger 2.1.1 → **CellBender v0.1** (background/ambient removal) → **scVI** integration → scanpy/Seurat → Louvain at resolution 1.0 → 17 clusters collapsing to **9 major cell types** with >20 subclusters. Marker thresholds: AUC >0.70 and avg lnFC >0.60 globally; AUC >0.65 and lnFC >0.50 for subclusters; fallback markers required ≥5% expression with PPV50 >0.90.

**Explicit caveats (author-declared).**
- 3′ poly-A capture systematically under-reads non-polyadenylated transcripts.
- Clusters 5 and 12, plus subclusters **CM-S5** and **EC-S5**, were flagged as **cytoplasmic fragments** (mature-mRNA- and mt-gene-enriched) and excluded — a distinct failure mode from doublets, attributable to nuclear isolation of damaged myocytes.
- **Ambient/cytoplasmic spillover** produces mis-assigned chamber-restricted transcripts: e.g. *NPPA* detected in FB-S2, *VWF* in P-S2.
- Sex analysis is underpowered (4F/3M); rare cell types underpowered for DE; AUC does not imply absence in other cell types.

## 2. The Nine Major Cell Types

**Cardiomyocytes (~35.9% of post-QC nuclei; TTN+, MYH7+).** Atrial CM (cluster 3 / CM-S1) segregate cleanly from ventricular on *NPPA* (AUC 0.91), *MYL7* (0.93), *MYH6* (0.96). Ventricular CM occupy clusters 4, 6, 15 — split, which precluded detection of a single pan-ventricular marker at global level. **CM-S4 (≈cluster 15)** is defined by *ANKRD1* (AUC 0.82) and *KCP* (PPV50 0.91) and is 73% derived from the RV of a single donor (P1708), consistent with subclinical remodeling/stress rather than a canonical chamber identity.

**Fibroblasts (~32.4%; clusters 1, 2, 14; DCN+, ELN+, ABCA6/8/9).** Interstitial by DCN in-situ. Three subclusters carry distinct biology: **FB-S2** (NPPA-enriched — resolved as ambiguous/contamination), **FB-S3** (*NOX4* AUC 0.70, *IGF1* 0.69 — fibrosis-associated), and **FB-S4 (=cluster 14)** (*ADAMTS4*, *VCAN*, *AXL*, each AUC 0.69) — a pro-fibrotic/remodeling state that is organ-wide interstitial by RNA-ISH but shows **no enrichment for POSTN, MYH11, FAP, CHAD or COMP**. This is a critical negative result: it defines a **non-canonical fibroblast activation state** that would be mislabeled "myofibroblast" by any POSTN/FAP-based scheme.

**Pericytes (cluster 7; PDGFRB AUC 0.75).** Abundant in small-vessel niches. **P-S2** carries *VWF* (AUC 0.77) — endothelial-like, flagged as possible doublet or cytoplasmic contamination. KIT signal is weak and does not indicate a cardiac progenitor pool.

**Vascular smooth muscle (cluster 13; MYH11 AUC 0.89).** MYH11-low vascular vs high-resistance vessels; LMOD1 marks the population (see eQTL section).

**Endothelial cells (clusters 9, 10; VWF AUC 0.88/0.77, PECAM1 0.71/0.81).** **L-EC (subcluster 4)** is lymphatic: *PROX1* (PPV50 0.95), *FLT4* (0.91), *PDPN* (0.94). **EC-S2** (*BMX* 0.65 + *NPR3* 0.65) matches mouse adult endocardial signature. **EC-3 is 88.2% right atrium.** Because biopsies contained no large vessels, this dataset **cannot resolve arterial/venous endothelium** — a limitation explicitly acknowledged and later addressed by Litviňuková/Hocker.

**Macrophages (cluster 8; CD163 0.84, MRC1 0.85, COLEC12 0.72, MARCH1 0.72, SLC11A1/NRAMP1 0.74).** Cardiac-resident phenotype. **M-S1** (RBPJ 0.85, F13A1 0.84) is M2-like. **M-S2** (COL23A1 0.65) is **94.0% right atrial** — the clearest chamber-imprinted immune subcluster in the heart.

**Lymphocytes / T / mast (cluster 17; CD2 PPV50 0.99, CD69 0.99, TRAT1 0.98, PTPRC 0.77, SKAP1 0.77, CD53 0.91).** **LC-S2 = mast cells** (*TPSB2*, *TPSAB1*, *MS4A2*, *KIT*). KIT is confined to mast cells — no progenitor/CM-precursor co-expression — and appears in only 0.4% of endothelial cells at >1 transcript. This is a **direct negative control** against KIT-based cardiac progenitor claims.

**Adipocytes (cluster 11; epicardial; CIDEC 0.72, PLIN5 0.78, ADIPOQ AUC 0.82 ~65% of adipocyte nuclei vs 0.3% elsewhere, TRHDE 0.76, IGF1 0.76).** Lipid/fatty-acid GO, endocrine-like. Epicardially localized because myocardium was adiposity-free except RV of donor P1723. *CD96* (0.73), a T/NK marker, is unexpectedly adipocyte-expressed.

**Neuronal cells (cluster 16; the intrinsic cardiac autonomic network).** *NRXN1* (AUC 0.91), *NRXN3* (0.87), *NCAM2* (0.73), *SCN7A* (0.74), *ADGRB3* (0.72), *SHISA9* (0.72). Present in all four chambers — a within-tissue brain-like transcriptional module in an ostensibly "non-neural" organ.

## 3. Chamber-Specific Transcriptomics — Reading the Asymmetry

**CM atrial vs ventricular: 2,300 DEGs.** Ventricular *HEY2* (ES 3.75, P=1.5e-27) and *MYH7* (1.83); atrial *NPPA* (6.89) and *MYL4* (4.23). Pairwise contrasts reveal a striking asymmetry: **LA vs LV = 2,058 DEGs but LV vs RV = only 24**. RA vs RV = 1,134; LA vs RA = 248. The ventricles are transcriptionally near-symmetric while atrial chambers diverge strongly.

**Chamber-restricted cardiomyocyte genes** — the most actionable finding for single-cell annotation of cardiac disease:
- **PITX2** in 2.3% of LA CM (<0.05% elsewhere) — left-atrial identity; the PITX2 locus is the canonical AF GWAS gene.
- **HCN4** in 4.3% of RA CM (~1% ventricle, <0.5% LA) — SAN-like/pacing bias of the right atrium.
- **HAMP** (18.3%) and **SLC5A12** (5.8%) predominantly RA.

**Opposite-direction genes** — *MYOT* and *TNNT1* are enriched in **both RV and LA**, i.e. the contrast direction flips between RA-vs-RV and LA-vs-LV. These are sarcomeric, arguing for a real trabecular/pressure-geometry component rather than a chamber-label artifact.

**Non-myocyte chamber specificity is graded:** fibroblasts 765 DEGs > endothelial 354 (of which 220 are driven by L-vs-R) > macrophages 320 > pericytes 125. **RA is the most divergent chamber across lineages.** Direction-flipping genes recur outside CM: fibroblast *CILP* and *ITGBL1* (LA+ RV−) and endothelial *ZNF385D* reverse sign between the atrial and ventricular contrasts — a caution for any chamber-DE analysis that assumes sign-stability.

## 4. Sex-Specific Expression

Autosomal sex DEGs are few and concentrated in cardiomyocytes (6) and fibroblasts (4). Total including chrX/Y: CM 17, fibroblasts 10, macrophages 3, endothelium 2, pericytes 0. Hormone-linked candidates include **CRISPLD2** (progesterone-inducible) and **UGT2B4** (estrogen metabolism). **NEB** is male-biased in LV (ES 1.54, P=1.73e-6); **ZNF827** is female-biased, maximal in RA (ES 1.31, P=2.12e-6), and lies near a **CAD GWAS locus** — linking a cardiac sex-biased expression difference to coronary disease risk.

## 5. Human Genetics & Druggable Genome Integration

**Mendelian disease genes.** >25% of relevant disease genes are enriched in cardiomyocytes at AUC >0.70: **17/75 arrhythmia** genes and **27/106 cardiomyopathy** genes (P<0.0001). Non-myocyte exceptions are informative: **ABCC9** (DCM) maps to pericytes; **LAMA4** (DCM) maps to adipocytes (AUC 0.79) — both mechanistically expected given ABCC9/K-ATP channel and laminin-α4 vascular roles. ~Half of Mendelian heart-disease genes are not robustly expressed in healthy adult heart, a base-rate constraint on any "cardiac gene = cardiomyocyte gene" heuristic.

**LD score regression heritability enrichment** (cell-type-assigned gene sets):
| Trait | Enriched cell type | P |
|---|---|---|
| PR interval | Cardiomyocyte | 1.4e-5 |
| QT interval | Cardiomyocyte | 2.3e-4 |
| Atrial fibrillation | Cardiomyocyte | 0.007 |
| Myocardial infarction | **Pericyte** | **0.001** |
| LDL cholesterol | **Adipocyte** | **0.004** |

The pericyte-MI and adipocyte-LDL signals are the two non-obvious results — heritability for coronary phenotypes localizes outside the myocyte.

**Tissue eQTL intersection** provides cell-type localization for GWAS-adjacent genes: in LV, **PDZRN3→CM** (AUC 0.88), **SLC35F1→neuronal** (0.71), **C6orf106→adipocytes** (0.70), **LMOD1→VSMC** (0.74); in LA the same **PDZRN3** maps to **adipocytes** (0.76), plus **CASQ2→CM** (0.74) and **SYNE2→endothelial** (0.74). PDZRN3's chamber-dependent cell-type attribution is a textbook illustration that eQTL cell-type mapping is tissue-region-specific.

**Druggable genome.** Of 1,420 tier-1 druggable genes, 53 are selective in at least one major cell type (AUC >0.70): **adipocytes 17, cardiomyocytes 14, fibroblasts 9**. Cardiomyocyte-selective targets include **CACNA1C** (calcium-channel blockers) and **PDE3A** (inamrinone) — i.e. the classical inotropes are precisely the myocyte-restricted druggable channel/enzyme set, validating the assignment logic.

## 6. Synthesis & KB Integration Notes

1. **Chamber is a first-class axis.** LV vs RV is nearly symmetric (24 DEGs) while LA vs LV is not (2,058). Any cross-atlas cardiac integration must stratify by chamber or risk conflating atrial identity with disease state.
2. **FB-S4 redefines cardiac fibroblast activation.** VCAN/ADAMTS4/AXL-positive, POSTN/FAP/COMP-negative — this state is now represented in the KB as `cardiac_activated_fibroblast_fb4_postn` but the Tucker FB-S4 non-canonical state is distinct by marker profile and warrants its own curated note.
3. **Cytoplasmic-fragment exclusion** is a cardiac snRNA-seq–specific artifact class (CM-S5, EC-S5) distinct from heterotypic doublets and ambient contamination; it should be catalogued alongside the dissociation-stress and ambient-RNA features.
4. **Negative controls.** KIT restricted to mast cells (refuting cardiac KIT+ progenitor claims); EC-3 88.2% RA; M-S2 94.0% RA — chamber-imprinted subclusters.
5. **New cell identities** requiring creation: Tucker fibro subsets FB-S3 (NOX4/IGF1 fibrotic) and FB-S4 (ADAMTS4/VCAN/AXL non-canonical), cardiac neuronal cluster 16, epicardial adipocyte, CM-S4 ANKRD1/KCP remodeled ventricular state, EC-S2 BMX/NPR3 endocardial-like, L-EC lymphatic (existing LYVE1/PROX1 model can be extended — but Tucker used PROX1/FLT4/PDPN, not LYVE1, so a distinct PROX1/FLT4/PDPN lymphatic EC entry is justified), and M-S2 COL23A1 right-atrial macrophage.

```json entity-manifest
[
  {"type": "context", "id": "tucker2020_human_heart_chamber_snrna_atlas", "action": "create", "title": "Adult Human Heart Chamber-Stratified snRNA-seq Atlas (Tucker 2020; 287,269 nuclei, 4 chambers, 7 donors)", "cl_id": null, "parent": null, "notes": "44 of 56 10x 3' v2 libraries; CellRanger 2.1.1 + CellBender v0.1 + scVI; Louvain res 1.0 -> 17 clusters, 9 major cell types, >20 subclusters; cytoplasmic-fragment clusters 5/12, CM-S5, EC-S5 excluded; lateral wall of LA/RA/LV/RV."},
  {"type": "cell_identity", "id": "cardiac_fibroblast_fb3_nox4_igf1", "action": "create", "title": "Cardiac Fibroblast FB-S3 — NOX4+ IGF1+ Fibrosis-Associated State (Tucker 2020)", "cl_id": "CL:0000057", "parent": "fibroblast", "notes": "NOX4 AUC 0.70, IGF1 0.69; within DCN+/ELN+/ABCA6/8/9+ interstitial fibroblast clusters 1/2/14; distinct from POSTN+ FB4 myofibroblast axis."},
  {"type": "cell_identity", "id": "cardiac_fibroblast_fb4_adamts4_vcan_noncanonical_activation", "action": "create", "title": "Cardiac Fibroblast FB-S4 (cluster 14) — ADAMTS4+ VCAN+ AXL+ Non-Canonical Activation State (POSTN/FAP/COMP-Negative)", "cl_id": "CL:0000057", "parent": "fibroblast", "notes": "ADAMTS4 0.69, VCAN 0.69, AXL 0.69; organ-wide interstitial by RNA-ISH; NO enrichment of POSTN, MYH11, FAP, CHAD, COMP -> redefines cardiac fibroblast activation outside the canonical myofibroblast marker set."},
  {"type": "cell_identity", "id": "cardiac_neuronal_autonomic_cluster_nrxn1_ncam2", "action": "create", "title": "Intrinsic Cardiac Autonomic Neuronal Cell (NRXN1+ NRXN3+ NCAM2+ SCN7A+ ADGRB3+ SHISA9+; all four chambers)", "cl_id": "CL:0000540", "parent": "neuron", "notes": "Cluster 16 of Tucker 2020; NRXN1 AUC 0.91, NRXN3 0.87, NCAM2 0.73, SCN7A 0.74, ADGRB3 0.72, SHISA9 0.72; intrinsic cardiac autonomic network, present in all chambers; brain-like synaptic transcript module in myocardium."},
  {"type": "cell_identity", "id": "cardiac_epicardial_adipocyte_cidec_plin5_adipoq", "action": "create", "title": "Epicardial Cardiac Adipocyte (CIDEC+ PLIN5+ ADIPOQ+ TRHDE+ IGF1+; lipid/FA metabolism, endocrine-like)", "cl_id": "CL:0000448", "parent": "fibroblast", "notes": "Cluster 11; CIDEC AUC 0.72, PLIN5 0.78, ADIPOQ AUC 0.82 (~65% of adipocyte nuclei vs 0.3% elsewhere), TRHDE 0.76, IGF1 0.76, unexpected CD96 0.73; epicardial localization (myocardium adiposity-free except RV donor P1723); LDL-cholesterol heritability enrichment (P=0.004); LAMA4 (DCM) maps here (AUC 0.79)."},
  {"type": "cell_identity", "id": "ventricular_cardiomyocyte_cms4_ankrd1_kcp_remodeled", "action": "create", "title": "Ventricular Cardiomyocyte CM-S4 (cluster 15) — ANKRD1+ KCP+ Remodeled/Stress State (73% RV donor P1708)", "cl_id": "CL:0000746", "parent": "ventricular_cardiomyocyte", "notes": "ANKRD1 AUC 0.82, KCP PPV50 0.91; single-donor-dominated (P1708 RV) — subclinical remodeling/pathology rather than canonical chamber identity; caution as disease-state proxy."},
  {"type": "cell_identity", "id": "cardiac_endocardial_ec_bmx_npr3_ecs2", "action": "create", "title": "Cardiac Endocardial-Like Endothelial Subcluster EC-S2 (BMX+ NPR3+; mouse endocardium-matched)", "cl_id": "CL:0000115", "parent": "endothelial_cell", "notes": "BMX AUC 0.65 (arterial) + NPR3 0.65 (mouse adult endocardium signature) -> likely endocardial subset; note Tucker biopsies lack large vessels so arterial/venous endothelium is NOT resolved."},
  {"type": "cell_identity", "id": "cardiac_lymphatic_ec_prox1_flt4_pdpn_tucker", "action": "create", "title": "Cardiac Lymphatic Endothelial Cell L-EC (PROX1+ FLT4+ PDPN+; subgroup 4)", "cl_id": "CL:0002138", "parent": "endothelial_cell", "notes": "PROX1 PPV50 0.95, FLT4 0.91, PDPN 0.94; defined without LYVE1 in this dataset — complements the LYVE1/PROX1/CCL21 lymphatic entry."},
  {"type": "cell_identity", "id": "cardiac_macrophage_ms2_col23a1_right_atrial", "action": "create", "title": "Right-Atrial-Biased Cardiac Macrophage M-S2 (COL23A1+; 94.0% Right Atrial)", "cl_id": "CL:0000235", "parent": "macrophage", "notes": "COL23A1 AUC 0.65; 94.0% of M-S2 nuclei from right atrium — clearest chamber-imprinted immune subcluster in the human heart; contrast with M-S1 RBPJ/F13A1 M2-like resident state."},
  {"type": "cell_identity", "id": "cardiac_resident_macrophage_ms1_rbpj_f13a1", "action": "create", "title": "Cardiac-Resident Macrophage M-S1 (CD163+ MRC1+ RBPJ+ F13A1+; M2-like) — Tucker cluster 8", "cl_id": "CL:0000235", "parent": "macrophage", "notes": "RBPJ AUC 0.85, F13A1 0.84; parent cluster 8 markers CD163 0.84, MRC1 0.85, COLEC12 0.72, MARCH1 0.72, SLC11A1/NRAMP1 0.74."},
  {"type": "feature", "id": "cytoplasmic_fragment_artifact_cardiac_snrna", "action": "create", "title": "Cytoplasmic-Fragment Artifact in Cardiac snRNA-seq (clusters 5/12, CM-S5, EC-S5; mature-mRNA + mt-gene enriched)", "cl_id": null, "parent": null, "notes": "Distinct from heterotypic doublets and ambient RNA: enriched for mature poly-A mRNA and mitochondrial genes, depleted for nascent/intronic reads; excluded clusters must be removed rather than merged — an artifact class specific to nuclear isolation of damaged myocytes."},
  {"type": "feature", "id": "cardiac_chamber_transcriptional_asymmetry_lv_rv_symmetry", "action": "create", "title": "Cardiac Chamber Transcriptional Asymmetry — LA vs LV 2,058 DEGs but LV vs RV only 24 (RA most divergent across all lineages)", "cl_id": null, "parent": null, "notes": "CM atria-vs-ventricle 2,300 DEGs (HEY2 ES 3.75 P=1.5e-27, MYH7 1.83; NPPA 6.89, MYL4 4.23); RA vs RV 1,134; LA vs RA 248; non-CM DEGs: fibroblast 765 > endothelial 354 (220 L-vs-R) > macrophage 320 > pericyte 125; direction-flipping genes CILP/ITGBL1 (fibroblast, LA+ RV-) and ZNF385D (endothelial) invert sign between atrial and ventricular contrasts."},
  {"type": "feature", "id": "cardiac_chamber_restricted_cm_genes_pitx2_hcn4_hamp", "action": "create", "title": "Chamber-Restricted Cardiomyocyte Genes — PITX2 (2.3% LA), HCN4 (4.3% RA), HAMP (18.3% RA), SLC5A12 (5.8% RA)", "cl_id": null, "parent": null, "notes": "PITX2 <0.05% of CM in other chambers (AF GWAS locus); HCN4 ~1% ventricle, <0.5% LA; opposite-direction sarcomeric MYOT/TNNT1 enriched in RV and LA."},
  {"type": "feature", "id": "cardiac_sex_specific_expression_neb_znf827_crispld2", "action": "create", "title": "Cardiac Sex-Specific Expression — Male-biased LV NEB (ES 1.54, P=1.73e-6); Female-biased RA ZNF827 (ES 1.31, P=2.12e-6, near CAD GWAS locus); CRISPLD2/UGT2B4 hormone-linked", "cl_id": null, "parent": null, "notes": "Autosomal sex DEGs: CM 6, fibroblast 4 (total incl. chrX/Y: CM 17, FB 10, macrophage 3, endothelium 2, pericyte 0); underpowered (4F/3M)."},
  {"type": "feature", "id": "cardiac_celltype_heritability_enrichment_ldsc_pericyte_mi_adipocyte_ldl", "action": "create", "title": "Cardiac Cell-Type Heritability Enrichment (LDSC) — CM for PR/QT/AF; Pericyte for MI (P=0.001); Adipocyte for LDL (P=0.004)", "cl_id": null, "parent": null, "notes": "CM: PR P=1.4e-5, QT 2.3e-4, AF 0.007; Mendelian genes >25% CM-enriched (17/75 arrhythmia, 27/106 cardiomyopathy, P<0.0001); non-CM exceptions ABCC9->pericyte, LAMA4->adipocyte (AUC 0.79); eQTL cell-type mapping: PDZRN3->CM in LV (0.88) but ->adipocyte in LA (0.76), SLC35F1->neuronal, C6orf106->adipocyte, LMOD1->VSMC, CASQ2->CM, SYNE2->endothelial; 53/1,420 tier-1 druggable genes selective (adipocyte 17, CM 14, fibroblast 9; CACNA1C and PDE3A CM-selective)."},
  {"type": "assay", "id": "cellbender_ambient_background_removal_cardiac_snrna", "action": "create", "title": "CellBender v0.1 Background/Ambient Removal Pipeline with scVI Integration (Tucker 2020 cardiac snRNA-seq)", "cl_id": null, "parent": null, "notes": "44 of 56 10x 3' v2 libraries, 287,269 nuclei; CellRanger 2.1.1 -> CellBender v0.1 -> scVI -> scanpy/Seurat -> Louvain res 1.0; marker criteria AUC >0.70 / lnFC >0.60 (global) and AUC >0.65 / 0.50 (subclusters), fallback PPV50 >0.90 at >=5% expression."},
  {"type": "feature", "id": "cardiac_kit_restriction_to_mast_cells_negative_control", "action": "create", "title": "KIT Is Confined to Mast Cells in Adult Human Heart — Negative Control Against KIT+ Cardiac Progenitor Claims", "cl_id": null, "parent": null, "notes": "LC-S2 mast cells TPSB2/TPSAB1/MS4A2/KIT; no progenitor or CM-precursor co-expression; KIT >1 transcript in only 0.4% of endothelial cells."}
]
```