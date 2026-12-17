# Dossier: Suo et al. 2022 — Mapping the Developing Human Immune System Across Organs

## Source
Suo, C., et al. (2022). *Mapping the developing human immune system across organs.* Science. 10.1126/science.abo0510 — 25 embryos/fetuses, 4–17 post-conception weeks (pcw), 221 scRNA-seq libraries, **908,178 QC-passed cells**, 127 high-quality cell populations (2.5% excluded as low quality). Paired αβTCR (28,739 cells), γδTCR (813 cells), and BCR (14,506 cells) sequencing; Visium spatial transcriptomics of liver, thymus and spleen at 16 & 18 pcw; smFISH; ELISpot; iPSC-derived artificial thymic organoids (ATO). Analog mapping via scArches; CellTypist annotation; cell2location deconvolution; Milo differential abundance.

## Organs Profiled
Hematopoietic: yolk sac, liver, bone marrow. Lymphoid: thymus, spleen, mesenteric lymph node. Non-lymphoid peripheral: skin, kidney, gut.

---

## 1. Myeloid Compartment

### 1.1 Monocyte trajectory (3 subsets)
A prenatal continuum is proposed: **CXCR4hi** (bone-marrow retention; CXCL12 from BM fibroblasts/osteoblasts) → **CCR2hi** (proliferation + egress genes) → **IL1Bhi** (peripheral maturation; IL1B/TNF-α up, adult-like). Crucially, adult non-lymphoid tissues contain IL1Bhi and CCR2hi analogues but **no CXCR4hi monocytes** — the retention state is a fetal-restricted population.

### 1.2 Macrophage states (8 groupings)
- **LYVE1hi** — earliest gestation, high proliferation fraction across all organs (self-renewal potential).
- **Iron-recycling / erythrophagocytic** — late gestation; the *only* prenatal macrophage state with a broad adult counterpart (liver, spleen).
- **MHCIIhi** — late gestation; MHC-II acquisition rises sharply at ~10–12 pcw, coincident with adaptive lymphocyte expansion.
- Plus **Kupffer-like**, **microglia-like TREM2hi**, **osteoclasts**, and a **proliferating** cluster (highest in yolk sac).
- Early-gestation macrophages across all tissues share a proinflammatory signature (chemokines/cytokines, TNF, NF-κB subunits) consistent with roles in **angiogenesis / tissue morphogenesis**.
- The majority of adult macrophages cluster separately from prenatal ones — developmental state-matched, not globally conserved.

### 1.3 Mast cells
Early mast cells (yolk sac, liver, skin) show a **proinflammatory, angiogenic-adjacent** program: TNF, NF-κB subunits, CXCL3/CXCL2/CXCL8 (endothelial recruitment).

### 1.4 Dendritic cells
- **AS-DC** (AXL+ SIGLEC6+ DC) is rare and only resolved through cross-organ integration.
- DC subsets are transcriptionally conserved adult vs prenatal; DC proportional abundance increases with gestation in multiple tissues.
- **DC1** colocalizes with **CD8AA** and **type 1 innate T cells** near the cortico-medullary junction, demarcating a dedicated "type 1" medullary edge microenvironment.

### 1.5 Myeloid progenitors
Decrease in liver and increase in bone marrow across gestation (liver→BM hematopoietic transition). Also detected **beyond** the primary hematopoietic organs — thymus, spleen, skin, kidney — validated by smFISH in gut and thymus.

---

## 2. Lymphoid Compartment

### 2.1 Putative B1 cells — a fetal-restricted, self-renewing B lineage
Markers: highest **CD5**, CD27, SPN (CD43); subset-specific **CCR10**; **low IL7R**; productive light chains.
- Higher cycling fraction than mature B (self-renewal), IGHM-high / IGHD-low.
- Highest frequency in earliest embryos; the **B1:mature-B ratio declines from 1st to 2nd trimester** — except in the **thymus, where B1 persists**.
- BCR: shorter N/P additions and CDR3 junctions, lower light-chain mutation frequency than mature B or adult; varied repertoire with minimal clonal expansion and distinct V(D)J usage.
- Functional: elevated B-cell activation scores, **TNF-α/NF-κB TF activity** (tonic BCR-style signaling); ELISpot shows **spontaneous IgM secretion**, highest in the **CCR10hi** fraction.
- Residence axis: CCL28 ligand found in BM stroma (chondrocyte, osteoblast), gut epithelium, and skin keratinocytes/melanocytes → candidate tissue-localization cue.
- **No adult B cell is transcriptionally similar to prenatal B1.** Conversely, adult B subsets (progenitors, plasma, naive, memory) all have prenatal counterparts.

