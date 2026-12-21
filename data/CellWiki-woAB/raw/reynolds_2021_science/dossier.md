# Dossier: Reynolds et al. 2021 — Developmental Cell Programs Co-Opted in Inflammatory Skin Disease

**Reference:** Reynolds, G., et al. (2021). *Developmental cell programs are co-opted in inflammatory skin disease.* Science. DOI: 10.1126/science.aba6500. IF 44.7.

---

## 1. Study Design & Scope

A paired **adult + fetal skin** single-cell atlas designed to test whether adult inflammatory skin disease (atopic dermatitis [AD], psoriasis) reactivates developmental (fetal) transcriptional programs.

- **Scale:** 528,253 cells across n=19 donors.
- **Platforms (dual):** 10x Genomics droplet 3′ scRNA-seq (~3,000 genes/cell; FACS-enriched epidermis + dermis) **plus** Smart-seq2 plate-based full-length scRNA-seq (~6,000 genes/cell) on a **CD45+HLA-DR+ myeloid gate**.
- **Tissue handling:** 200 µm mammoplasty skin punches; epidermis/dermis enzymatically separated; **contiguous FACS gates** used to minimize cell loss.
- **Fetal comparator:** 7–10 PCW skin (first-trimester).
- **QC:** cells with <200 genes or >20% mitochondrial reads excluded; doublets removed. Integration by **BBKNN** (Scanpy) → Leiden clustering → **34 cell states**.
- **Trajectories / interactions:** PAGA, force-directed graphs, Monocle; cross-dataset integration via Seurat `TransferAnchors`; conserved markers via `FindConservedMarkers` (negative-binomial, p<0.05); **CellPhoneDB** ligand–receptor inference.
- **Validations:** CyTOF (CD8A, CD163, CD14, CCR7; n=4 donors), **AutoGeneS** deconvolution of bulk RNA-seq (GSE121212), IHC (F13A, ACKR1, CD31), whole-mount immunofluorescence, flow cytometry, scRNA-seq TCR clonotyping.

**Stated caveats:** (i) interfollicular mammoplasty skin sampled only to the top reticular dermis → hair-follicle/appendageal cells **not** adequately profiled; (ii) dissociation protocol alters gene expression (stress genes; conclusions retained after removal of a dissociation-stress module); (iii) FACS/surface markers inadequately resolve mononuclear-phagocyte (MP) heterogeneity; (iv) fetal comparison window is narrow (7–10 PCW).

---

## 2. Cell Types & States

### 2.1 Epidermal Keratinocytes
Four principal states plus a novel inflammatory differentiated state:

| State | Defining markers | Notes |
|---|---|---|
| **Undifferentiated / basal** | KRT5, KRT14, TP63, ITGA6, CAV1/2, PPP3CA | Enriched in **CD49f^hi** FACS gate. Undifferentiated lesional AD/psoriasis show **↓CAV1/2, KRT14, DUSP10** and **↑FOS, JUNB, CDKN1A, MAFB** |
| **Proliferating** | CDK1, PCNA; KRT1/KRT10-low | ↑ in AD non-lesional (p=6.5×10⁻¹⁰) and psoriasis lesional (p=8.1×10⁻¹⁴) |
| **Differentiated** | KRT1, KRT10, CNFN, FLG, IVL | Terminal differentiation; enriched in AD/psoriasis lesional |
| **Differentiated KC\*** (inflammatory) | low TP63/ITGA6 and low KRT1/KRT10; **ICAM1, TNF, CCL20, NIPAL4, SPINK5** | Expanded in psoriasis (NL p=2.3×10⁻²; lesional p=1.5×10⁻⁴) |

**Two basal→differentiated trajectories:** one **lamellar-body–high** (ABCA12, CKAP4, CLIP1, NIPAL4, SLC27A4, TGM1 — ichthyosis-associated), marked by **IRF1**; a second **LB-low**, marked by **SOX9**.

**Fetal epidermis:** simple-epithelium keratins **KRT8/18/19**; little/no congenital-ichthyosis genes or LOR/FLG/IVL → molecular disease onset only after **~10 PCW**.

**Lesional differentiated KCs** additionally express alarmins **S100A7/8/9**, serpins **SERPINB4/13**, and IFN-response **IFI27/IFITM1**.

