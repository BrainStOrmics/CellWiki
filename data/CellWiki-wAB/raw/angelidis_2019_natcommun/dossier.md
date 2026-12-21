# Angelidis et al. 2019 — An Atlas of the Aging Lung Mapped by Single-Cell Transcriptomics and Deep Tissue Proteomics

**Reference:** Angelidis, I. et al. *Nature Communications* 10, 963 (2019). DOI 10.1038/s41467-019-08831-9. IF 14.7.

---

## 1. Study Architecture & Data Flow

A **dual-modality aging atlas of the mouse lung** built on 3-mo (n=8) vs 24-mo (n=7) C57BL/6 cohorts, paired with two orthogonal validation arms that are the paper's distinctive contribution:

| Layer | Cohort | n | Platform | Output |
|---|---|---|---|---|
| **Single-cell transcriptome** | 3-mo vs 24-mo | 8 vs 7 mice | Drop-seq (whole-lung suspension) | 14,813 cells (7,672 young / 7,141 old), 36 clusters → **30 cell types** |
| **Bulk transcriptome** | 3-mo vs 22-mo | 3/age | Bulk RNA-seq | deconvolution reference; flow-sorted AM & AT2 confirmation (n=4/age) |
| **Deep proteome** | 3-mo vs 24-mo | 4/age | Q-Exactive shotgun MS, MaxQuant 1.4.3.20; PRIDE **PXD012307** | 5,212–5,138 proteins; 213 regulated (FDR<10%) |
| **Solubility proteome** | 3-mo vs 24-mo | 4/age | **QDSP** (sequential detergent extraction) | 74 proteins (8 ECM) solubility-altered |

**Processing:** consensus highly variable genes (present in >4 mice) → ICA (30 comps) → tSNE + Louvain → 36 clusters. Silhouette = **−0.074** across mice (an explicit admission that inter-mouse separation is weak — age effects dominate cluster structure). Cell-cycle genes regressed out; proliferating cluster more frequent in young (**p<0.001**) and resolves onto T cells, type-2 pneumocytes, and alveolar macrophages — a compositional signature of **young-lung turnover**, not a distinct lineage.

**Annotation validation:** `matchSCore` against the Mouse Cell Atlas (good for lung, weak for blood — with red blood cells used as a deliberate positive control); ImmGen/xCell Fisher enrichment; **flow-sorted bulk RNA-seq of AM and AT2** confirmed scRNA-seq DE genes.

---

## 2. Three Analysis Modules That Define the Paper

### 2.1 The Aging Transcriptional-Noise Meter
A methodological novelty worth capturing as a first-class **feature**. Noise is quantified per cell type after **UMI downsampling**, using expression-binned lowest-CV genes, then **Euclidean distance to the cell-type mean**; corroborated by a **1−Spearman** alternative metric to guard against variance-binning artifacts. Transcriptional noise increases in **most cell types** (Wilcoxon adj p<0.05), in both mouse-averaged and per-cell metrics. Interpretation: **loss of epigenetic constraint**. Type-2 pneumocytes are the exemplary noisy/hyper-responsive type.

### 2.2 Ambient mRNA-Control Pipeline
An explicit and reusable disambiguator: **153 ambient genes** flagged from empty-bead barcodes (~10 UMI tail); `Scgb1a1` is detected in ~100% of cells and serves as the canonical soup transcript. **112 genes are retained for DE testing** (i.e., filtered but not all dropped). This is the operational ancestor of the `ambient_rna_contamination` feature already in the KB and should be cross-referenced, not restated.

### 2.3 Deconvolution + Compositional MDS (with an Honest Caveat)
Dirichlet-regression proportions (`DirichletReg`) → isoMDS separates young vs old lungs at **p<0.005**. The authors **explicitly flag composition as a confounder** when reading bulk age-DE as cell-intrinsic. The key biological readouts: **ciliated:club ratio increases with age** (validated independently by bulk deconvolution *and* by Foxj1/CC10 immunostaining — **2,647 cells, 28 airways, 2 mice/age**), plus increased CD4+/CD8+ T cells, eosinophils, and classical monocytes.

