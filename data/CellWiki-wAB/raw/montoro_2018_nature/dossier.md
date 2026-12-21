# CellWiki v3 Dossier — Montoro et al. 2018 (*Nature*)

**Reference:** Montoro, D. T., et al. (2018). A revised airway epithelial hierarchy includes CFTR-expressing ionocytes. *Nature*. 10.1038/s41586-018-0393-7. IF 50.5, weight 46.5.

---

## 1. Study Scope & Experimental System

Adult **murine tracheal epithelium** (proximal and distal segments), with validation in murine submucosal glands (SMG), nasal respiratory epithelium, olfactory neuroepithelium, **human bronchi**, and **ferret** basal-cell ALI cultures. The central claim is a **revised airway epithelial lineage hierarchy**: basal cells are the direct multipotent source of *all* luminal lineages including rare specialized types (tuft, neuroendocrine, **ionocyte**), while club cells are the principal proximal source of ciliated and goblet cells. A previously undescribed **pulmonary ionocyte** — a Foxi1-driven cell type expressing the vast majority of airway *Cftr* — is introduced.

### Assays deployed
| Modality | Details |
|---|---|
| **3′ droplet scRNA-seq** | 7,193 EpCAM+ mouse tracheal epithelial cells, n=6 mice; 53.5% basal; 1,873 contaminating non-epithelial cells removed; doublets excluded (>3,700 genes/cell) |
| **Full-length plate scRNA-seq** | 301 cells (proximal/distal) for consensus marker calling (FDR<0.01 LRT in both platforms) |
| **Pulse-Seq (lineage tracing)** | 66,265 mG+/mT+ profiles; Krt5-CreER/LSL-mT/mG; days 0/30/60; n=3 mice/time point; quantile-regression labelling rate β |
| **Clustering/trajectory** | Infomap kNN clustering; diffusion maps (DC1/2 vs DC2/3 branch); PCA of 17,700 Pulse-Seq club cells (PC-1 basal→club; PC-2 proximodistal + hillock module) |
| **smFISH / IF** | RNAscope FOXI1/CFTR in human bronchi; Foxi1-GFP reporter; Atp6v0d2/Cftr/Chga/Krt13/Trp63/Scgb1a1/EdU co-staining |
| **Physiology** | μOCT (ASL depth, CBF, reflectance); particle-tracking microrheology (mucus viscosity); Ussing/short-circuit current (CFTRinh-172, GlyH101) |
| **CRISPR activation** | dCas9-VP64/p65 Foxi1-TA in ferret basal-cell ALI; sgRNA reverse transfection → ΔIsc |

---

## 2. Revised Lineage Hierarchy

- **Basal (Trp63+ Krt5+)** — 53.5% of droplet cells, self-renewing (labelled fraction flat across 60 days). **Direct parent** of club, tuft (both subtypes), neuroendocrine, and ionocyte at comparable rates.
- **Club (Scgb1a1+)** — labelled fastest; selectively generates ciliated and goblet cells, plus the **hillock** Krt4+/Krt13+ state. Less frequently the direct source of tuft/ionocyte/NE (Scgb1a1-CreER traces: tuft 0.6%→6.3% day 0→30; ionocytes 2.9%; NE 2.5%→2.6%).
- **Ciliated (Foxj1+ Cdhr3+)** — derived from club cells at homeostasis; no basal→ciliated trajectory detected.
- **Goblet (Foxq1+ Gp2+)** — via club-cell intermediary; slower labelling.
- **Hillock** — contiguous stratified Krt4+Krt13+ clusters lacking luminal ciliated cells: Trp63+Krt13+ basal → Scgb1a1+Krt13+ luminal club; EdU+ fraction 7.7% (95% CI 4.8–10.5%) vs 2.4% non-hillock; club lineage label declines 10.2% (day 5) → 5.2% (day 80); faster basal→club turnover inside hillocks.

> **Caveat:** NE cells recovered only in proximal samples (regional sampling bias); ionocytes 0.39% of epithelial cells → absent from one WT replicate; Cfrt transcript-level CF phenotype in actual patients undetermined; Foxi1-KO shows compensatory forskolin currents (like *Cftr*-mutant mice), ASL depth/pH unchanged.

---

## 3. Pulmonary Ionocyte (novel, <1% of epithelial cells)

