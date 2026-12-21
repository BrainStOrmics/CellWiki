# Cross-Tissue Human Immune Cell Atlas — Domínguez Conde et al. 2022 (Science)

## Study Scope & Design

Domínguez Conde et al. (2022, *Science*) profiled **357,211 QC-passed cells**, of which **329,762 were immune**, across **16 tissues from 12 deceased organ donors** — the largest cross-tissue human immune survey for its time and the empirical basis for the **CellTypist** reference used to automate immune cell annotation.

- **Tissue panel:** spleen, lymph node (LN), bone marrow, lung, liver, jejunum (lamina propria, LP), jejunal epithelium (JEJEPI), blood, mesenteric LN, lung-draining LN, plus the alimentary/respiratory organs.
- **Assays:** 10x 5′ v1/v2 and 3′ v3 scRNA-seq; **paired 10x 5′ scVDJ-seq** (TCRαβ, TCRγδ, BCR); RNAscope smFISH, flow cytometry, immunofluorescence, qPCR.
- **Computational stack:** CellTypist (regularized logistic regression, SGD, 300-gene feature selection), BBKNN and scVI (integration), kBET (batch), Hashsolo (demultiplexing), Scrublet (doublets), Scanpy, **scirpy** (TCR), **dandelion** (γδ re-annotation), plus a custom cellranger pipeline to recover the undercalled γδ compartment.
- **Key caveat:** six donors were processed with a **uniform protocol** and six with a **tissue-adapted protocol** — a standing confound; several donors presented acute critical illness (e.g., multitrauma, donor A29) that can confound macrophage state calls (e.g., the largely A29-restricted TNIP3+ intermediate macrophage). "Compartment" comparisons lack a healthy-donor baseline; the Trm_Tgd population could not be TCR-confirmed because of sample availability.

The work is best read as a **harmonized taxonomy of 41 curated cross-tissue immune types** (high-hierarchy 32 types; low-hierarchy 91 types), which were fed into CellTypist alongside 19 published datasets to reach **101 reference labels**.

---

## Myeloid: Mononuclear Phagocytes and Dendritic Cells

### Macrophage states — residency and organ imprint
- **Alveolar macrophages** (GPNMB+ TREM2+) dominate the lung macrophage pool and anchor the lung-resident end of the continuum.
- **Erythrophagocytic macrophages** (CD5L+ SLC40A1+ SPIC+, SPIC being the lineage TF) are enriched in **spleen and liver** — the human correlate of red-pulp macrophages and Kupffer cells — with a small iron-recycling presence in lymph nodes.
- **Gut macrophages** skew to CD209 (DC-SIGN)+ IGF1+, an M2-like/mature intestinal programming.
- **Intermediate macrophages** split into a TNIP3+ state (largely one multitrauma donor, so treat single-donor signal with caution) and a CCL2+ state reflecting monocyte recruitment.

### Monocytes
Classical (CD14+) and non-classical (FCGR3A/CD16+, CX3CR1+) monocytes show sharp **organ asymmetry**: CX3CR1+ non-classical monocytes are abundant in lung and liver but **absent from jejunum**. This is consistent with a patrolling, endothelium-homing niche requirement (CX3CL1+ vascular beds) rather than a generic circulation pool.

### Dendritic cells
- **DC1** — XCR1+ CLEC9A+ (cross-presentation).
- **DC2** — CD1C+ CLEC10A+.
- **Migratory DCs (migDC)** — CCR7+ LAMP3+, LN-enriched, and they **acquire LN-specific programs**: AIRE, PDLIM4, EBI3 (AIRE expression confirmed by smFISH in lung-draining and mesenteric LN).
- **Lung-specific migDC augmentation** — CRLF2 (TSLPR), CCL17, CCL22, CSF2RA, GPR157 — a Th2/asthma-relevant module, illustrating that migrating DCs retain and deploy tissue-of-origin imprint.

---

## B Cell Compartment: 11 Types, 9 Characterized States

The B lineage was resolved into naive → germinal center → memory → plasmablast → plasma cell, plus age-associated B cells (ABCs), with paired BCR sequencing providing clonal context.