---

## 3. Cell-Type-Resolved Aging States

### 3.1 Alveolar Macrophages — 125 DE genes
- **↓ *Ear1, Ear2*** (eosinophil-associated ribonucleases — antiviral; loss of innate antiviral reserve).
- **↑ *Cebpb*** (master TF of the myeloid acute-phase/inflammaging program).
- **↑ injury/repair triad *Spp1, Gpnmb, Mfge8*** — a **GPNMB/SPP1/EAR-regression state** that prefigures the lipid-associated/scar macrophage programs catalogued elsewhere. Note `Mfge8` (efferocytosis) — i.e., the aged AM simultaneously engages repair and loses antiviral defense.

### 3.2 AT2 — 121 DE genes; the paper's metabolic centerpiece
- **↑ MHC-I *H2-K1, H2-Q7, H2-D1, B2m*** — validated by **flow cytometry on Epcam+ cells** (the single most robust protein-level transcript confirmation here).
- **↑ *Scd1*** (Δ9-desaturase) — survival/stress-lipid axis.
- **↑ Nrf2 (*Nfe2l2*) oxidative-stress signature** — **divergent from club cells**, where the same signature *falls*.
- **↑ mTOR signaling** (also present in club cells; **absent in ciliated and goblet cells** — i.e., mTOR activation is a secretory/progenitor-proximal trait).
- **↑ cholesterol biosynthesis** — the top enriched category; bioinformatically predicted **SREBP/Srebf2 activation** with **reduced *Insig1*** and **25 Insig1-repressed targets** up.
- **Phenotyped lipid accumulation:** LipidTox in proSP-C+ AT2 and **Nile-red flow MFI ↑** in CD45− FSC-hi/lo fractions (not CD45+).

**Lipofibroblasts are the only other cell type with the cholesterol-biosynthesis increase** — a striking, specific **AT2–lipofibroblast metabolic co-aging axis** (the lipofibroblast is the canonical vitamin-A/lipid-feeding niche partner of AT2).

### 3.3 Club Cells — the divergent-responder controls
**↓ Nrf2/oxidative-stress response** (opposite sign to AT2), ↑ mTOR, ↓ club:ciliated ratio. Ciliated/goblet cells show **no mTOR increase** — giving a clean three-way **sector specificity** (AT2+club = mTOR↑; ciliated+goblet = mTOR-neutral; Nrf2↑ in AT2 but ↓ in club).

### 3.4 Mesenchyme
- **↑ *Il1b* signature** restricted to **capillary endothelial, mesothelial, and smooth muscle cells** — a vascular/mesothelial inflammaging subset, not a pan-mesenchymal effect.
- **Interstitial fibroblasts and mesothelium express *Col14a1* and *Dcn***; **lipofibroblasts are *Col14a1*-low** — an operational discriminator against the lipofibroblast identity already in the KB.

### 3.5 Myeloid & Lymphoid
- Broad **↑ IFN-γ and ↓ *Il10***.
- **↑ Stat1 targets in classical monocytes (*Ly6c2+*) but NOT non-classical (*Ly6c2−*)** — a monocyte-subset-restricted interferon priming, relevant to the KB's `nonclassical_monocyte_cx3cr1_homing` vs classical monocyte entries.
- **Megakaryocytes: rare (<1%; 43 cells) but tissue-resident** — an under-appreciated pulmonary megakaryocyte niche.

---

## 4. The ECM/Matrisome–Proteome Axis (Transcriptome–Proteome Decoupling)

Whole-lung MS found **213 regulated proteins** and, among them, **32 matrisome proteins altered**. The headline result is a **two-direction decoupling**:

| Molecule | mRNA (sn/cell) | Protein (MS) | Solubility (QDSP) | Localization |
|---|---|---|---|---|
| **Collagen IV** (all basement-membrane Col4 genes) | **↓** (in-situ PLISH of *Col4a1* confirms ↓) | **↑** | largely unchanged | ↑ protein concentrated **around airways and vessels** (IF) |
| **Collagen XVI** | — | ↑ | — | — |
| **Collagen XIV** (FACIT; binds Decorin, regulates TGF-β) | — | **↓** | altered | — |
| **Collagen III** | — | ↓ | — | — |
| **Fraser-syndrome complex** (Fras1, Frem1, Frem2) | — | ↓ abundance, **↑ solubility** | altered | **mesothelium-restricted in adult lung** (links epithelial basement membrane to mesenchyme) |
| **Lamc1** | unchanged | unchanged | unchanged | deliberate **basement-membrane negative control** |

**Mechanistic reading:** Collagen IV mRNA falls while protein accumulates — consistent with long protein half-life and/or reduced turnover, i.e., **matrix aging is a proteostatic, not transcriptional, phenomenon**. Collagen XIV loss + Fraser-complex destabilization points at **impaired Decorin–TGF-β buffering** and **epithelial-BM-to-mesenchyme mechanical coupling failure**.

**QDSP framing:** 74 proteins with altered detergent solubility (8 ECM); PCA of **432 secreted proteins** separated fractions on **PC1** and age on **PC4**. Crucially, **most ECM proteins are NOT crosslink-altered** — solubility per se is not the dominant aging axis, meaning the Collagen IV signal is abundance, not insolubilization.

---

## 5. Method Parameters (for assay reuse)

- **Clustering:** consensus HVG (>4 mice) → ICA 30 comps → tSNE/Louvain; Louvain default in Seurat.
- **Upstream regulators:** **IPA** (|z|>2, overlap p>7).
- **Deconvolution:** `DirichletReg` proportions; MDS via `isoMDS`.
- **Proteomics:** Q-Exactive; MaxQuant 1.4.3.20; PRIDE PXD012307.
- **Code/data:** theislab.github.io/LungAgingAtlas.

---

## 6. Caveats the Paper Owns
1. **Ambient mRNA** (153 genes; Scgb1a1 pervasive) — 112 kept for DE.
2. **Two single-mouse clusters removed** as batch artifacts.
3. **Inter-mouse clustering separation is poor** (silhouette −0.074) — cluster boundaries are largely age-neutral, which is a *positive* for cell-type identity but limits within-type subclustering.
4. **Compositional shifts confound bulk DE**.
5. **RNA–protein discordance is real and specific** (Collagen IV) despite strong overall 2D annotation enrichment concordance.
6. **Flow cytometry on Epcam+ / proSP-C+ / Nile-red** — only a handful of the 121–125 DE genes got protein validation.

---

## 7. Integration Points With Existing KB

