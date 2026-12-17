# Dossier: Sun et al. (2026) Immunity — An SPP1–SOCS1 Pathway Constrains Interferon Responses in Tumor-Associated Macrophages

## 1. Study Overview & Central Claim

Sun et al. dissect how intracellular osteopontin (**SPP1**) in tumor-associated macrophages (TAMs) licenses an immunosuppressive tumor microenvironment (TME) by acting as a **signal-transduction brake** on IFNγ/STAT1 signaling. Rather than functioning through its canonical secreted/extracellular actions (integrin/CD44 binding), a signal-sequence-excluded **intracellular isoform (iSpp1)** binds the E3 ubiquitin ligase **TRIM21** in competition with **SOCS1**. This sequestering protects SOCS1 from proteasomal degradation, keeping STAT1 phosphorylation suppressed and IFN-stimulated gene (ISG) transcription low in TAMs. Genetic loss of macrophage Spp1 releases SOCS1 for TRIM21-mediated ubiquitination/degradation → de-repressed STAT1 → ISG induction (Cxcl9, Cxcl10, Isg15, Nos2, Irf1) → a feedforward loop recruiting **IFNγ⁺ CD4⁺ Th1-like cells** and **GZMB⁺ CD8⁺ T cells**, shrinking Tregs, and cooperatively sensitizing tumors to anti-PD-L1 (4/7 complete regressions subcutaneous; 70% complete regression intraperitoneal with Spp1-KO BMDMs + anti-PD-L1 + IFNγ).

---

## 2. Human Pan-Cancer Monocyte/Macrophage Atlas

**Platform.** 12 cancer types, 15 datasets, 135 donors, **n = 182,158 cells**. Seurat v5.0.1 + Harmony integration (top 30 PCs), KNN clustering (resolution 0.4), UMAP visualization; Ro/e enrichment against adjacent normal and PBMC; Wilcoxon DEGs (>25% expressing, adj p<0.05, log2FC>0.5); GSVA/AddModuleScore.

**Composition — 8 subsets derived from a 6-marker axis (CXCL10, SPP1, C1QC, MACRO, LYVE1, MKI67).**
- 2 monocyte compartments: **Mono-CD16**, **Mono-CD14**
- 6 macrophage/monocyte-lineage states: **CXCL10⁺**, **SPP1⁺**, **C1QC⁺**, **MACRO**, **LYVE1⁺**, **MKI67⁺**

**Tumor enrichment (Ro/e, vs adjacent normal & PBMC):** CXCL10⁺ TAMs, **SPP1⁺ TAMs**, C1QC⁺ TAMs, and MKI67⁺ proliferating TAMs.

### SPP1⁺ TAM (Macro-SPP1)
- **SPP1** is the highest-expressed marker in TAMs across cancer types — exceeding Gapdh/Actb — and is the most significantly upregulated/most-specific gene of its own cluster.
- Pro-tumor pathway program: **angiogenesis, response to hypoxia, cell–matrix adhesion, TGFβ production, negative regulation of adaptive immune response** (GSVA/AddModuleScore-supported).
- **Clinical correlates.** SPP1⁺ TAM abundance is positively correlated with Treg abundance and with a CD8⁺ T-cell coinhibitory score (CRC atlas). Higher SPP1 in TAMs of **ICB non-responders / progressive disease** (CRC, BRCA, RCC); pan-cancer bulk RNA-seq shows elevated SPP1 in tumor vs normal in 16 cancer types (incl. COAD/READ).
- **Inducers.** Hypoxia; **IL-10 → STAT3** (blocked by Stattic); **TGFβ → SMAD3** (blocked by SIS3); **adenosine A2A receptor** signaling (ciforadenant suppressed TAM-SPP1).
- **Caveat.** TAM SPP1 expression is low in **multiple myeloma and some lymphoid cancers**; the axis is untested there.

---