### 2.2 B cell progenitors — present in almost every organ
Co-expression of **VPREB1, RAG1, DNTT** validated by smFISH in gut, spleen, thymus. Many are **extravascular** in gut (a subset vessel-associated, CDH5+); positioned in gut submucosa, thymus-associated lymphoid aggregates, adjacent to spleen lymphoid aggregates, and liver. Colocalizing partners: **ILC3, LYVE1hi macrophages, NK cells, type 1 innate T cells, LMPP_MLP**. LMPP_MLP cell–cell interaction analysis nominated significant ligand–receptor pairs conserved across liver, spleen, and thymus.

### 2.3 Conventional T cells
Subsets: CD4+, CD8+, Treg. **ABT(entry)** and **CD8AA** are exclusively thymus-enriched. Suggested trajectory **ABT(entry) → thymic mature T → peripheral mature T** proceeds through rising type I IFN gene expression (thymus) followed by stronger TNF/NF-κB signaling (periphery). Naive T and Treg match adult equivalents; **resident/effector memory T cells have no prenatal equivalent** (may emerge after 17 pcw). **T cell progenitors are restricted to the thymus.**

### 2.4 Unconventional (innate-like) T cells — three ZBTB16(PLZF)+ subtypes
| Subtype | Core program | Notes |
|---|---|---|
| **Type 3 innate T** | RORC+, CCR6+ (TH17-like) | developmental-specific; negligible in postnatal thymus |
| **Type 1 innate T** | EOMES+, TBX21+ (NKT-like) | ATO-derived SP-T cells most closely match this state |
| **CD8AA** | PDCD1+, CD8αα+ | thymus-restricted; rebounds in pediatric age, then declines |

Proportions decline from 7–9 pcw to 10–12 pcw. Most express paired αβTCR, a subset paired γδTCR: the majority TRGV9/TRDV2, with a large subset (especially CD8AA and type 3 innate T) using TRGV8 or TRGV10 — restricted repertoire with clonal expansion. αβTCR repertoires are varied with minimal clonal expansion but use **more proximal TRAV/TRAJ genes** than conventional T cells (intermediate between DP and conventional), implying derivation closer to the DP stage with fewer recombinations. Spatially: conventional CD4/CD8 T colocalize with mTECs in the inner medulla; CD8AA and type 1 innate T with DC1 at the cortico-medullary junction; Treg and type 3 innate T span both. Mechanism proposed: **thymocyte–thymocyte (T–T) selection** rather than cTEC selection. ATO validation: iPSC→T differentiation **without thymic epithelial cells** yields SP-T dominated by ZBTB16+ unconventional T cells.

### 2.5 NK and ILC3
NK cells and ILC3 are highly similar adult vs prenatal. Early (<12 pcw) liver/skin NK cells are TNF/inflammatory-biased; late NK cells across organs upregulate cytokine signaling and granzymes (effector maturation). Broad system-wide shift from innate to adaptive populations across gestation.

---

## 3. System-Wide Hematopoiesis Beyond Primary Organs
Lineage-committed progenitors appear in non-hematopoietic organs: **B progenitors** (almost all organs), **megakaryocyte/erythroid progenitors** (spleen, skin; smFISH-validated spleen/thymus), **myeloid progenitors** (thymus, spleen, skin, kidney; smFISH-validated gut/thymus), **T progenitors** (thymus only). Multiple developmental stages co-occur in peripheral organs, and Palantir/CellRank fate prediction supports an HSC→lineage continuum in multiple organs — indicating hematopoiesis is **not restricted to liver and bone marrow at 7–17 pcw**.

## 4. Spatial Microenvironments (Visium + NMF)
- **Liver:** spatial segregation of early vs late erythrocytes → distinct hematopoietic zones; hepatocyte signatures recovered.
- **Thymus:** developing T in cortex, mature T in medulla; **thymus-associated lymphoid aggregates** containing B subsets, ILCs, macrophages; two medullary microenvironments (mTEC-proximal inner medulla vs DC1-proximal cortico-medullary junction).
- **Spleen:** highly vascularized; lymphoid aggregates with partially overlapping B and T zones.
- **Gut:** B cell progenitors in the submucosa.