### 2.2 T & Innate Lymphoid Cells
- Canonical: **Tc** (CD8A/B+), **Th** (CD4+, CD40LG+), **Treg** (FOXP3+, TIGIT+, CTLA4+).
- **ILCs** (all CD161/KLRB1+, CD3^−/CD3G^−): ILC1/3 (plastic, overlapping), **ILC2** (IL7R+, PTGDR2+, GATA3+; most distinct), ILC1/NK (overlapping), **NK** (KLRD1+, GNLY+, PRF1+, GZMB+, FCGR3A+).
- **Fetal (7–10 PCW):** lymphoid compartment predominantly **ILCs** (prior to thymus/BM/spleen); fetal NK ↑GZMM, GZMK; fetal ILCs IL7R+, RORC+, KIT+ → resemble adult ILC3.
- **Epidermal T cells:** ↑RGS1, PPP1R15A (tissue residency), CD44, ID2 (Tem), TNFRSF18 (activation), CD96, TSC22D3, DUSP4 (inhibitory) → resident-memory poised but constrained.
- **Dermal T cells:** ↑IFITM1, IFI6, LY6E (ISGs); transcriptionally closer to blood; dermal Tregs high **SELL/CD62L** (mRNA + protein).

**Disease-skewed T-cell states:**
- **AD:** **Tc IL13/IL22** (IL13+, IL22+, IFNG+; AREG+, RGS1+, NR4A1/2+, ID2+, PRDM1+, MAP3K8+, DUSP2+) — dominant in **dermis** of lesional AD (p=0.04 vs NL).
- **Psoriasis:** **Tc17/Th17** (IL17A+, IL17F+, IFNG+, IL22+, IL26+, KLRB1+, RBPJ+, CXCL13+) — dominant in **epidermis** of lesional psoriasis (p<0.001).

**Clonality:** shared clones between lesional and non-lesional within donors (p<0.01); Tc IL13/IL22 and Tc17/Th17 show **highest clonality, lowest diversity** (p<0.05). Clonal lesional T cells ↑CD63, TNFRSF18, JAML (co-stim) and EVL, LAT, LCK, JAK1 (TCR signalling).

### 2.3 Mononuclear Phagocytes — 14 States
- **Mac1** (CD68+): **C1QB+, C1QC+, CD163+, MARCO+** — **↓** in AD lesional (p=5.4×10⁻³) and psoriasis lesional (p=3.3×10⁻⁵).
- **Mac2** (naming marker **F13A1+**): **NR4A1+, NR4A2+, KLF4+** — **aligns most closely with fetal macrophages**; **↑** in AD (NL p=6.3×10⁻³; L p=6.0×10⁻⁵) and psoriasis lesional (p=1.4×10⁻⁶). Validated in situ by **F13A IHC**; **declines 12 weeks post-methotrexate in parallel with ↓EASI**.
- **DC1, DC2, Langerhans cells (LC)** present by **7 PCW** (pre-bone-marrow haematopoiesis); macrophages are dominant MP in 1st trimester.
- **LCs:** fetal LCs enriched for C1QC, FCGR2A, CTSB and correlate poorly with adult LCs → consistent with yolk-sac / fetal-liver origin vs BM-HSC origin in adults.
- **LC1:** highest cell-cycle gene enrichment; **Langerin+CD1a^lo CD11c^lo** gate; Ki67+Langerin+ **↑** in AD/psoriasis epidermis.
- **Migratory DC state (moDC3, LC4, Mig. DC):** CD83+, CCR7+, LAMP3+, CD40+, CD86+, CD274+, IDO1+, CD200+, PDCD1LG2+, SOCS1+, FSCN1+, PLGRKT+, TRAF1+, BCL2A1+, CFLAR+, REL+ — loses subset-identity genes; signature conserved in mouse dermal DC2/splenic DC1 and across tonsillitis, ascites, lung cancer, RA, and fetal thymic medullary DC.
- **Epidermal HLA-DR+CD1a−Lang−CD11c+CD1c+ cells** are predominantly **moDCs** (T-cell stimulatory, HIV-transmitting).