| State | Defining markers | Niche and clonal behavior |
|---|---|---|
| Naive B | TCL1A+; IgM/IgD | lymphoid-tissue enriched |
| Germinal center B (2 subsets) | AICDA+ BCL6+, split by MKI67 | LN + Peyer's patch; shallow GC activity — no usable dark/light-zone separation |
| Memory B | MS4A1/CD19+ TNFRSF13B (TACI)+ | split CD52−CD127− vs CD52+CD127+; **broadly multi-tissue clones** (≥5 tissues) |
| Age-associated B cell (ABC) | ITGAX/CD11c+ TBX21/T-bet+ FCRL2+; **CR2(CD21)low, CD27−** | liver, BM, spleen; IgM-dominated, **unswitched-resembling**, not clonally expanded |
| Plasmablast | CD38+ XBP1+ SDC1+ MKI67+ | spleen, liver, BM, blood; IgA1/IgG1-switched |
| Plasma cell | CD38+ XBP1+ SDC1+ **ITGA8+ CERCAM+**, quiescent | jejunum lamina propria + liver + BM; **tissue-restricted long-lived clones** (2-tissue sharing) |

**Isotype and SHM logic:** naive cells are IgM/IgD; memory cells class-switch to IgA1/IgG1; plasmablasts and plasma cells move to **IgA2/IgG2**. Somatic hypermutation is lowest in naive and highest in plasma cells, with distal isotypes (IgG4, IgG2, IgA2) showing the most mutations — the signature of **sequential class switching**. Mixed-isotype clones are rare. BM, liver and spleen plasma cells are >20% IgG2, whereas gut plasma cells are IgA2-biased.

Clonally expanded clones (>10 cells) partition into three sharing classes: **2-tissue** (spleen/liver/BM — plasma cells, i.e. tissue-restricted long-term humoral memory), 3–4 tissue, and **≥5 tissue** (memory B cells, i.e. broad recirculation).

---

## T Cell and ILC Compartment: 18 States

### CD4+ compartment
- **Naive/central memory:** CCR7+ SELL/CD62L+, lymphoid-enriched.
- **Tfh:** CXCR5+.
- **Treg:** FOXP3+ CTLA4+.
- **Effector memory CD4+**.
- **Trm Th1 / Th17:** CCR9+ ITGAE (CD103)+ ITGA1 (CD49a)+ — gut (jejunum, ileum) and lung.

### CD8+ memory — three distinct residence geometries
1. **Trm_gut_CD8** — CCR9+ ITGAE+ ITGA1+, gut-restricted.
2. **Tem/emra_CD8** — CX3CR1+, blood-rich (blood, BM, lung, liver), **absent from LN and gut**.
3. **Trm/em_CD8** — **CRTAM-high**, spleen/BM with lower LN/lung. CRTAM protein appears only after TCR stimulation, i.e. post-translational regulation masks the transcript-level state at protein level.

### Innate and unconventional T cells
- **MAIT cells** — TRAV1-2+ SLC4A10+, with **tissue-specific TRAJ usage**: TRAJ33 in spleen/liver, TRAJ12 in liver, TRAJ29/TRAJ36 in jejunum. This implies different MR1-presented antigen pools per tissue, while TCRβ V usage remains diverse.
- **Trm_Tgd** — CCR9+ ITGAE+ ITGA1+, gut; **not confirmable by TCR sequencing** (no sample availability).
- **Tgd_CRTAM+** — CRTAM+ IKZF2 (HELIOS)+ **ITGAD (CD11d)+**, in spleen, BM, liver. ITGAD also marks a CD52−CD127− αβ T fraction, so it splits the αβ compartment as well.
- **NK cells** (two clusters) — FCGR3A (CD16)+ or NCAM1 (CD56)+.
- **ILC3** — **PCDH9+**, a small cluster partly intermingled with NK.

### TCR repertoire findings
Chain-pairing yields 50–60% single productive pairs, with 5–20% orphan chains and 5–10% extra chains. **Clonal expansion concentrates in resident-memory compartments** (Trm Th1/Th17), yet most expanded clones (>20 cells) are **shared across ≥5 tissues** — the systemic, not locally private, nature of human tissue-resident memory. Overlap between Tem/emra_CD8 and Trm/em_CD8 clones points to a shared naive precursor and Tem→Trm plasticity. Rare CD4+ clones are shared between Treg and effector phenotypes. Produced γδ chains derive mostly from ITGAD+ γδ T cells.