## 5. Technical Caveats
Unsorted, CD45+, and CD45− FACS fractions loaded with an FACS correction factor applied as a Milo confounder; Milo age-bin exclusions for yolk sac, MLN, kidney, gut (<3 consecutive 2-pcw bins); 2.5% (23,156) cells removed as low quality (doublets, maternal contaminants, high mito); memory T equivalence uncertain; Visium deconvolution required external thymic epithelial reference for unconventional T localization; DE gene filtering excludes genes expressed in >70% of tested cells, thresholds logFC>1 and FDR<0.1%.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "suo2022_developing_human_immune_system_cross_organ_atlas",
    "action": "create",
    "title": "Human Fetal Immune System Cross-Organ Atlas (Suo 2022; 4–17 pcw, 25 donors, 908,178 cells, 127 populations)",
    "cl_id": null,
    "parent": null,
    "notes": "Create the study context. 221 scRNA-seq libraries; paired αβTCR (28,739 cells) / γδTCR (813) / BCR (14,506); Visium (liver, thymus, spleen; 16 & 18 pcw); smFISH; ELISpot; iPSC artificial thymic organoids (ATO). scVI integration, scArches query mapping, CellTypist annotation, cell2location deconvolution, Milo differential abundance. Organs: yolk sac, liver, bone marrow, thymus, spleen, MLN, skin, kidney, gut."
  },
  {
    "type": "cell_identity",
    "id": "fetal_b1_b_cell_cd5_ccr10_self_renewing",
    "action": "create",
    "title": "Putative Fetal B1 B Cell — CD5-hi CD27+ SPN(CD43)+ CCR10-subset-specific, IL7R-low, IGHM-hi IGHD-low, Productive Light Chains",
    "cl_id": "CL:0000819",
    "parent": "b_cell",
    "notes": "NEW. Self-renewing (higher cycling fraction than mature B), highest frequency in earliest embryos; B1:mature-B ratio declines 1st→2nd trimester except in thymus where B1 persists. BCR: shorter N/P additions and CDR3 junctions, lower light-chain mutation frequency, distinct V(D)J usage, minimal clonal expansion. Elevated B-cell activation + TNF-α/NF-κB TF activity (tonic BCR-like). ELISpot: spontaneous IgM secretion, highest in CCR10hi fraction. CCL28 ligand in BM stroma, gut epithelium, skin. NO adult B-cell counterpart. Distinct from existing age_associated_b_cell_itgax_tbx21 (ABC) and taab_b_abc_fcrl4."
  },
  {
    "type": "cell_identity",
    "id": "unconventional_t_cell_type1_innate_eomes_tbx21",
    "action": "create",
    "title": "Type 1 Innate-Like T Cell (ZBTB16/PLZF+ EOMES+ TBX21+; NKT-like; developmental-specific, cortico-medullary DC1 colocalization)",
    "cl_id": "CL:0000794",
    "parent": "t_cell",
    "notes": "NEW. PLZF(ZBTB16)+ unconventional T; paired αβTCR mostly, subset paired γδTCR with TRGV8/TRGV10 usage; proximal TRAV/TRAJ usage intermediate between DP and conventional T, implying derivation closer to DP stage; minimal clonal expansion. Colocalizes with DC1 and CD8AA at cortico-medullary junction. Negligible in postnatal thymus; proportions decline 7–9 → 10–12 pcw. Proposed thymocyte–thymocyte (T–T) selection mechanism; ATO-derived SP-T cells most closely match this state."
  },
  {
    "type": "cell_identity",
    "id": "unconventional_t_cell_type3_innate_rorc_ccr6",
    "action": "create",
    "title": "Type 3 Innate-Like T Cell (ZBTB16/PLZF+ RORC+ CCR6+; TH17-like; developmental-specific, spans inner medulla and cortico-medullary junction)",
    "cl_id": "CL:0000794",
    "parent": "t_cell",
    "notes": "NEW. Sibling of type 1 innate T; PLZF+ RORC+ CCR6+ TH17-like program. Requires thymocyte–thymocyte selection; TRGV8/TRGV10 γδTCR usage prominent in this and CD8AA populations; developmental-specific (negligible in postnatal thymus). Distinct from ilc3_* entries (adaptive TCR-bearing) and from cd4_t_th17_il23r (CD4+ conventional Th17)."
  },
  {
    "type": "cell_identity",
    "id": "unconventional_t_cell_cd8aa_pdcd1_thymic",
    "action": "create",
    "title": "CD8αα+ Unconventional T Cell (CD8AA; ZBTB16+ PDCD1+; Thymus-Restricted, DC1/Cortico-Medullary-Junction Colocalized)",
    "cl_id": "CL:0000795",
    "parent": "t_cell",
    "notes": "NEW. CD8AA cells are exclusively thymus-enriched in the 4–17 pcw window; PDCD1+; ZBTB16(PLZF)+. Rebounds in pediatric age then declines (longitudinal note). Colocalize with DC1 and type 1 innate T. Distinct from cd8_t_trm_znf683 (adult tissue-resident memory) and from conventional CD8+ T."
  },
  {
    "type": "cell_identity",
    "id": "fetal_monocyte_cxcr4_hi_bm_retention",
    "action": "create",
    "title": "CXCR4-hi Fetal Monocyte — Bone-Marrow Retention State (CXCL12-responsive; no adult non-lymphoid counterpart)",
    "cl_id": "CL:0000576",
    "parent": "monocyte",
    "notes": "NEW. Enriched in bone marrow, low in liver; retention role via CXCL12 expressed by BM fibroblasts/osteoblasts. Trajectory head: CXCR4hi → CCR2hi → IL1Bhi. Adult non-lymphoid tissues contain analogs of IL1Bhi and CCR2hi but NOT CXCR4hi — a fetal-restricted retention state. Distinct from existing mono_cd14_* / nonclassical_monocyte_cx3cr1_homing entries (surface markers differ; mark as a fetal developmental state)."
  },
  {
    "type": "cell_identity",
    "id": "fetal_monocyte_ccr2_hi_proliferative_egress",
    "action": "create",
    "title": "CCR2-hi Fetal Monocyte — Proliferation/Egress Intermediate (peripheral CCR2hi upregulate IL1B/TNF-α signaling)",
    "cl_id": "CL:0000576",
    "parent": "monocyte",
    "notes": "NEW. Bone-marrow subpopulation expresses proliferation genes; peripheral CCR2hi upregulates IL1B/TNF-α signaling. Trajectory midpoint between CXCR4hi retention and IL1Bhi peripheral maturation. Adult monocytes most similar to IL1Bhi and CCR2hi prenatal populations."
  },
  {
    "type": "cell_identity",
    "id": "fetal_macrophage_lyve1hi_proliferative_selfrenewal",
    "action": "create",
    "title": "LYVE1-hi Proliferative Fetal Macrophage — Early-Gestation Self-Renewing State (high cycling fraction across all organs)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "NEW. Earliest-gestation macrophage state; high proliferation fraction across organs (self-renewal potential); lacks a broad adult counterpart (adult LYVE1+ FOLR2+ macrophages are a separate, mature state — see macro_lyve1_resident)."
  },
  {
    "type": "cell_identity",
    "id": "fetal_macrophage_mhcii_hi_late_gestation",
    "action": "create",
    "title": "MHC-II-hi Late-Gestation Fetal Macrophage (immune-effector gene upregulation; MHC-II acquisition ~10–12 pcw)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "NEW. Late-gestation-enriched state that upregulates immune effector genes; MHC-II acquisition timing (~10–12 pcw) coincides with adaptive lymphocyte expansion — a proposed macrophage–lymphocyte co-maturation axis."
  },
  {
    "type": "feature",
    "id": "fetal_macrophage_proinflammatory_angiogenesis_morphogenesis_program",
    "action": "create",
    "title": "Early-Gestation Macrophage/Mast-Cell Proinflammatory Angiogenesis-Morphogenesis Program (TNF, NF-κB subunits, CXCL3/CXCL2/CXCL8)",
    "cl_id": null,
    "parent": null,
    "notes": "NEW feature. Shared across organs in earliest gestation; chemokines/cytokines plus TNF and NF-κB subunits; interpreted as roles in angiogenesis and tissue morphogenesis rather than immunity. Mast cells (yolk sac, liver, skin) share the same axis (CXCL3/CXCL2/CXCL8 → endothelial recruitment). Distinct from lung_inflammaging_il6_il1b_tnf_ifng_axis (aging context)."
  },
  {
    "type": "cell_identity",
    "id": "fetal_as_dc_axl_siglec6",
    "action": "create",
    "title": "AS-DC — AXL+ SIGLEC6+ Dendritic Cell (rare; resolvable only via cross-organ integration)",
    "cl_id": "CL:0000451",
    "parent": "dendritic_cell",
    "notes": "NEW. Rare fetal DC subset, resolved only after cross-tissue integration. DC subsets otherwise transcriptionally conserved adult vs prenatal, with proportional abundance increasing across gestation in multiple tissues. Check overlap with cdc2_* entries; AS-DC is a distinct AXL+SIGLEC6+ state (AXL+ SIGLEC6+ plasmacytoid-like/AS-DC)."
  },
  {
    "type": "feature",
    "id": "extra_medullary_fetal_progenitor_dissemination_continuum",
    "action": "create",
    "title": "Young-Fetal Hematopoietic Dissemination — Lineage-Committed Progenitors in Non-Primary Organs (B: all organs; MK/E: spleen+skin; myeloid: thymus/spleen/skin/kidney; T: thymus only)",
    "cl_id": null,
    "parent": null,
    "notes": "NEW feature. 7–17 pcw; smFISH validation of VPREB1/RAG1/DNTT co-expression in gut, spleen, thymus; multiple developmental stages co-present per organ; Palantir/CellRank fate prediction supports an HSC→lineage continuum in multiple organs. Distinct from all_lymph_organogenesis niche features; describes dissemination, not niche composition. Contrast with fetal_liver_granulocyte_absence_caveat."
  },
  {
    "type": "feature",
    "id": "b1_to_mature_b_ratio_gestational_decline_thymic_exception",
    "action": "create",
    "title": "B1:mature B Ratio Declines 1st→2nd Trimester (except thymic persistence) — prenatal B1 has no adult counterpart; all adult B subsets have prenatal counterparts",
    "cl_id": null,
    "parent": null,
    "notes": "NEW feature. Rate asymmetry: every adult B subset (progenitor, naive, memory, plasma) maps to a prenatal analogue, but prenatal B1 is unmatched in adult — a developmental-only lineage. Thymus is the sole organ where B1 persists."
  },
  {
    "type": "feature",
    "id": "thymocyte_thymocyte_selection_unconventional_t_origin",
    "action": "create",
    "title": "Thymocyte–Thymocyte (T–T) Selection Model for Unconventional T Cells (proximal TRAV/TRAJ usage; ATO yields ZBTB16+ SP-T without thymic epithelium)",
    "cl_id": null,
    "parent": null,
    "notes": "NEW feature. Evidence: (1) unconventional T αβTCR use more proximal TRAV/TRAJ genes (intermediate between DP and conventional), indicating fewer recombinations/derivation closer to DP; (2) spatial colocalization with DC1/CD8AA at cortico-medullary junction rather than cTEC; (3) iPSC-ATO differentiation without thymic epithelial cells produces SP-T dominated by ZBTB16(PLZF)+ unconventional T most similar to in vivo type 1 innate T. γδTCR: TRGV9/TRDV2 majority; TRGV8/TRGV10 subset with clonal expansion."
  },
  {
    "type": "assay",
    "id": "ipsoid_artificial_thymic_organoid_ato",
    "action": "create",
    "title": "iPSC-Derived Artificial Thymic Organoid (ATO) — T-Cell Differentiation Without Thymic Epithelial Cells (Kolf/Fiaj lines; weeks 3, 5, 7)",
    "cl_id": null,
    "parent": null,
    "notes": "NEW assay. HPSI0114i-kolf_2 (Kolf) and HPSI0514i-fiaj_1 (Fiaj) iPSC lines; harvested weeks 3/5/7; used to functionally test the thymocyte–thymocyte selection hypothesis for unconventional T-cell origin."
  },
  {
    "type": "assay",
    "id": "elispot_spontaneous_igm_secretion_sorted_b_intermediates",
    "action": "create",
    "title": "ELISpot Spontaneous IgM Secretion Assay on Cryopreserved Fetal Spleen (with scRNA-seq of sorted CCR10hi/lo B fractions)",
    "cl_id": null,
    "parent": null,
    "notes": "NEW assay. Cryopreserved spleen F144 (17 pcw) and F145 (15 pcw) for ELISpot; scRNA-seq of sorted B fractions on F149 (18 pcw). Flow gating: singlet DAPI−CD3−CD20+, excluding CD20lo plasma cells and top 1% CD38hi; three fractions CCR10hi, CCR10loCD27+CD43+, CCR10loCD27−CD43+, plus CCR10loCD27−CD43−. Result: spontaneous IgM secretion, highest in the CCR10hi fraction (B1-like)."
  }
]
```