### 2.4 Fibroblasts
- **Fb1** (dominant), **Fb2**, **Fb3**: MMP2+, COL1A1+, COL1A2+, **NT5E (CD73)+**.
- Fetal fibroblasts express **Fb2-like** genes (COL1A1, COL1A2, COL6A1) → ECM remodelling/maintenance.
- **Fb2** significantly enriched in AD and psoriasis (lesional and non-lesional); ↑**CXCL12, CCL19**.

### 2.5 Endothelium
- **Lymphatic (LYVE1+, PDPN+):** **LE1** (CCL21^hi, PDPN^lo; CAVIN2+, CCND1+; initial afferent lymphatics) vs **LE2** (PDPN^hi; collecting lymphatics).
- **Vascular (PECAM1/CD31+):** VE1, VE2, **VE3** (~2% of ECs) — **SNCG (γ-synuclein)+, ACKR1^hi** (venular capillary marker), IL6+, IL33+, SELE+, ICAM1+ → post-capillary venular / **HEV-like**. SNCG+PECAM1+ distended superficial dermal vessels in situ.
- **VE3 expansion:** AD NL (p=1.3×10⁻²) / L (p=1.5×10⁻⁴); psoriasis NL (p=1.3×10⁻³) / L (p=6.2×10⁻⁹). Validated by **ACKR1 IHC** (AD p=3.0×10⁻⁵; psoriasis p=2.4×10⁻¹³ vs healthy), flow cytometry in psoriasis, and bulk deconvolution; **reduced 12 weeks post-methotrexate** (p=5.0×10⁻²).
- **Fetal skin VE** aligns transcriptionally with **adult VE3** and expresses leukocyte adhesion/trafficking genes.

### 2.6 Other
Melanocytes; Schwann cells (proportionally increased in adult vs fetal).

---

## 3. Central Thesis — Co-Opted Developmental Cell Programs

**Two cell states — Mac2 (F13A1+ NR4A1/2+ KLF4+) and VE3 (SNCG+ ACKR1^hi IL6+ IL33+ SELE+ ICAM1+)** — are the recurrent, disease-expanded states that transcriptionally re-express fetal programs:

| Pair | Conserved gene module | Shared functional content |
|---|---|---|
| **Mac2 ↔ fetal macrophages** | **91 genes** | Stress (HSPA1A/B, DNAJB1, JUN, FOSB), chemotaxis (CCL3/4), angiogenic/angiopoietin (EGR1, PTGS2, SOCS3, IL6) |
| **VE3 ↔ fetal VE** | **112 genes** | Same GO themes |

**Enriched GO terms (both pairs):** regulation of angiogenesis, leukocyte chemotaxis, TGFβ signalling, leukocyte adhesion, T-cell activation, IL-8 response.

Mac2 and VE3 are the **only** skin states significantly enriched for these leukocyte-migration programs. **CellPhoneDB** predicts enhanced **VE3–Mac2–lymphocyte** interactions (ACKR1 on VE3 ↔ CXCL8/IL-8 on Mac2), confirmed in situ by close F13A+/ACKR1+/CD31+ apposition in AD and psoriasis → a paracrine axis for lymphocyte recruitment.

**Clinical-resolution tracking:** both Mac2 and VE3 **decline in parallel with EASI improvement 12 weeks after methotrexate** — linking the developmentally derived inflammatory module to disease activity.

---

## 4. Assays & Methods Catalogue (detailed)

- **10x Genomics 3′ scRNA-seq** — droplet, FACS-enriched epidermis/dermis.
- **Smart-seq2** — plate-based full-length on CD45+HLA-DR+ myeloid gate.
- **Contiguous FACS gating** of epidermis/dermis (minimize loss).
- **BBKNN** integration (Scanpy, patient as batch key).
- **Leiden** clustering → 34 states.
- **PAGA / force-directed graph / Monocle** trajectories.
- **Seurat TransferAnchors** cross-dataset integration; **FindConservedMarkers**.
- **CellPhoneDB** ligand–receptor inference (ACKR1–CXCL8 axis).
- **AutoGeneS** bulk deconvolution (GSE121212).
- **CyTOF** (CD8A, CD163, CD14, CCR7; n=4).
- **IHC** (F13A, ACKR1, CD31), **whole-mount IF**, **flow cytometry**.
- **scRNA-seq TCR clonotyping**.

---

## 5. Schema Notes for Manifest