## 3. Mouse Tumor Models (MC38 CRC, LLC1 lung, APC/DSS orthotopic CRC)

**Model system.** Conditional deletion **Spp1-flox × Lyz2-Cre**. 10x 5′ scRNA-seq of sorted CD45⁺ and CD45⁻ compartments (CellRanger v6.12/mm10): 17,659 CD45⁺ cells (conditional KO), 12,298 (mix model), 15,275 CD45⁻ cells.

**Immune atlas.** CD45⁺ myeloid composition: macrophages, monocytes, neutrophils, DCs. **Five macrophage subsets: C1qc⁺, Cxcl9⁺, Spp1⁺, Isg15⁺, Lyve1⁺.**

**Spp1-KO TAM phenotype.** Upregulation of the ISG program — **Cxcl9, Cxcl10, Isg15, Nos2, Stat1, Irf1** — with a shift toward M1-like/tumor-suppressive signatures and enrichment of inflammatory response, IFN-γ, and IFN-α response pathways.

**Tumor immune remodeling in Spp1-KO:**
- ↓ Tregs
- ↑ **IFNγ⁺ CD4⁺ (Th1-like)** cells and **GZMB⁺ CD8⁺** cells
- ↑ ISG + MHC class I signatures in malignant cells
- ↑ CD4⁺/CD8⁺ T and NK cell proportions; ↓ TAM/myeloid proportion

**CD45⁻ compartment.** Malignant cells, ECs, CAFs show elevated type I/type II IFN response, ISG, and MHC-I signatures.

**Caveat.** scRNA-seq underrepresents MDSCs and neutrophils; **SPP1⁺ neutrophils** are essentially undetectable in this model (contrast with the pan-cancer TAN map, where Neu_10_SPP1 is a distinct TAN state).

---

## 4. Mechanistic Axis — iSPP1 / TRIM21 / SOCS1 / IFNγ-STAT1

**Core interaction.** Co-IP + mass spectrometry with **3XFlag-tagged iSpp1** (signal-sequence-excluded intracellular isoform) vs **sSpp1** (secretory isoform) mRNA transfection. **iSpp1** — not secreted or recombinant Spp1 — binds the E3 ligase **TRIM21** competitively with **SOCS1**; TRIM21 also binds **SOCS3**.

**Signaling sequence:**
1. High intracellular SPP1 sequesters TRIM21 away from SOCS1.
2. SOCS1 protein is stabilized (proteasome-dependent axis, since **Bortezomib**, but not **Bafilomycin A1**, abolished the STAT1 differences).
3. Basal SOCS1 keeps **p-STAT1 (S727/Y701)** and ISG transcription suppressed — a "molecular shock absorber" buffering IFNγ feedback.
4. **SPP1 loss** → TRIM21-mediated SOCS1 ubiquitination/degradation → ↓ SOCS1 → ↑ p-STAT1 → ↑ ISGs.

**Feedforward loop.** IFNγ⁺ CD4⁺ T cells activate Spp1-KO TAMs (CXCL9, CXCL10, NOS2, ISG15) → recruit/mobilize additional IFNγ⁺ CD4⁺ T cells.

**Cell-autonomy caveat.** SPP1 in TAMs does **not** directly affect cancer-cell proliferation (clone formation/co-culture). The antitumor effect requires lymphocytes — lost in **NOD-SCID Mix** (reconstituted) mice but present in C57BL/6J Mix.

---

## 5. In Vitro & In Vivo Functional Assays