**Definition.** Very rare, previously undescribed epithelial type (~1,038 ± 501 per trachea; 0.42% of profiled mouse cells; 0.39% of all epithelial cells). Foxi1-GFP reporter+; sparsely distributed with lateral **cytoplasmic appendages**; also in SMG, nasal respiratory and olfactory neuroepithelium.

**Core markers:** **Foxi1** (master TF), **Ascl3** (FDR<0.0001 LRT), **Cftr** (FDR=0.00103; 0.000361 Pulse-Seq), **Atp6v1c2 / Atp6v0d2** (V-ATPase subunits; uniquely anti-ATP6v0d2 immunoreactive), **Cochlin** (secreted antibacterial), plus pan-airway Sox2 / Ttf1 (Nkx2-1), Tff1.
**Negative for:** Trp63, Scgb1a1, Foxj1, Gnat3, Chga, Tff2.

**CFTR dominance:** ionocytes express **54.4% of all detected Cftr transcripts** (vs 1.5% ciliated; qRT-PCR 191.6-fold vs ciliated, 158.1-fold vs bulk EpCAM+).

**Human counterpart:** FOXI1+ ASCL3+ CFTR+ (FDR<10⁻¹⁰ LRT), **0.5–1.5%** of conducting airway epithelium; RNA FISH FOXI1/CFTR co-detection in 3 human bronchi; 78,217-cell human bronchial dataset (n=1) confirms **human pulmonary ionocytes are the major source of CFTR**. Low-level CFTR also in scattered basal/secretory cells. FOXI1-TA increases ionocyte gene expression (Plasschaert et al.).

**Genetics/function:** Foxi1-KO → Ascl3 −96.3%, Cftr −87.6%; Ascl3-KO → moderate reductions (Cftr −0.82, Foxi1 −0.75, Ascl3 −10.28 ΔΔCT; Trp63/Scgb1a1/Foxj1 unchanged). Foxi1-KO μOCT: ↑mucus viscosity, ↑reflectance intensity, ↑CBF (compensatory mechanical load), increased ΔIeq (forskolin + CFTRinh-172-sensitive). **Ferret Foxi1-TA** (n=4) induces Cftr (−1.39 ΔΔCT), Foxi1 (−5.37), Ascl3, Atp6v0d2, Atp6v1e1 and produces CFTR-inhibitor-sensitive ΔIsc (n=6 vs mock n=5). Speculated long-lived cellular target for CF gene therapy.

---

## 4. Specialized Rare Lineages

### Tuft cell (892 cells, n=15 mice)
Pan-tuft **Trpm5**; alarmins **Il25 + Tslp** (FDR<10⁻¹⁰); **Rgs13** (asthma GWAS, IgE/mast-cell degranulation link); Gnat3; lateral cytoplasmic extensions; high GPCR/taste-receptor repertoire (FDR<0.001 LRT).
- **tuft-1** — taste-transduction genes (p=2.07×10⁻¹⁴ hypergeometric), **Pou2f3**, **Gng13**.
- **tuft-2** — leukotriene biosynthesis (**Alox5ap/FLAP**, p=3.13×10⁻⁴), Ptprc FDR=0.064; TFs **Gfi1b, Spib, Sox9**.
- Immature tuft cluster also resolved; both subtypes generated directly from basal cells (basal-lineage tuft 0% day 0 → 22.9% [95% CI 0.17–0.30] day 30).

### Neuroendocrine (NE) cell
Solitary; **Ascl1** (FDR<0.0001), Chromogranin A, CD81 sorting. Direct basal parent. Proximal-restricted in this dataset.

### Goblet cell subsets (468 cells in Pulse-Seq cluster 13; 7 groups)
**Foxq1** (mucin regulator), **Gp2** (most enriched), Muc5ac, Tff2. Immature goblet (Gp2-low), **goblet-1** (Tff2, Tff1, Muc5b; Lmanl1, P2rx4), **goblet-2** (Dccp1–3 [ZG16B orthologs, bacteria-aggregating lectin], **Lipf** gastric lipase; validated by IF).

### Club cell proximodistal heterogeneity
**Nfia** = first club-enriched TF (FDR<0.01 LRT; Notch regulation). 105 DEGs distal vs proximal (FDR<0.05); **distally enriched Muc5b, Notch2, Il13ra1** (mucus metaplasia mediators). IL-13 induces Muc5ac+ goblet cells among Foxj1-GFP+ cells more strongly in distal cultures (n=6 mice, 4 conditions, Tukey HSD). Krt8/2 does not distinguish DC1/2 (canonical, k=555) from DC2/3 (hillock) paths.