- **Parent anchors in KB:** keratinocytes → `epithelial_cell`; T states → `t_cell`/`cd4_t_cell`/`cd8_t_cell`; MPs → `macrophage`/`dendritic_cell`; fibroblasts → `fibroblast`; ECs → `endothelial_cell`.
- **Reuse existing KB entities where semantically identical:** `endothelial_ackr1_hev_like` is the closest existing identifier for VE3 (ACKR1+ post-capillary venule, SELP/SELE/IL33/MADCAM1+ — matches VE3's SNCG+ACKR1^hi IL6+IL33+SELE+ICAM1+ phenotype) → **update** rather than duplicate. `lamp3_dendritic_cell` (mregDC: LAMP3+ CCR7+ CD83+ CD40+) matches the Reynolds "Mig. DC/moDC3/LC4" migratory DC state → **update**.
- **New pages** for the specific Reynolds cell states (Mac2, fetal macrophage, fetal VE, keratinocyte differentiation trajectories, disease T-cell states, ILC transitions) and for the co-opted developmental-program features.

---

```json entity-manifest
[
  {
    "type": "cell_identity",
    "id": "skin_fibroblast_mmp2_col1a1_fb1",
    "action": "create",
    "title": "Skin Fibroblast Fb1 — Dominant Dermal Fibroblast (MMP2+ COL1A1+ COL1A2+ NT5E/CD73+); Fb2 (CXCL12+ CCL19+ disease-expanded) and Fb3 Subsets",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "Reynolds 2021 human skin adult+fetal atlas. Fb1 dominant; Fb2 significantly enriched in AD and psoriasis lesional+nons lesional, upregulating CXCL12 and CCL19; fetal fibroblasts express Fb2-like ECM genes (COL1A1, COL1A2, COL6A1)."
  },
  {
    "type": "cell_identity",
    "id": "skin_keratinocyte_basal_undifferentiated",
    "action": "create",
    "title": "Undifferentiated Epidermal Basal Keratinocyte (KRT5+ KRT14+ TP63+ ITGA6+ CAV1/2+ PPP3CA+; CD49fhi gate; lesional loss of CAV1/2/DUSP10, gain FOS/JUNB/CDKN1A/MAFB)",
    "cl_id": "CL:0002187",
    "parent": "epithelial_cell",
    "notes": "Reynolds 2021. Parallel 'Proliferating' (CDK1+ PCNA+, low KRT1/KRT10) and 'Differentiated' (KRT1+ KRT10+ CNFN+ FLG+ IVL+) states also defined; novel inflammatory 'Differentiated KC*' (low TP63/ITGA6, low KRT1/10, ICAM1+ TNF+ CCL20+ NIPAL4+ SPINK5+, expanded psoriasis)."
  },
  {
    "type": "cell_identity",
    "id": "skin_keratinocyte_differentiated_inflammatory_kc_star",
    "action": "create",
    "title": "Inflammatory Differentiated Keratinocyte (Differentiated KC*; low TP63/ITGA6 + ICAM1+ TNF+ CCL20+ NIPAL4+ SPINK5+; psoriasis-expanded)",
    "cl_id": "CL:0000312",
    "parent": "epithelial_cell",
    "notes": "Reynolds 2021 novel state. Expanded in psoriasis NL (p=2.3e-2) and lesional (p=1.5e-4). Lesional differentiated KCs additionally express alarmins S100A7/8/9, SERPINB4/13, IFI27/IFITM1."
  },
  {
    "type": "cell_identity",
    "id": "skin_fetal_epidermis_simple_keratin",
    "action": "create",
    "title": "First-Trimester Fetal Epidermal Keratinocyte (KRT8/18/19+ simple-epithelium keratins; no LOR/FLG/IVL or congenital-ichthyosis genes before ~10 PCW)",
    "cl_id": "CL:0002187",
    "parent": "epithelial_cell",
    "notes": "Reynolds 2021 7-10 PCW fetal comparator; molecular onset of ichthyosis-associated differentiation program occurs only after ~10 PCW."
  },
  {
    "type": "cell_identity",
    "id": "skin_t_cell_epidermal_resident_memory_poised",
    "action": "create",
    "title": "Epidermal Resident Memory-Poised T Cell (RGS1+ PPP1R15A+ CD44+ ID2+ TNFRSF18+ CD96+ TSC22D3+ DUSP4+; resident-memory program constrained)",
    "cl_id": "CL:0000905",
    "parent": "t_cell",
    "notes": "Reynolds 2021. Epidermal T cells contrasted with Dermal T cells (IFITM1+ IFI6+ LY6E+ ISG-high, transcriptionally closer to blood; dermal Tregs high SELL/CD62L)."
  },
  {
    "type": "cell_identity",
    "id": "skin_cd8_tc_il13_il22_atopic_dermatitis",
    "action": "create",
    "title": "CD8+ Tc IL13/IL22 (IL13+ IL22+ IFNG+ AREG+ RGS1+ NR4A1/2+ ID2+ PRDM1+ MAP3K8+ DUSP2+) — Atopic Dermatitis–Dominant Dermal T Cell",
    "cl_id": "CL:0000625",
    "parent": "cd8_t_cell",
    "notes": "Reynolds 2021. Dominant in lesional AD dermis (p=0.04 vs NL). Highest clonality / lowest diversity (p<0.05). Counterpart state: Tc17/Th17 (IL17A+ IL17F+ IFNG+ IL22+ IL26+ KLRB1+ RBPJ+ CXCL13+) dominant in lesional psoriasis epidermis (p<0.001)."
  },
  {
    "type": "cell_identity",
    "id": "skin_cd8_tc17_th17_psoriasis_epidermal",
    "action": "create",
    "title": "CD8+ Tc17 / Th17 (IL17A+ IL17F+ IFNG+ IL22+ IL26+ KLRB1+ RBPJ+ CXCL13+) — Psoriasis-Dominant Epidermal T Cell",
    "cl_id": "CL:0000625",
    "parent": "cd8_t_cell",
    "notes": "Reynolds 2021. Dominant in lesional psoriasis epidermis (p<0.001). Shared clones between lesional and non-lesional within donors (p<0.01); clonal lesional T cells upregulate CD63, TNFRSF18, JAML, EVL, LAT, LCK, JAK1."
  },
  {
    "type": "cell_identity",
    "id": "skin_ilc_innate_lymphoid_skin_fetal_to_adult",
    "action": "create",
    "title": "Skin Innate Lymphoid Cell (CD161/KLRB1+ CD3−); ILC2 (IL7R+ PTGDR2+ GATA3+), ILC1/3 (plastic) and NK (KLRD1+ GNLY+ PRF1+ GZMB+ FCGR3A+)",
    "cl_id": "CL:0001069",
    "parent": "immune_cell",
    "notes": "Reynolds 2021. Fetal (7-10 PCW) lymphoid compartment predominantly ILCs (pre-thymus/BM/spleen); fetal NK ↑GZMM/GZMK; fetal ILCs IL7R+ RORC+ KIT+ resembling adult ILC3 → innate→adaptive lymphoid transition during skin development."
  },
  {
    "type": "cell_identity",
    "id": "skin_macrophage_f13a1_nr4a1_mac2_lesional",
    "action": "create",
    "title": "Skin Macrophage Mac2 (F13A1+ NR4A1+ NR4A2+ KLF4+) — Lesional-Expanded, Fetal-Aligned, Methotrexate-Responsive State",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Reynolds 2021 14-state MP taxonomy. Mac2 ↑ in AD (NL p=6.3e-3, L p=6.0e-5) and psoriasis lesional (p=1.4e-6); validated by F13A IHC; declines 12 wk post-methotrexate with ↓EASI; aligns with fetal macrophages (91-gene conserved module). Contrast Mac1 (C1QB/C1QC/CD163/MARCO+, ↓ lesional)."
  },
  {
    "type": "cell_identity",
    "id": "skin_fetal_macrophage_dominant_first_trimester",
    "action": "create",
    "title": "First-Trimester Fetal Skin Macrophage (dominant MP at 7–10 PCW; C1QC+ FCGR2A+ CTSB+; aligns with adult Mac2 / F13A1+ state)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Reynolds 2021. Macrophages dominant MP in first trimester; DC1/DC2/LC already present by 7 PCW (pre-BM haematopoiesis). Fetal LCs poorly correlated with adult LCs → yolk-sac/fetal-liver origin."
  },
  {
    "type": "cell_identity",
    "id": "skin_langerhans_cell_lc1_proliferative",
    "action": "create",
    "title": "Skin Langerhans Cell LC1 — Highest Cell-Cycle Enrichment (Langerin+ CD1a-lo CD11c-lo; Ki67+Langerin+ expanded in AD/psoriasis epidermis)",
    "cl_id": "CL:0000453",
    "parent": "dendritic_cell",
    "notes": "Reynolds 2021. LC1 highest cell-cycle enrichment; Ki67+Langerin+ ↑ in AD/psoriasis epidermis. Fetal LCs enriched C1QC/FCGR2A/CTSB, correlate poorly with adult LCs."
  },
  {
    "type": "cell_identity",
    "id": "skin_epidermal_mdc_cd1a_neg_cd1c_pos",
    "action": "create",
    "title": "Epidermal HLA-DR+ CD1a− Langerin− CD11c+ CD1c+ Monocyte-Derived DC (T-cell stimulatory, HIV-transmitting)",
    "cl_id": "CL:0000990",
    "parent": "dendritic_cell",
    "notes": "Reynolds 2021. Epidermal HLA-DR+CD1a−Lang−CD11c+CD1c+ cells are predominantly moDCs."
  },
  {
    "type": "cell_identity",
    "id": "skin_lymphatic_ec_le1_le2_pdpn_lyve1",
    "action": "create",
    "title": "Skin Lymphatic Endothelial Cell — LE1 (CCL21hi PDPNlo CAVIN2+ CCND1+, initial afferent) vs LE2 (PDPNhi, collecting)",
    "cl_id": "CL:0002138",
    "parent": "endothelial_cell",
    "notes": "Reynolds 2021. LE1 = CCL21hi PDPNlo CAVIN2+ CCND1+ initial afferent lymphatics; LE2 = PDPNhi collecting lymphatics. All LYVE1+."
  },
  {
    "type": "cell_identity",
    "id": "skin_fetal_ve_developmental_endothelium",
    "action": "create",
    "title": "First-Trimester Fetal Skin Vascular Endothelium — Transcriptomically Aligned with Adult VE3 (leukocyte adhesion/trafficking gene expression)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "Reynolds 2021. Fetal skin VE aligns with adult VE3 and expresses leukocyte adhesion/trafficking genes (112-gene conserved module); forms developmental counterpart of disease-expanded ACKR1+ venular/HEV-like EC."
  },
  {
    "type": "feature",
    "id": "skin_coopted_developmental_program_mac2_ve3_leukocyte_migration",
    "action": "create",
    "title": "Co-Opted Developmental Gene Modules — Mac2↔Fetal Macrophage (91 genes) and VE3↔Fetal VE (112 genes) — Stress/Chemotaxis/Angiogenesis/Leukocyte Adhesion",
    "cl_id": null,
    "parent": null,
    "notes": "Reynolds 2021 central thesis. Conserved modules: HSPA1A/B, DNAJB1, JUN, FOSB (stress); CCL3/4 (chemotaxis); EGR1, PTGS2, SOCS3, IL6 (angiogenic/angiopoietin). GO: regulation of angiogenesis, leukocyte chemotaxis, TGFβ signaling, leukocyte adhesion, T-cell activation, IL-8 response. Mac2 and VE3 are the only skin states significantly enriched for these programs; both decline post-methotrexate in parallel with EASI improvement."
  },
  {
    "type": "feature",
    "id": "skin_ackr1_cxcl8_ve3_mac2_lymphocyte_recruitment_axis",
    "action": "create",
    "title": "VE3–Mac2–Lymphocyte Recruitment Axis (ACKR1 on VE3 ↔ CXCL8/IL-8 on Mac2; CellPhoneDB-predicted, confirmed in situ by F13A+/ACKR1+/CD31+ apposition)",
    "cl_id": null,
    "parent": null,
    "notes": "Reynolds 2021. Predicted enhanced VE3–Mac2–lymphocyte interactions in AD/psoriasis → lymphocyte recruitment. Confirmed by close F13A+/ACKR1+/CD31+ apposition in AD and psoriasis tissue."
  },
  {
    "type": "feature",
    "id": "skin_basal_keratinocyte_dual_differentiation_trajectories_irf1_sox9",
    "action": "create",
    "title": "Basal Keratinocyte Dual Differentiation Trajectories — Lamellar-Body–High (IRF1; ABCA12/CKAP4/CLIP1/NIPAL4/SLC27A4/TGM1) vs LB-Low (SOX9)",
    "cl_id": null,
    "parent": null,
    "notes": "Reynolds 2021. Two differentiation trajectories from basal keratinocytes: LB-high marked by IRF1 (ichthyosis-associated genes) and LB-low marked by SOX9."
  },
  {
    "type": "feature",
    "id": "skin_disease_resolution_mac2_ve3_methotrexate_tracking",
    "action": "create",
    "title": "Post-Methotrexate Disease Resolution Tracking — Mac2 and VE3 Decline in Parallel with EASI Improvement (12 weeks)",
    "cl_id": null,
    "parent": null,
    "notes": "Reynolds 2021. Mac2 (F13A1+) and VE3 (ACKR1+) both decline 12 weeks post-methotrexate in parallel with EASI improvement (VE3 reduction p=5.0e-2); links developmentally derived inflammatory states to disease activity."
  },
  {
    "type": "feature",
    "id": "skin_t_cell_clonality_shared_lesional_nonlesional",
    "action": "create",
    "title": "Lesional–Non-Lesional Shared T-Cell Clonotypes (p<0.01; Tc IL13/IL22 and Tc17/Th17 highest clonality, lowest diversity)",
    "cl_id": null,
    "parent": null,
    "notes": "Reynolds 2021 scRNA-seq TCR clonotyping. Shared clones between lesional and non-lesional within donors (p<0.01); Tc IL13/IL22 and Tc17/Th17 show highest clonality/lowest diversity (p<0.05); clonal lesional T cells ↑CD63, TNFRSF18, JAML (co-stim) and EVL, LAT, LCK, JAK1 (TCR signaling)."
  },
  {
    "type": "feature",
    "id": "skin_mammoplasty_top_reticular_dermis_sampling_caveat",
    "action": "create",
    "title": "Skin Interfollicular Mammoplasty Sampling Caveat (top reticular dermis only; hair-follicle/appendageal cells not adequately profiled)",
    "cl_id": null,
    "parent": null,
    "notes": "Reynolds 2021 caveats. Interfollicular mammoplasty skin sampled to top reticular dermis — hair-follicle/appendageal cells not adequately profiled; dissociation protocol affects gene expression (stress genes retained after removing dissociation stress genes); FACS/surface markers inadequately resolve MP heterogeneity; fetal window 7-10 PCW."
  },
  {
    "type": "context",
    "id": "reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas",
    "action": "create",
    "title": "Adult + Fetal Human Skin Single-Cell Atlas (Reynolds 2021; 528,253 cells, n=19, 10x Genomics + Smart-seq2, AD/psoriasis)",
    "cl_id": null,
    "parent": null,
    "notes": "Reynolds 2021 Science adult+fetal skin atlas. 10x Genomics (FACS-enriched epidermis/dermis, ~3,000 genes/cell) + Smart-seq2 (CD45+HLA-DR+ myeloid gate, ~6,000 genes/cell); 200 µm mammoplasty skin, epidermis/dermis separated, contiguous FACS gates; QC <200 genes / >20% mito / doublets; BBKNN integration (Scanpy), Leiden → 34 cell states; cell states across basal keratinocytes, T/ILC, 14-state MP, fibroblasts, endothelium; fetal comparator 7-10 PCW."
  },
  {
    "type": "assay",
    "id": "skin_facs_epidermis_dermis_contiguous_gate_sort",
    "action": "create",
    "title": "Skin Epidermis/Dermis Contiguous-Gate FACS Enrichment Workflow + CD45+HLA-DR+ Myeloid Gate (Smart-seq2 / 10x dual platform)",
    "cl_id": null,
    "parent": null,
    "notes": "Reynolds 2021 workflow. 200 µm mammoplasty skin punches; epidermis/dermis enzymatically separated; contiguous FACS gates to minimize cell loss; CD49fhi gate for basal keratinocytes; CD45+HLA-DR+ myeloid gate for Smart-seq2 plate-based full-length library."
  }
]
```