- **Cell culture / BMDM-derived TAMs.** ± IFN-α/β/γ stimulation; qPCR for ISGs; Western blot for **Stat1, p-Stat1 (S727, Y701), Socs1, Trim21, β-actin**.
- **Transwell T-cell migration.**
- **T-cell assaying.** Proliferation (Ki67) and differentiation readouts: **IFNγ⁺ CD4⁺**, **CD25⁺FOXP3⁺ Treg**, **GZMB⁺ CD8⁺**.
- **Inhibitor arms.** Bafilomycin A1 (autophagy-lysosome; no effect) vs **Bortezomib** (proteasome; abolished Stat1 differences).
- **In vivo arms.** Clodronate-liposome macrophage depletion; **NOD-SCID Mix** reconstitution; intratumoral **siRNA-LNP** (2′-O-Me/2′-F, phosphorothioate); anti-PD-L1.
- **Flow cytometry + multiplex immunofluorescence** panel: CD45, CD11b, Ly-6G, NK1.1, CD19, CD8α, CD4, SPP1.

**Therapeutic result.** Macrophage Spp1 deletion + anti-PD-L1 → **4/7 complete regressions** (subcutaneous). Intraperitoneal: Spp1-KO BMDMs + anti-PD-L1 + IFNγ → **70% (7/10) complete regression**. Extracellular-antibody approaches failed, attributed to untargeted **intracellular** SPP1.

---

## 6. Synthesis — Why This Matters