---

## 5. Disease-Relevant Gene-to-Cell-Type Mapping (Asthma GWAS)

| GWAS gene | Cell type | Evidence |
|---|---|---|
| **Cdhr3** (rhinovirus receptor, severe childhood exacerbations) | **ciliated cell** | cell-type-enriched FDR<0.01 LRT (3′ droplet) |
| **Rgs13** | **tuft cell** | same; IgE-mediated mast-cell degranulation link |
| **Cftr** | **ionocyte** (54.4% of transcripts) | FDR=0.00103 / 0.000361 |

No significant batch effect across 6 replicates (all contributed to all clusters); high inter-replicate Pearson correlation (log₂ TPM+1).

---

## 6. Key Methodological Takeaways

1. **Cross-platform consensus markers** require FDR<0.01 LRT in *both* 3′ droplet and full-length plate data.
2. **Pulse-Seq β** (quantile-regression slopes, Wald test) is the quantitative readout of lineage flux — club fastest, goblet/ciliated slower, basal flat.
3. **Hillock PC-2 module** separates Krt13+ squamous differentiation from the PC-1 basal→club axis; newly labelled club cells carry high basal signature (Mann-Whitney U).
4. **Maturity scoring** via top-20 marker scores distinguishes mature vs immature tuft/goblet (basal and club down-sampled to 1,000).
5. **Rare-cell detection requires targeted sorting** (Foxi1-GFP / Foxj1-GFP) for qRT-PCR and an oversampled correlation zoom (288 rare cells in 7,193; 17 in 301).
6. **CFTRinh-172-sensitive ΔIeq may underestimate** true inhibitor-sensitive current (incomplete steady plateau).

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "montoro2018_mouse_tracheal_airway_epithelium_atlas",
    "action": "create",
    "title": "Mouse Tracheal Airway Epithelium scRNA-seq + Pulse-Seq Lineage-Tracing Atlas (Montoro 2018; 7,193 droplet + 301 plate cells, 66,265 Pulse-Seq profiles)",
    "cl_id": null,
    "parent": null,
    "notes": "Adult murine tracheal epithelium proximal/distal; 3' droplet (7,193 EpCAM+ cells, n=6 mice) + full-length plate (301 cells) integrated; Pulse-Seq Krt5-CreER/LSL-mT/mG at days 0/30/60 (66,265 mG+/mT+ profiles, n=3 mice/time point). Also murine SMG, nasal respiratory/olfactory epithelium, human bronchi (78,217 human bronchial profiles, n=1) and ferret ALI validation. 1,873 contaminating non-epithelial cells removed; doublets excluded (>3,700 genes/cell)."
  },
  {
    "type": "cell_identity",
    "id": "ionocyte_pulmonary",
    "action": "update",
    "title": "Pulmonary Ionocyte (Foxi1+ Ascl3+ Cftr+ Atp6v0d2+ Cochlin+; 0.39–0.42% of airway epithelium; 54.4% of all Cftr transcripts)",
    "cl_id": null,
    "parent": "epithelial_cell",
    "notes": "EXACT existing ID reused. Montoro 2018 substantially expands this page: Foxi1 master TF, Ascl3 (FDR<0.0001 LRT), Atp6v1c2/Atp6v0d2 V-ATPase subunits (anti-ATP6v0d2 immunoreactive), Cochlin, Sox2/Ttf1(Nkx2-1) positive; negative for Trp63/Scgb1a1/Foxj1/Gnat3/Chga/Tff2. ~1,038±501 per trachea; lateral cytoplasmic appendages; also in SMG, nasal respiratory and olfactory neuroepithelium. Direct basal-cell parent (Pulse-Seq); Foxi1-KO Ascl3 -96.3%, Cftr -87.6%; Foxi1-KO mouse physiology: increased mucus viscosity, reflectance intensity, CBF, compensatory ΔIeq. Human counterpart FOXI1+ASCL3+CFTR+ (0.5-1.5%, FDR<1e-10); ferret dCas9-VP64/p65 Foxi1-TA induces CFTR-inhibitor-sensitive ΔIsc."
  },
  {
    "type": "cell_identity",
    "id": "basal_cell_proximal_airway",
    "action": "update",
    "title": "Airway Basal Cell — Multipotent Direct Parent of Club, Tuft, Neuroendocrine and Ionocyte Lineages (Trp63+ Krt5+; 53.5% of tracheal epithelium)",
    "cl_id": "CL:0002327",
    "parent": "epithelial_cell",
    "notes": "EXACT existing ID reused; Montoro 2018 lineage evidence: self-renewal (labelled fraction flat over 60 days Pulse-Seq); direct parent of club, tuft (both subtypes), NE and ionocyte at comparable rates; basal-lineage tuft cells 0% day 0 -> 22.9% (95% CI 0.17-0.30) day 30. Hillock substate = Trp63+Krt13+ basal cells seeding Krt4+Krt13+ hillocks. Krt8/2 does not distinguish DC1/2 vs DC2/3 paths. Proposed long-lived cellular target for CF gene therapy."
  },
  {
    "type": "cell_identity",
    "id": "airway_hillock_krt13_squamous",
    "action": "create",
    "title": "Airway Hillock Cell (Krt4+ Krt13+ Ecm1+ S100a11+ Cldn3+ Lgals3+ Anxa1+; Trp63+Krt13+ basal -> Scgb1a1+Krt13+ luminal stratum)",
    "cl_id": null,
    "parent": "epithelial_cell",
    "notes": "New squamous/transitional structure in pseudostratified ciliated tracheal epithelium: contiguous stratified cell groups lacking luminal ciliated cells. Markers: Krt4, Krt13 (FDR<1e-5 LRT), Ecm1, S100a11, Cldn3, Lgals3, Anxa1 (asthma/immunomodulation, FDR<1e-10). High turnover: EdU+ 7.7% (95% CI 4.8-10.5%) vs 2.4% non-hillock; club lineage label declines 10.2% day 5 -> 5.2% day 80. Faster basal->club turnover inside hillocks; trajectory distinct from canonical basal->club (DC1/2, k=555) branch (DC2/3, k=1,908)."
  },
  {
    "type": "cell_identity",
    "id": "airway_tuft_cell",
    "action": "create",
    "title": "Airway Tuft Cell (Trpm5+ Il25+ Tslp+ Rgs13+ Gnat3+; chemosensory, Type-2 alarmin source)",
    "cl_id": null,
    "parent": "epithelial_cell",
    "notes": "892 tuft cells (n=15 mice); apical tuft and lateral cytoplasmic extensions. Pan-tuft Trpm5, Il25+ Tslp+ (FDR<1e-10 LRT), Rgs13 (asthma GWAS gene, IgE-mediated mast-cell degranulation), Gnat3; high GPCR/taste-receptor expression (FDR<0.001 LRT) including Type I and Type II taste receptors (FDR<0.05 full-length). Direct basal-cell parent (basal-lineage tuft 0% -> 22.9% day 30); Scgb1a1-CreER club trace contributes minimally (0.6% -> 6.3%). Subtypes tuft-1 and tuft-2 plus immature tuft."
  },
  {
    "type": "cell_identity",
    "id": "airway_tuft1_pou2f3_gng13",
    "action": "create",
    "title": "Tuft-1 Cell — Taste-Transduction Subtype (Pou2f3+ Gng13+ Trpm5+; type I/II taste receptors)",
    "cl_id": null,
    "parent": "airway_tuft_cell",
    "notes": "Sub-cluster of 892 tuft cells; taste-transduction gene set hypergeometric p=2.07e-14; TF Pou2f3; marker Gng13 (IF-validated in vivo, n=3 mice, 4 replicates). Generated directly from basal cells at rates similar to tuft-2 (Extended Data Fig 8g)."
  },
  {
    "type": "cell_identity",
    "id": "airway_tuft2_alox5ap_gfi1b_spib",
    "action": "create",
    "title": "Tuft-2 Cell — Leukotriene-Biosynthesis Subtype (Alox5ap/FLAP+; TFs Gfi1b, Spib, Sox9; partial CD45/Ptprc)",
    "cl_id": null,
    "parent": "airway_tuft_cell",
    "notes": "Leukotriene biosynthesis gene set enrichment p=3.13e-4 (Alox5ap/FLAP); Ptprc/CD45 FDR=0.064; TFs Gfi1b, Spib, Sox9 (FDR<0.01 LRT). Marker Alox5ap (IF-validated, n=3 mice, 4 replicates). Basal-derived (both tuft subtypes from basal parents)."
  },
  {
    "type": "cell_identity",
    "id": "airway_goblet1_tff2_muc5b",
    "action": "create",
    "title": "Goblet-1 Cell (Tff2+ Tff1+ Muc5b+ Muc5ac+; secretory regulator Lmanl1, P2rx4)",
    "cl_id": "CL:0000160",
    "parent": "epithelial_cell",
    "notes": "Goblet subtype (log2FC>0.1, FDR<0.001 LRT, combined 3' datasets) within goblet cells defined by Foxq1 (mucin-regulating TF), Gp2 (most enriched), Muc5ac, Tff2. Tff2+ cells co-express Muc5ac (IF, n=3 mice, 4 replicates). Secretory regulators Lmanl1, P2rx4 (FDR<0.1). Goblet lineage proceeds via club-cell intermediary (slower Pulse-Seq labelling than club); 468-cell cluster 13 sub-clustering gave 7 groups including immature goblet."
  },
  {
    "type": "cell_identity",
    "id": "airway_goblet2_lipf_dccp",
    "action": "create",
    "title": "Goblet-2 Cell (Lipf+ secreted gastric lipase; Dccp1-3/ZG16B ortholog bacteria-aggregating lectins)",
    "cl_id": "CL:0000160",
    "parent": "epithelial_cell",
    "notes": "Goblet subtype marker Lipf (IF-validated, n=3 mice, 4 replicates); Dccp1-3 are ZG16B orthologs (bacteria-aggregating lectin, intestinal M-cell-like mucosal immunity axis). Gp2-high; Muc5ac+. Derived via club-cell intermediary from basal cells."
  },
  {
    "type": "cell_identity",
    "id": "airway_club_cell",
    "action": "create",
    "title": "Airway Club (Secretory) Cell (Scgb1a1+ Nfia+; Krt13+ hillock subset) — Proximodistal Heterogeneity",
    "cl_id": "CL:0000152",
    "parent": "epithelial_cell",
    "notes": "Fastest Pulse-Seq labelling rate (quantile-regression β); parent of ciliated (Foxj1+) and goblet cells at homeostasis; less frequent direct source of tuft/ionocyte/NE (Scgb1a1-CreER: tuft 6.3%, ionocyte 2.9% at day 30). Nfia = first club-enriched TF (FDR<0.01 LRT, Notch regulation). 105 DEGs distal vs proximal (FDR<0.05): distal-enriched Muc5b, Notch2, Il13ra1 drive greater IL-13 mucous metaplasia distally. 17,700 Pulse-Seq club cells: PC-1 = basal->club differentiation; PC-2 = proximodistal heterogeneity + hillock gene module. Hillock-associated Scgb1a1+Krt13+ club cells turn over faster (rank test on quantile-regression slopes)."
  },
  {
    "type": "cell_identity",
    "id": "airway_ciliated_cell_cdhr3_foxj1",
    "action": "create",
    "title": "Airway Ciliated Cell (Foxj1+ Cdhr3+; rhinovirus receptor / asthma GWAS; only 1.5% of Cftr transcripts)",
    "cl_id": "CL:0002145",
    "parent": "epithelial_cell",
    "notes": "Produced from club cells at homeostasis (no basal->ciliated trajectory detected in Pulse-Seq). Cdhr3 = rhinovirus receptor and asthma GWAS risk gene (severe childhood exacerbations), cell-type-enriched FDR<0.01 LRT. Express only 1.5% of detected Cftr transcripts (vs 54.4% ionocytes); Cftr qRT-PCR baseline for ionocyte comparison (191.6-fold ionocyte enrichment)."
  },
  {
    "type": "cell_identity",
    "id": "airway_neuroendocrine_cell",
    "action": "create",
    "title": "Solitary Pulmonary Neuroendocrine Cell (Ascl1+ Chromogranin A+ Chga+; CD81-sortable; proximal-restricted in dataset)",
    "cl_id": "CL:0000165",
    "parent": "epithelial_cell",
    "notes": "Ascl1 TF FDR<0.0001 LRT; Chromogranin A by immunostaining; CD81 used for sorting. Directly replenished by basal cells (Pulse-Seq), not from club cells (Scgb1a1-CreER Chga+ 2.5% day 0 vs 2.6% day 30). Recovered only in proximal tracheal samples -> regional sampling bias caveat."
  },
  {
    "type": "feature",
    "id": "pulmonary_ionocyte_cftr_dominance_axis",
    "action": "create",
    "title": "Pulmonary Ionocyte CFTR Dominance Axis (54.4% of airway Cftr transcripts; 191.6-fold vs ciliated; Foxi1 -> Ascl3 -> Cftr cascade)",
    "cl_id": null,
    "parent": null,
    "notes": "Quantitative transcriptional evidence that ionocytes are the dominant airway CFTR source: 54.4% of all detected Cftr transcripts vs ciliated 1.5%; qRT-PCR 191.6-fold enrichment vs ciliated cells (Foxj1-GFP, n=3), 158.1-fold vs bulk EpCAM+ (n=6). Foxi1 master TF; Foxi1-KO Ascl3 -96.3% and Cftr -87.6%; Ascl3-KO moderate reductions. Ferret Foxi1-TA (dCas9-VP64/p65) recapitulates gene activation and produces CFTR-inhibitor-sensitive ΔIsc. Human bronchi: FOXI1+ASCL3+CFTR+ cells 0.5-1.5% of epithelium (FDR<1e-10), confirmed by RNA FISH and 78,217-cell bronchial scRNA-seq. Caveat: CFTRinh-172-sensitive ΔIeq may underestimate true current (non-steady plateau); scRNA CFTR pattern in actual CF patients undetermined."
  },
  {
    "type": "feature",
    "id": "airway_proximodistal_mucous_metaplasia_gradient",
    "action": "create",
    "title": "Airway Proximodistal Mucous Metaplasia Gradient (distal club: Muc5b, Notch2, Il13ra1; 105 DEGs; IL-13 -> Muc5ac+ goblet cells)",
    "cl_id": null,
    "parent": null,
    "notes": "Full-length plate scRNA-seq, FDR<0.05 LRT: 105 club-cell DEGs distal vs proximal; distal-enriched Muc5b, Notch2, Il13ra1. IL-13 stimulation of distal vs proximal ALI cultures yields greater Muc5ac+ goblet differentiation among Foxj1-GFP+ cells (quantified, n=6 mice, 4 conditions, Tukey HSD). 17,700 Pulse-Seq club-cell PC-2 captures proximodistal heterogeneity co-loaded with the hillock gene module."
  },
  {
    "type": "feature",
    "id": "airway_hillock_squamous_turnover_program",
    "action": "create",
    "title": "Hillock Squamous Turnover Program (Krt4/Krt13 squamous module; EdU 7.7% vs 2.4%; faster basal->club flux inside hillocks)",
    "cl_id": null,
    "parent": null,
    "notes": "DECOMP of Krt13+ cells vs all cells (FDR<0.05 LRT; |log2FC|>1 highlighted) with MSigDB pathway enrichment (hypergeometric, -log10 FDR): adhesion/squamous differentiation (Cldn3, Ecm1, S100a11) and immunomodulation (Lgals3, Anxa1; FDR<1e-10). EdU+ Krt13+ co-stain: 7.7% hillock (95% CI 4.8-10.5%) vs 2.4% non-hillock (95% CI 1.8-3.1%), n=4 mice, LRT. Club lineage label 10.2% day 5 -> 5.2% day 80 (n=3). Lineage-labelled club cells carry higher basal signature (Mann-Whitney U) and sit at the basal->club PC-1 pole; hillock club cells produced at greater rate (quantile-regression slope rank test, Extended Data Fig 7d)."
  },
  {
    "type": "feature",
    "id": "basal_direct_multipotency_rare_airway_lineages",
    "action": "create",
    "title": "Basal Direct Multipotency — Comparable-Rate Production of Club, Tuft (1 & 2), Neuroendocrine and Ionocyte Lineages (vs club-cell minor contribution)",
    "cl_id": null,
    "parent": null,
    "notes": "Revised airway hierarchy: basal cells directly produce club, tuft-1, tuft-2, NE and ionocyte at comparable rates (Krt5-CreER Pulse-Seq, β quantile regression, Wald test, n=3 mice/time point). Basal-lineage tuft cells 0% day 0 -> 22.9% (95% CI 0.17-0.30) day 30 (LRT). Basal self-renewal: labelled fraction unchanged over time course. Contrast: Scgb1a1-CreER club trace contributes minimally to rare lineages (tuft 0.6% -> 6.3%; ionocyte 2.9%; NE 2.5% -> 2.6%). Club cells remain the main proximal source of ciliated and goblet cells (slower labelling)."
  }
]
```