### Progenitors
Bone marrow–enriched, resolved during CellTypist training: **HSC/MPP, promyelocytes, early megakaryocytes, pre-B and pro-B cells**. NK/ILC clusters contain no productive TCR chains.

---

## Tissue Compositional Logic

- **Spleen vs LN:** spleen is B-cell- and red-pulp-macrophage-rich (RBC turnover); LN is DC-rich (including CCR7+ migDC) with strong B follicles.
- **Bone marrow:** unique progenitor compartment plus high monocytes and an erythrophagocytic macrophage subset.
- **Jejunal lamina propria:** plasma cells (IgA2) plus resident memory T (Trm, Th1/Th17); **no non-classical monocytes**.
- **Lung and liver:** monocyte-rich, including CX3CR1+ non-classical cells.
- **Lung-draining and mesenteric LN:** AIRE+ migDC (smFISH-validated), with tissue-specific migDC modules (lung CRLF2/TSLPR; LN AIRE/PDLIM4/EBI3).
- **Liver:** ABC-rich, ITGA8+ plasma cells, Trm/em_CD8.

Jejunum was split into epithelium (JEJEPI) and lamina propria (JEJLP) fractions for analysis; the LP fraction carries the plasma-cell and Trm load.

---

## CellTypist Reference Construction

An initial harmonized set of **91 cell-type labels across 20 tissues / 19 studies** was expanded to **101 labels** by incorporating the **41 curated cross-tissue immune types** from this atlas. The classifier (regularized logistic regression trained by SGD on a **300-gene** feature set) reaches **F1 ≈ 0.9** at high hierarchy. Performance is bounded by training-set representation of a given type; predictions proved robust to library sparsity and batch effects — which is why the atlas functions simultaneously as taxonomy and as a transferable annotator.

---

## Cross-Compartment Principles

1. **Monocyte–macrophage plasticity** is a continuum; the monocyte/macrophage boundary is resolvable but continuous, and CellTypist draws it explicitly.
2. **Erythrophagocytic identity is shared** across liver (Kupffer), spleen (red pulp) and LN via CD5L/SLC40A1/SPIC — a tissue-agnostic iron-recycling program.
3. **Tem↔Trm conversion** is evidenced by clone sharing between the CX3CR1+ blood-enriched Tem and the CRTAM+ spleen/BM Trm.
4. **Clonal sharing geometry encodes function:** resident-memory T clones span many tissues (systemic memory); plasma-cell clones stay within 2 tissues (local humoral defense).
5. **Migrating DCs carry tissue imprint** (LN AIRE/PDLIM4/EBI3; lung CRLF2/CCL17/CCL22).
6. **ABCs** are a low-frequency, unswitched, non-clonally-expanded ITGAX+TBX21+ pool that expands on challenge and ageing (SLE, malaria vaccination) — present at low levels across healthy liver/BM/spleen.

---