The study reframes SPP1⁺ TAM biology from "pro-angiogenic extracellular matricellular factor" to "TAM-intrinsic IFN brake." The SPP1–TRIM21–SOCS1 sequestration mechanism provides a mechanistically explicit link between the SPP1⁺ TAM state (already annotated as the metastasis-specific, malignancy-driven, poor-prognosis population in this KB) and impaired IFN/ISG-dependent antitumor immunity. Therapeutic implication: strategies targeting **intracellular** SPP1 (siRNA-LNP) or enforcing TRIM21/SOCS1 turnover, combined with PD-L1 blockade, are the actionable axes; extracellular anti-SPP1 antibodies are predicted to underperform for this specific function.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "pan_cancer_spp1_socs1_ifn_tam_atlas_sun2026",
    "action": "create",
    "title": "Pan-Cancer Human Monocyte/Macrophage Atlas + Spp1-KO Mouse Tumor Models (Sun 2026; 12 cancer types, 15 datasets, 135 donors, n=182,158 cells; MC38/LLC1/APC-DSS; Spp1-flox x Lyz2-Cre)",
    "cl_id": null,
    "parent": null,
    "notes": "Seurat v5.0.1 + Harmony (top 30 PCs), KNN res 0.4, Ro/e tissue preference; mouse 10x 5' scRNA-seq (CD45+ 17,659 / mix 12,298 / CD45- 15,275 cells, CellRanger v6.12/mm10); flow cytometry, multiplex IF, Transwell migration, anti-PD-L1, siRNA-LNP, clodronate, NOD-SCID Mix reconstitution."
  },
  {
    "type": "cell_identity",
    "id": "spp1_macrophage",
    "action": "update",
    "title": "SPP1+ Tumor-Associated Macrophage (Macro-SPP1)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Existing KB entry; add Sun 2026 pan-cancer evidence: SPP1 highest-expressed TAM gene across 12 cancer types (exceeds Gapdh/Actb) and most-specific cluster marker; Ro/e tumor-enriched; enriched in ICB non-responders (CRC/BRCA/RCC); bulk up in 16 cancer types. Inducers: hypoxia, IL-10-STAT3 (Stattic), TGFbeta-SMAD3 (SIS3), adenosine A2A (ciforadenant). Pathway program: angiogenesis, hypoxia, cell-matrix adhesion, TGFbeta production, negative regulation of adaptive immunity. Low in multiple myeloma/lymphoid cancers."
  },
  {
    "type": "feature",
    "id": "spp1_tam_socs1_ifng_stat1_brake_axis",
    "action": "create",
    "title": "TAM SPP1-TRIM21-SOCS1 IFNgamma/STAT1 Brake Axis (iSpp1 sequesters TRIM21 away from SOCS1; SPP1 loss -> SOCS1 degradation -> p-STAT1/ISG de-repression)",
    "cl_id": null,
    "parent": null,
    "notes": "Sun 2026 core mechanism. iSpp1 (intracellular, signal-sequence-excluded isoform; NOT secreted/recombinant Spp1) competitively binds E3 ligase TRIM21 against SOCS1 (TRIM21 also binds SOCS3). SOCS1 stabilization is proteasome-dependent (Bortezomib abolishes Stat1 differences; Bafilomycin A1 no effect). SPP1 loss -> TRIM21-mediated SOCS1 ubiquitination/degradation -> decreased SOCS1 -> increased p-STAT1 (S727/Y701) and ISGs (Cxcl9, Cxcl10, Isg15, Nos2, Stat1, Irf1). Proposed feedforward loop: IFNgamma+ CD4+ Th1-like cells activate Spp1-KO TAMs (CXCL9/CXCL10/NOS2/ISG15) -> recruit more IFNgamma+ CD4+ T cells. SPP1 in TAMs does NOT directly affect cancer cell proliferation; antitumor effect depends on lymphocytes."
  },
  {
    "type": "feature",
    "id": "spp1_tam_metastasis_specific_signature",
    "action": "update",
    "title": "SPP1+ TAM Pro-Tumor Signature (Malignancy-Driven, Angiogenesis-High, Poor-Prognosis; pro-tumor pathway profile)",
    "cl_id": null,
    "parent": null,
    "notes": "Existing KB entry; add Sun 2026 pan-cancer GSVA/AddModuleScore program: angiogenesis, response to hypoxia, cell-matrix adhesion, TGFbeta production, negative regulation of adaptive immune response. SPP1+ TAM abundance positively correlated with Treg abundance and CD8+ T-cell coinhibitory score (CRC); higher SPP1 in ICB non-responders (CRC/BRCA/RCC)."
  },
  {
    "type": "feature",
    "id": "spp1_ko_tam_isg_reprogramming",
    "action": "create",
    "title": "Spp1-KO TAM ISG Reprogramming (Cxcl9/Cxcl10/Isg15/Nos2/Stat1/Irf1 up; M1-like shift; Cxcl9+ macrophage state dominance)",
    "cl_id": null,
    "parent": null,
    "notes": "Sun 2026 mouse models (MC38, LLC1, APC/DSS; Spp1-flox x Lyz2-Cre). 5 macrophage subsets: C1qc+, Cxcl9+, Spp1+, Isg15+, Lyve1+. Spp1-KO shifts TAMs toward Cxcl9+ M1-like state and ISG enrichment; inflammatory response, IFN-gamma, IFN-alpha pathways up. CD45- compartment (malignant cells, ECs, CAFs) shows elevated type I/II IFN response, ISG, MHC-I signatures. Caveat: scRNA-seq underrepresents MDSCs/neutrophils; SPP1+ neutrophils essentially undetectable in this model."
  },
  {
    "type": "feature",
    "id": "spp1_tam_antibody_immune_remodeling",
    "action": "create",
    "title": "Spp1-KO TME Immune Remodeling (down Tregs; up IFNgamma+ CD4+ Th1-like and GZMB+ CD8+ cells; up T/NK, down TAM/myeloid proportions)",
    "cl_id": null,
    "parent": null,
    "notes": "Sun 2026. Macrophage Spp1 deletion + anti-PD-L1 -> 4/7 complete regression (subcutaneous); intraperitoneal Spp1-KO BMDMs + anti-PD-L1 + IFNgamma -> 70% (7/10) complete regression. Effect lost without lymphocytes (NOD-SCID Mix); extracellular-antibody targeting fails because SPP1 function is intracellular."
  },
  {
    "type": "cell_identity",
    "id": "macro_cxcl10_tumor_restricted",
    "action": "update",
    "title": "CXCL10+ M1-Like Tumor-Associated Macrophage",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Existing KB entry; add Sun 2026: CXCL10+ TAM is one of 6 pan-cancer monocyte/macrophage-lineage subsets (8 total incl. Mono-CD14 and Mono-CD16); Ro/e-enriched in tumor vs adjacent normal and PBMC, alongside SPP1+, C1QC+, MKI67+ TAMs."
  },
  {
    "type": "cell_identity",
    "id": "macro_c1qc_phagocytic",
    "action": "update",
    "title": "C1QC+ Tumor-Associated Macrophage (C1QC+ TAM)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Existing KB entry; add Sun 2026 pan-cancer atlas: C1QC+ TAM is a tumor-enriched (Ro/e) subset distinct from SPP1+, CXCL10+, and MKI67+ TAMs in the 6-state pan-cancer macrophage/monocyte-lineage taxonomy."
  },
  {
    "type": "cell_identity",
    "id": "macro_lyve1_resident",
    "action": "update",
    "title": "LYVE1+ FOLR2+ Tissue-Resident Macrophage",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Existing KB entry; add Sun 2026: LYVE1+ is one of 6 pan-cancer human monocyte/macrophage-lineage subsets and one of 5 mouse Spp1-KO-model macrophage subsets (C1qc+, Cxcl9+, Spp1+, Isg15+, Lyve1+)."
  },
  {
    "type": "cell_identity",
    "id": "macro_isg15_interferon",
    "action": "update",
    "title": "ISG15+ Interferon-Inducible Tumor-Associated Macrophage",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Existing KB entry; add Sun 2026: Isg15+ macrophage subset present in mouse Spp1-KO tumor models; ISG15 upregulation is a hallmark of Spp1-KO TAM reprogramming (with Cxcl9, Cxcl10, Nos2, Stat1, Irf1)."
  },
  {
    "type": "cell_identity",
    "id": "mono_cd14_vcan",
    "action": "update",
    "title": "VCAN+ CD14+ Monocyte (Mono-CD14)",
    "cl_id": "CL:0000576",
    "parent": "monocyte",
    "notes": "Existing KB entry; Sun 2026 pan-cancer atlas (182,158 cells, 12 cancer types) explicitly resolves 2 monocyte subsets (Mono-CD14, Mono-CD16) alongside 6 macrophage/monocyte-lineage states; Mono-CD14 is the CD14+ monocyte compartment."
  },
  {
    "type": "cell_identity",
    "id": "monocyte",
    "action": "update",
    "title": "Monocyte",
    "cl_id": "CL:0000576",
    "parent": "myeloid_cell",
    "notes": "Existing KB entry; Sun 2026 pan-cancer monocyte/macrophage atlas resolves exactly 2 monocyte compartments (Mono-CD14, Mono-CD16) and 6 macrophage-lineage states (CXCL10, SPP1, C1QC, MACRO, LYVE1, MKI67); tumor-enriched among macrophage-lineage are CXCL10+, SPP1+, C1QC+, MKI67+."
  },
  {
    "type": "feature",
    "id": "spp1_tam_a2a_adenosine_signaling",
    "action": "create",
    "title": "Adenosine A2A Receptor Signaling as SPP1+ TAM Inducer (ciforadenant-sensitive)",
    "cl_id": null,
    "parent": null,
    "notes": "Sun 2026: SPP1+ TAM induction is driven by hypoxia, IL-10-STAT3, TGFbeta-SMAD3, and adenosine A2A receptor signaling; the A2A antagonist ciforadenant reduced TAM-SPP1 in mouse tumor models."
  },
  {
    "type": "assay",
    "id": "scrna_10x_5p",
    "action": "update",
    "title": "10x Genomics 5' scRNA-seq (CD45+ and CD45- sorted mouse tumor cell compartments)",
    "cl_id": null,
    "parent": null,
    "notes": "Existing KB entry; Sun 2026 mouse arm used 10x 5' scRNA-seq of sorted CD45+ and CD45- cells (CellRanger v6.12/mm10); 17,659 CD45+ cells (conditional KO), 12,298 (mix model), 15,275 CD45- cells."
  }
]
```