- Reuse `ambient_rna_contamination` (add Scgb1a1-soup exemplar, 153-gene/112-retained protocol).
- `alveolar_macrophage_cd69_resident` → aging substate extension (Ear1/Ear2↓, Cebpb↑, Gpnmb/Spp1/Mfge8↑).
- `at2_quiescent_wif1_hhip` → aging AT2 state (MHC-I↑, Scd1↑, Nrf2↑, SREBP/Insig1↓, lipid accumulation).
- `lipofibroblast_human_lung` → mouse ortholog + cholesterol-biosynthesis co-aging with AT2.
- `airway_club_cell` → Nrf2-down/mTOR-up; club:ciliated ratio decline; cross-link to `airway_proximodistal_mucous_metaplasia_gradient` and `airway_ciliated_cell_cdhr3_foxj1` (Foxj1 IHC-validated expansion).
- `nonclassical_monocyte_cx3cr1_homing` → differential Stat1 priming vs classical Ly6c2+ monocytes.
- `megakaryocyte` → pulmonary tissue-resident niche.
- `fibrotic_neck_tnfsf12_pdgfb_samphi_to_sames_axis` / matrisome features → Collagen XIV/Decorin/TGF-β buffering and Fraser complex.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "angelidis2019_aging_mouse_lung_dropseq_proteomics",
    "action": "create",
    "title": "Aging Mouse Lung Atlas — Drop-seq scRNA-seq + Bulk RNA-seq + Deep Shotgun Proteomics + QDSP Solubility Profiling (Angelidis 2019; 3-mo vs 24-mo, 14,813 cells, 30 cell types)",
    "cl_id": null,
    "parent": null,
    "notes": "Drop-seq 3-mo (n=8) vs 24-mo (n=7) whole-lung; 14,813 cells / 36 clusters / 30 cell types; bulk validation 3-mo vs 22-mo (n=3) and flow-sorted AM+AT2 bulk RNA-seq (n=4/age); Q-Exactive MS proteomics 5,212-5,138 proteins (PRIDE PXD012307) + QDSP detergent-solubility; primary paper for aging transcriptional-noise meter; code/data at theislab.github.io/LungAgingAtlas."
  },
  {
    "type": "assay",
    "id": "dropseq_scrna_whole_lung_angelidis2019",
    "action": "create",
    "title": "Drop-seq Whole-Lung Single-Cell RNA-seq Workflow (consensus HVG >4 mice, ICA 30 comps, tSNE+Louvain; ambient-barcode filtering)",
    "cl_id": null,
    "parent": null,
    "notes": "Cell QC 14,813 (7,672 young / 7,141 old); 36 clusters; silhouette -0.074 across mice; cell-cycle genes regressed; upstream regulatory analysis via IPA (|z|>2, overlap p>7); matchSCore vs Mouse Cell Atlas; ImmGen/xCell Fisher annotation; two single-mouse clusters removed as artifacts."
  },
  {
    "type": "assay",
    "id": "qdsp_detergent_solubility_proteomics",
    "action": "create",
    "title": "QDSP — Sequential Detergent-Solubility Profiling Proteomics (extract-fraction shotgun MS; PC1=fraction, PC4=age, 432 secreted proteins)",
    "cl_id": null,
    "parent": null,
    "notes": "Sequential detergent extraction of aged vs young lung; 74 proteins (8 ECM) with altered solubility; PCA of 432 secreted proteins separates fractions on PC1 and age on PC4; shows most ECM proteins are NOT crosslink-altered; complementary arm to whole-tissue shotgun MS (MaxQuant 1.4.3.20, PRIDE PXD012307)."
  },
  {
    "type": "assay",
    "id": "bulk_deconvolution_dirichlet_mds",
    "action": "create",
    "title": "Bulk RNA-seq Cell-Proportion Deconvolution (DirichletReg) + isoMDS Compositional Separation of Age (p<0.005)",
    "cl_id": null,
    "parent": null,
    "notes": "Dirichlet regression proportions from scRNA reference applied to bulk RNA-seq; isoMDS separates 3-mo vs 22-mo at p<0.005; authors explicitly flag composition as a confounder for interpreting bulk age-DE; validated ciliated:club ratio increase and T cell/eosinophil/classical monocyte expansion."
  },
  {
    "type": "feature",
    "id": "aging_transcriptional_noise_increase",
    "action": "create",
    "title": "Aging Transcriptional Noise Increase (UMI-downsampled, expression-binned lowest-CV genes, Euclidean distance to cell-type mean; corroborated by 1-Spearman)",
    "cl_id": null,
    "parent": null,
    "notes": "Wilcoxon adj p<0.05 in most cell types; confirmed by mouse-averaged and 1-Spearman alternative metrics; interpreted as loss of epigenetic constraint/deregulated control; type-2 pneumocytes exemplary; method designed to avoid variance-binning artifacts via downsampling."
  },
  {
    "type": "feature",
    "id": "lung_inflammaging_il6_il1b_tnf_ifng_axis",
    "action": "create",
    "title": "Lung Inflammaging Program — II6/Il1b/Tnf/Ifng up, MHC-I up, Ig genes up, Pparg/Il10 down, mitochondrial OXPHOS down",
    "cl_id": null,
    "parent": null,
    "notes": "Broad age-upregulation across cell types; IFN-gamma signature up and Il10 down; Stat1 targets selectively induced in classical (Ly6c2+) but not non-classical (Ly6c2-) monocytes; reduced OXPHOS; Il1b signature restricted to capillary endothelial, mesothelial and smooth muscle cells (not all mesenchyme)."
  },
  {
    "type": "feature",
    "id": "aged_at2_metabolic_remodeling_cholesterol_srebp_insig1",
    "action": "create",
    "title": "Aged AT2 Metabolic Remodeling — cholesterol biosynthesis (SREBP/Srebf2 predicted active, Insig1 reduced, 25 Insig1-repressed targets up) + Scd1 + Nrf2 + mTOR; neutral lipid accumulation (LipidTox, Nile red flow)",
    "cl_id": null,
    "parent": null,
    "notes": "121 DE genes; cholesterol biosynthesis top enriched category and shared only with lipofibroblasts; SREBP activation inferred with Insig1 down; LipidTox in proSP-C+ AT2 and Nile-red MFI increase in CD45- FSC-hi/lo (not CD45+); Nrf2/oxidative-stress up here but DOWN in club cells; mTOR up in AT2+club but not ciliated/goblet."
  },
  {
    "type": "feature",
    "id": "aging_mhc1_upregulation_epithelial_flow_validated",
    "action": "create",
    "title": "Aging MHC Class I Upregulation in AT2 (H2-K1, H2-Q7, H2-D1, B2m) — Flow-Cytometry Validated on Epcam+ Cells",
    "cl_id": null,
    "parent": null,
    "notes": "One of the few age-DE signatures with protein-level validation in this study (flow on Epcam+ cells); part of the broader MHC-I-up inflammaging theme; contrasts with the proteome-level Collagen IV mRNA-protein decoupling."
  },
  {
    "type": "feature",
    "id": "aged_alveolar_macrophage_gpnmb_spp1_ear_loss",
    "action": "create",
    "title": "Aged Alveolar Macrophage State — Ear1/Ear2 (antiviral ribonuclease) loss, Cebpb up, injury/repair Spp1/Gpnmb/Mfge8 up (125 DE genes)",
    "cl_id": null,
    "parent": null,
    "notes": "Loss of eosinophil-associated ribonuclease antiviral defense (Ear1/Ear2) concurrent with acquisition of a GPNMB/SPP1/MFGE8 repair-efferocytosis state; conceptually prefigures lipid-associated / scar macrophage programs; Cebpb as candidate TF driver."
  },
  {
    "type": "feature",
    "id": "at2_lipofibroblast_cholesterol_coaging_axis",
    "action": "create",
    "title": "AT2–Lipofibroblast Cholesterol-Biosynthesis Co-Aging Axis (the only two lung cell types with age-increased cholesterol biosynthesis genes)",
    "cl_id": null,
    "parent": null,
    "notes": "Cell-type specificity claim: cholesterol biosynthesis increased in AT2 AND lipofibroblasts exclusively; aligns with the canonical AT2-lipofibroblast lipid/vitamin-A niche partnership; lipofibroblasts are Col14a1-low vs interstitial fibroblasts/mesothelium Col14a1+ Dcn+."
  },
  {
    "type": "feature",
    "id": "collagen_iv_mrna_protein_decoupling_aging",
    "action": "create",
    "title": "Aging Collagen IV mRNA–Protein Decoupling — mRNA down (in-situ PLISH validated) but basement-membrane protein UP around airways and vessels",
    "cl_id": null,
    "parent": null,
    "notes": "All basement-membrane Col4 genes down at mRNA yet up at protein (IF: periairway/perivascular); QDSP shows solubility NOT altered, so the effect is abundance not crosslinking; Lamc1 is the unchanged basement-membrane negative control; featured as the canonical transcriptome-proteome decoupling example in aged lung matrisome."
  },
  {
    "type": "feature",
    "id": "aged_lung_matrisome_remodeling_32_proteins",
    "action": "create",
    "title": "Aged Lung Matrisome Remodeling (32 matrisome proteins altered) — Collagen XVI up; Collagen XIV (FACIT/Decorin-binding, TGF-beta-regulating) down + solubility-altered; Collagen III down; Fraser complex (Fras1/Frem1/Frem2) reduced abundance + increased solubility, mesothelium-restricted",
    "cl_id": null,
    "parent": null,
    "notes": "213 regulated proteins total (FDR<10%); 32 matrisome; Fraser-syndrome complex is mesothelium-restricted in adult lung and bridges epithelial basement membrane to mesenchyme; Collagen XIV loss implies impaired Decorin-TGF-beta buffering; Lamc1 unchanged as control; 2D annotation enrichment shows strong positive transcriptome-proteome concordance overall."
  },
  {
    "type": "feature",
    "id": "aged_airway_ciliated_club_ratio_shift",
    "action": "create",
    "title": "Aged Airway Ciliated:Club Ratio Shift (ciliated expanded relative to club; Foxj1/CC10 immunostaining-validated: 2,647 cells, 28 airways, 2 mice/age)",
    "cl_id": null,
    "parent": null,
    "notes": "Independent validation via bulk deconvolution AND immunostaining; club cells show Nrf2-down/mTOR-up while ciliated and goblet cells show no mTOR increase; pairs with the proximodistal mucous gradient feature; identifies a compositional shift that confounds bulk airway age-DE."
  },
  {
    "type": "feature",
    "id": "ambient_scgb1a1_soup_filtering_protocol",
    "action": "update",
    "title": "Ambient RNA Contamination (Droplet Soup) — with Scgb1a1 pervasive-soup exemplar and 153-gene / 112-retained filtering protocol",
    "cl_id": null,
    "parent": null,
    "notes": "UPDATE of existing ambient_rna_contamination feature: add Angelidis 2019 quantification — 153 ambient genes detected from empty-bead barcodes (~10 UMI tail), Scgb1a1 detected in ~100% of cells as canonical soup transcript, 112 genes retained for differential testing after filtering."
  },
  {
    "type": "cell_identity",
    "id": "alveolar_macrophage_aged_gpnmb_spp1",
    "action": "create",
    "title": "Aged Alveolar Macrophage State (Ear1/Ear2-low, Cebpb-high, Spp1+/Gpnmb+/Mfge8+ repair-efferocytosis state; 125 DE genes)",
    "cl_id": "CL:0000583",
    "parent": "alveolar_macrophage_cd69_resident",
    "notes": "Age-acquired substate of lung-resident alveolar macrophage; loss of antivirality-associated Ear ribonucleases with gain of injury/repair genes; part of lung inflammaging."
  },
  {
    "type": "cell_identity",
    "id": "at2_aged_high_cholesterol_lipid_loaded",
    "action": "create",
    "title": "Aged Alveolar Type 2 Cell State (MHC-I-high, Scd1-high, Nrf2-high, SREBP-active/low-Insig1 cholesterol biosynthesis, mTOR-high, neutral-lipid-accumulated; 121 DE genes)",
    "cl_id": "CL:0002063",
    "parent": "at2_quiescent_wif1_hhip",
    "notes": "Aging substate of AT2; validated by Epcam+ flow for MHC-I and by LipidTox/Nile-red for neutral lipids; shared cholesterol-biosynthesis program with lipofibroblasts; highest transcriptional noise exemplar."
  }
]
```