```json entity-manifest
[
  {"type": "context", "id": "dominguezconde2022_cross_tissue_immune_cell_atlas", "action": "create", "title": "Cross-Tissue Human Immune Cell Atlas — 16 Tissues, 12 Deceased Organ Donors (Domínguez Conde 2022; 357,211 cells; CellTypist source reference)", "cl_id": null, "parent": null, "notes": "scRNA-seq (10x 5' v1/v2, 3' v3) + paired scVDJ-seq (TCRab, TCRgd, BCR); 329,762 immune cells; 16 tissues / 12 organ donors; 41 curated cross-tissue immune types (32 high-level, 91 low-level) merged into CellTypist (101 labels, F1 ~0.9). Caveats: 6 donors uniform protocol vs 6 tissue-adapted protocol; critical-illness confounders (e.g. multitrauma donor A29 for TNIP3+ intermediate macrophage); no healthy-donor baseline for compartment calls; Trm_Tgd not TCR-confirmable."},
  {"type": "assay", "id": "celltypist_logistic_regression_annotation", "action": "create", "title": "CellTypist — Regularized Logistic-Regression Automated Immune Cell Annotation (300-gene feature selection, SGD; 101 cross-tissue labels)", "cl_id": null, "parent": null, "notes": "Trained on 20 tissues / 19 studies (initial 91 labels) plus 41 curated cross-tissue immune types from Domínguez Conde 2022 -> 101 labels. 300-gene feature selection, SGD optimizer, regularization. F1 ~0.9 at high hierarchy; performance bounded by training-set representation of a cell type; robust to library sparsity and batch effects."},
  {"type": "cell_identity", "id": "alveolar_macrophage_gpnmb_trem2", "action": "create", "title": "Alveolar Macrophage — GPNMB+ TREM2+ Lung-Resident State (dominates human lung macrophage pool)", "cl_id": "CL:0000583", "parent": "alveolar_macrophage_cd69_resident", "notes": "GPNMB+ TREM2+; majority of lung macrophages in Domínguez Conde 2022 cross-tissue atlas; marks the lung-resident end of the monocyte-macrophage continuum."},
  {"type": "cell_identity", "id": "erythrophagocytic_macrophage_cd5l_slc40a1_spic", "action": "create", "title": "Erythrophagocytic Macrophage (Red Pulp / Kupffer Equivalent) — CD5L+ SLC40A1+ SPIC+ Iron-Recycling Program", "cl_id": "CL:0000863", "parent": "macrophage", "notes": "SPIC as lineage TF; shared across spleen (red pulp), liver (Kupffer) and small LN presence — tissue-agnostic iron-recycling program; cross-tissue macrophage type in Domínguez Conde 2022."},
  {"type": "cell_identity", "id": "gut_macrophage_cd209_igf1", "action": "create", "title": "Gut Macrophage — CD209 (DC-SIGN)+ IGF1+ Mature Intestinal Macrophage State", "cl_id": "CL:0000235", "parent": "macrophage", "notes": "Gut-specific M2-like/mature intestinal macrophage markers; CD209 (DC-SIGN) + IGF1; resolved as a distinct cross-tissue macrophage type in Domínguez Conde 2022."},
  {"type": "cell_identity", "id": "intermediate_macrophage_tnip3_ccn2", "action": "create", "title": "Intermediate Macrophage — TNIP3+ and CCL2+ Monocyte-Recruitment States", "cl_id": "CL:0000235", "parent": "macrophage", "notes": "TNIP3+ state is restricted and derives largely from one multitrauma donor (A29) — treat as single-donor/critical-illness signal; CCL2+ state reflects active monocyte recruitment."},
  {"type": "cell_identity", "id": "migdc_ccr7_lamp3_ln_aire", "action": "create", "title": "Migratory Dendritic Cell (migDC) — CCR7+ LAMP3+ LN-Enriched; Acquires AIRE+ PDLIM4+ EBI3+ LN Program", "cl_id": "CL:0001002", "parent": "lamp3_dendritic_cell", "notes": "LN-enriched mature DC; AIRE expression validated by smFISH in lung-draining and mesenteric LN; LN-specific gene upregulation beyond generic mregDC program."},
  {"type": "cell_identity", "id": "migdc_lung_crlf2_tslpr_ccr4_ligand", "action": "create", "title": "Lung-Specific Migratory DC — CRLF2 (TSLPR)+ CCL17+ CCL22+ CSF2RA+ GPR157+ (Th2 / Asthma Module)", "cl_id": "CL:0000990", "parent": "migdc_ccr7_lamp3_ln_aire", "notes": "Tissue-of-origin imprint retained by migrating DC; CRLF2/TSLPR plus CCR4 ligands CCL17/CCL22 make this a Th2-recruiting, asthma-relevant subset (Domínguez Conde 2022)."},
  {"type": "cell_identity", "id": "age_associated_b_cell_itgax_tbx21", "action": "create", "title": "Age-Associated B Cell (ABC) — ITGAX (CD11c)+ TBX21 (T-bet)+ FCRL2+; CR2 (CD21) low, CD27−, IgM-Dominated, Unswitched, Not Clonally Expanded", "cl_id": "CL:0000788", "parent": "b_cell", "notes": "Enriched in liver, bone marrow and spleen; low CR2/CD27; IgM-dominated and unswitched-resembling; not clonally expanded in healthy donors; expands with challenge/ageing (SLE, malaria vaccination). Distinct from tumor-associated atypical B cells (FCRL4+ FCRL5+)."},
  {"type": "cell_identity", "id": "plasma_cell_itga8_cercam_tissue_resident", "action": "create", "title": "Tissue-Resident Quiescent Plasma Cell — CD38+ XBP1+ SDC1+ ITGA8+ CERCAM+; IgA2-Biased in Gut; >20% IgG2 in BM/Liver/Spleen", "cl_id": "CL:0000786", "parent": "plasma_cell", "notes": "Jejunum lamina propria + liver + bone marrow; quiescent, long-lived, tissue-resident; highest SHM of the B lineage; distal isotypes (IgG4, IgG2, IgA2) carry the most mutations (sequential class switching); clones are tissue-restricted (2-tissue sharing)."},
  {"type": "cell_identity", "id": "cd8_t_emra_cx3cr1_blood_restricted", "action": "create", "title": "CX3CR1+ Blood-Rich Effector-Memory / EMRA CD8+ T Cell — Absent from Lymph Node and Gut", "cl_id": "CL:0000908", "parent": "cd8_t_cell", "notes": "CX3CR1+ Tem/emra_CD8; blood-rich (blood, BM, lung, liver) but absent from LN and gut; clone-sharing with Trm/em_CD8 (CRTAM+) indicates Tem->Trm conversion and a common naive precursor."},
  {"type": "cell_identity", "id": "cd8_t_trm_crtam_itgad_wide_tissue", "action": "create", "title": "CRTAM+ Trm/Em CD8+ T Cell — Spleen / BM Enriched; CRTAM Protein Induced Only After TCR Stimulation", "cl_id": "CL:0000905", "parent": "cd8_t_trm_znf683", "notes": "Spleen and bone marrow, lower in LN/lung; absent from jejunum; CRTAM is post-translationally regulated so protein appears only post-activation while transcript is constitutive; ITGAD (CD11d) also marks a CD52-CD127- alphabet T fraction."},
  {"type": "cell_identity", "id": "cd4_t_trm_ccr9_itgae_gut_th1_th17", "action": "create", "title": "CD4+ Tissue-Resident Memory T Cell (Trm Th1 / Th17) — CCR9+ ITGAE (CD103)+ ITGA1 (CD49a)+; Gut and Lung", "cl_id": "CL:0000905", "parent": "cd4_t_cell", "notes": "Jejunum/ileum and lung; hosts the dominant clonal expansion of the CD4 compartment; most expanded clones (>20 cells) shared across >=5 tissues — systemic nature of tissue-resident memory."},
  {"type": "cell_identity", "id": "mait_traj33_trama_antigen_axis", "action": "create", "title": "MAIT Cell — TRAV1-2+ SLC4A10+ with Tissue-Specific TRAJ Usage (TRAJ33 spleen/liver; TRAJ12 liver; TRAJ29/TRAJ36 jejunum)", "cl_id": "CL:0000911", "parent": "t_cell", "notes": "TRAJ bias implies distinct MR1-presented antigen pools per tissue; TCRbeta V usage remains diverse; cross-tissue MAIT type in Domínguez Conde 2022."},
  {"type": "cell_identity", "id": "ilc3_pcdh9_nk_intermixed", "action": "create", "title": "ILC3 — PCDH9+ Small Cross-Tissue Cluster (Mixed with NK Compartment; No Productive TCR Chains)", "cl_id": "CL:0001069", "parent": "immune_cell", "notes": "PCDH9 as the distinguishing marker; small population partly intermingled with FCGR3A+/NCAM1+ NK clusters; NK/ILC clusters contain no productive TCR chains in Domínguez Conde 2022."},
  {"type": "feature", "id": "bc_plasma_cell_tissue_restricted_vs_memory_b_multitissue_clonal_sharing", "action": "create", "title": "B-Cell Clonal Sharing Geometry — Plasma-Cell Clones Restricted to 2 Tissues, Memory-B Clones Shared Across >=5 Tissues", "cl_id": null, "parent": null, "notes": "Three clonal-sharing classes: 2-tissue (spleen/liver/BM; plasma cells and long-term tissue-restricted memory), 3-4 tissue, and >=5 tissue (memory B cells; broad recirculation). Opposite geometry to T-cell memory, where the most expanded CD4 Trm clones are >=5-tissue shared."}
]
```