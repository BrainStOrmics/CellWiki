# Habermann et al. (2020) — Pulmonary Fibrosis scRNA-seq Dossier

## Study Overview
- **Citation**: Habermann AC et al., *Science Advances* 2020; DOI 10.1126/sciadv.aba1972 (IF 11.7)
- **Design**: 10x Chromium 3′ scRNA-seq of **peripheral (subpleural) lung explants**; **114,396 cells**, **31 cell types/states**.
- **Cohort**: 20 pulmonary fibrosis (PF) lungs — IPF (n=12), chronic HP (n=3), NSIP (n=2), sarcoidosis (n=2), unclassifiable ILD (n=1) — vs 10 nonfibrotic control lungs (declined donors; 8/10 tobacco users).
- **Predominant cell lineage**: epithelial (37,325 EPCAM+ cells → 12 types/states); mesenchymal compartment small (5,232 cells).
- **Data/Code**: GEO **GSE135893**; github.com/tgen/banovichlab; SCTransform, no major batch effects.
- **External validation**: Seurat Transfer Anchors against GSE122960 (Reyfman) and GSE128033 (Morse) recover the key novel states.

## Epithelial Compartment
### Canonical lineage types
- **Basal (KRT5+ TP63+)** — proportion significantly increased in PF.
- **Ciliated**; **AT1 (AGER+ HOPX+ CAV1+)** — proportion decreased in PF; **caveat: HOPX has poor specificity in diseased lung** (also VIM, S100A4 poor mesenchymal specificity).
- **AT2 (SFTPC+ NKX2-1+)** — quantified decrease in PF by ISH.

### Secretory heterogeneity (4 subtypes)
- **SCGB1A1+ with MUC5AC and/or MUC5B** (airway-mucinous).
- **SCGB1A1+ SCGB3A2+** (classical club).
- **SCGB3A2+-only** — proportion **increased in PF**; carries alveolar-transcriptional input (NKX2-1, HOPX, CAV1, surfactant genes, MHC-II); in PF loses co-expression of SCGB1A1/MUC5B; **5.4% co-express SFTPC in control vs 13.7% in PF** by ISH.
- **MUC5B-predominant secretory** — separate SCGB1A1+ population, not restricted to SPDEF-hi/MUC5AC+ goblet-like cells; **MUC5B+ cells expand in PF** (scRNA-seq + ISH).

### Novel/aberrant states
- **Transitional AT2 (KRT8+ / aberrant basaloid-like)** — co-expresses residual AT2 program + **AT1 markers CAV1 and AGER**; SFTPC+/AGER+ confirmed in vivo by ISH in both control and PF; a subset expresses SCGB3A2; Slingshot pseudotime confirms branching AT2→AT1 and SCGB3A2+→transitional AT2→AT1 (robust across UMAP/PCA/linear methods); **SOX4** enrichment; **NR1D1** repressor near-undetectable in PF.
- **KRT5−/KRT17+ pathologic epithelial population** — **novel, nearly exclusive to PF** (rare in NSIP), present across all histopathologic patterns and in an **asymptomatic familial-IPF relative with mild CT changes** (= early-disease marker).
  - **Positive**: KRT17, EPCAM, TP63, **SOX9-hi**, SOX4, **MMP7-hi**, **ITGB6 (integrin αVβ6) — predominant source**, **CDKN2A/p16-hi**, CDH2 (N-cadherin), COL1A1, FN1, ECM collagens, distal epithelial genes (SOX9, NAPSA, ITGB6).
  - **Negative**: **KRT5−**, ACTA2−, PDGFRA−, S100A4−, other canonical fibroblast markers; retains NKX2-1 and cytokeratins.
  - **Spatial**: intimately overlies foci of **high collagen**; adjacent to SFTPC+ and SCGB3A2+ epithelial cells in PF (not control).
  - **Pathways**: cell adhesion/motility, p53 signaling, integrin signaling, MAPK/GSK3β/PKC-α downstream targets.
  - **Inferred origin**: Slingshot (PF-only cells) → transitional AT2 → (AT2 or SCGB3A2+); recapitulated by TooManyCells.
  - **TFBS**: SOX family enrichment + NR1D1 repressor. SOX4/SOX9 correlate with CDKN1A (senescence). RNA-ISH confirms KRT17/SOX9 colocalization in PF tissue.
  - **Caveats**: trajectory resolution insufficient to assign single cells; distinct from mouse "lineage-negative epithelial progenitors."
- **Proliferating epithelial cluster** present.

## Mesenchymal / Stromal Compartment (5,232 cells)
Fibroblast subtypes (overall ↑ in PF) share dysregulated genes but have unique signatures:
- **ACTA2+ myofibroblasts (αSMA+)** — ↑ in PF; αSMA+/LUM+/COL1A1+; spatially **subepithelial around large airways** and cystic remodeling.
- **HAS1-hi fibroblasts (novel)** — **exclusively from IPF lungs**; HAS1-hi, COL1A1+; ↑ **cellular stress**, **IL4/IL13 signaling**, **EMT programs (TWIST, SNAI1)**; localize **almost exclusively to immediate subpleural region**; increased maximum depth from pleura in PF → **possible invasive phenotype**.
- **PLIN2+ lipofibroblast-like** — ↑ in PF; **diffuse interstitial/perialveolar** distribution.
- **LUM+ pan-fibroblast** — expanded in PF.
- Also present: **smooth muscle cells**, **mesothelial cells**.

**Spatial zoning summary**: myofibroblasts (subepithelial/airway-adjacent) vs HAS1-hi (subpleural) vs PLIN2+/LUM+ (diffuse parenchymal).

## Ligand–Receptor / Niche Signaling (iTALK)
- **Fibroblast → epithelial axis is matrix-driven, via integrin receptors** — enriched for PF-differentially expressed genes. This mirrors the ITGB6(αVβ6) expression on KRT5−/KRT17+ cells and their intimate collagen contact.
- **Epithelial → mesenchymal** is a broader network: growth factors, cytokines, chemokines acting through integrins, Wnt co-receptors, other pathways.
- **Excluded from interactome**: HAS1-hi (subpleural, spatially separate); PLIN2+ and KRT5−/KRT17+ excluded from DE enrichment (insufficient control cells).

## Markers / Caveats
- **Poor-specificity markers in diseased human lung**: HOPX (claimed AT1), VIM, S100A4 (mesenchymal/immune) — confound histology-based colocalization.
- **Remodeled/cystic epithelium** shows patchy, near-exclusive single-secretory-phenotype regions.
- **Limitation**: end-stage explant disease, tissue within ~2 cm of pleura only; control donors had substantial tobacco exposure (8/10).

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "habermann2020_pulmonary_fibrosis_scrna_peripheral_lung",
    "action": "create",
    "title": "Pulmonary Fibrosis Peripheral Lung scRNA-seq Cohort (Habermann 2020; 114,396 cells, 31 cell types/states, 20 PF + 10 control lungs; GEO GSE135893)",
    "cl_id": null,
    "parent": null,
    "notes": "10x 3' scRNA-seq of subpleural (<=2 cm pleura) explant lung. PF: IPF n=12, cHP n=3, NSIP n=2, sarcoidosis n=2, unclassifiable ILD n=1. Controls: 10 declined donors (8/10 tobacco users). Limitations: end-stage disease, peripheral sampling only; HOPX/VIM/S100A4 poor specificity in diseased lung. github.com/tgen/banovichlab."
  },
  {
    "type": "cell_identity",
    "id": "pathologic_krt5neg_krt17pos_aberrant_basaloid_pf",
    "action": "create",
    "title": "KRT5−/KRT17+ Pathologic Epithelial Cell (PF-exclusive; SOX9hi MMP7hi ITGB6 αVβ6 CDKN2A CDH2; aberrant basaloid-like)",
    "cl_id": null,
    "parent": "epithelial_cell",
    "notes": "Novel PF-specific population from Habermann 2020. Pos: KRT17, EPCAM, TP63, SOX9hi, SOX4, MMP7hi, ITGB6 (predominant αVβ6 source), CDKN2A/p16hi, CDH2, COL1A1, FN1, NAPSA. Neg: KRT5−, ACTA2−, PDGFRA−, S100A4−. Spatially overlies high-collagen foci adjacent to SFTPC+/SCGB3A2+ cells; present in asymptomatic familial-IPF relative. Inferred origin: transitional AT2. Distinct from mouse LNEP. TFBS: SOX + NR1D1 repression. Enriched: adhesion/motility, p53, integrin, MAPK/GSK3β/PKC-α."
  },
  {
    "type": "cell_identity",
    "id": "transitional_at2_ager_cav1_krt8_fibrotic",
    "action": "create",
    "title": "Transitional AT2 Cell (Residual SFTPC+ AT2 program + AT1 markers AGER/CAV1; KRT8+ aberrant-basaloid-like; fibrosis intermediate)",
    "cl_id": null,
    "parent": "at2_quiescent_wif1_hhip",
    "notes": "Co-expresses reduced AT2 program with AT1 markers CAV1 and AGER; SFTPC+/AGER+ confirmed in situ (ISH) in both control and PF. A subset expresses SCGB3A2. Slingshot pseudotime: AT2->AT1 and SCGB3A2+->transitional->AT1 branches (robust across UMAP/PCA/linear). SOX4-enriched; source of KRT5−/KRT17+ cells. Enriched NR1D1 repression."
  },
  {
    "type": "cell_identity",
    "id": "scgb3a2_secretory_cell",
    "action": "create",
    "title": "SCGB3A2+ Secretory Epithelial Cell (SCGB3A2-only; alveolar-transcriptional input NKX2-1 HOPX CAV1 surfactant MHC-II; expanded in PF)",
    "cl_id": "CL:0000152",
    "parent": "epithelial_cell",
    "notes": "PF-expanded secretory subtype from Habermann 2020. Distinct from SCGB1A1+/SCGB3A2+ classical club. Carries alveolar program (NKX2-1, HOPX, CAV1, surfactant genes, MHC-II). In PF, smaller fraction co-expresses SCGB1A1/MUC5B. ISH: 5.4% SCGB3A2+ co-express SFTPC in control vs 13.7% in PF. Candidate transitional AT2 parent."
  },
  {
    "type": "cell_identity",
    "id": "lipofibroblast_human_lung",
    "action": "update",
    "title": "Human Lung Lipofibroblast (PLIN2+ APOE+; diffuse interstitial/perialveolar fibrosis-expanded stromal state)",
    "cl_id": null,
    "parent": "fibroblast",
    "notes": "Habermann 2020 independently recovers this as a PF-expanded fibroblast subtype localized diffusely to interstitial/perialveolar regions (vs myofibroblasts subepithelial; HAS1hi subpleural). Excluded from interactome DE enrichment due to insufficient control cells."
  },
  {
    "type": "cell_identity",
    "id": "has1_high_subpleural_fibroblast_ipf",
    "action": "create",
    "title": "HAS1hi Subpleural Fibroblast (IPF-exclusive; COL1A1+; IL4/IL13 signaling, TWIST/SNAI1 EMT; deep subpleural invasion)",
    "cl_id": null,
    "parent": "fibroblast",
    "notes": "Novel fibroblast subtype recovered exclusively from IPF lungs (Habermann 2020). HAS1hi, COL1A1+. Enriched: cellular stress, IL4/IL13 signaling, EMT programs (TWIST, SNAI1). Localizes almost exclusively to immediate subpleural region; greater max depth from pleura in PF (possible invasive phenotype). Excluded from iTALK interactome (spatially separate)."
  },
  {
    "type": "cell_identity",
    "id": "myofibroblast_acta2_subepithelial_pf_lung",
    "action": "create",
    "title": "Subepithelial ACTA2+ Myofibroblast (αSMA+/LUM+/COL1A1+; airway-adjacent and cystic remodeling)",
    "cl_id": "CL:0000186",
    "parent": "fibroblast",
    "notes": "PF-expanded myofibroblast from Habermann 2020. αSMA+/LUM+/COL1A1+. Spatially subepithelial around large airways and cystic remodeling, distinct from HAS1hi (subpleural) and PLIN2+ (diffuse perialveolar). Principal fibroblast partner in the matrix-driven integrin axis (iTALK) with epithelial ITGB6-bearing KRT5−/KRT17+ cells."
  },
  {
    "type": "cell_identity",
    "id": "muc5b_secretory_cell_airway",
    "action": "create",
    "title": "MUC5B-Predominant Secretory Cell (SCGB1A1+ population, not restricted to SPDEFhi/MUC5AC+ goblet-like; expanded in PF)",
    "cl_id": "CL:0000160",
    "parent": "epithelial_cell",
    "notes": "Habermann 2020 shows MUC5B is predominantly in a distinct SCGB1A1+ secretory population, resolving MUC5B away from the SPDEFhi/MUC5AC+ goblet-like identity. MUC5B+ cells expand in PF both by scRNA-seq and by in situ hybridization."
  },
  {
    "type": "cell_identity",
    "id": "at1_cell_ager_cav1_human_lung",
    "action": "create",
    "title": "Alveolar Type 1 Cell (AT1; AGER+ CAV1+ HOPX+; proportion decreased in pulmonary fibrosis)",
    "cl_id": "CL:0002062",
    "parent": "epithelial_cell",
    "notes": "AT1 proportion significantly decreased in PF in Habermann 2020. NOTE: HOPX is a poor-specificity AT1 marker in diseased lung (caveat shared with VIM/S100A4); recommend AGER/CAV1 as more robust. Target endpoint of the transitional-AT2 pseudotime branch."
  },
  {
    "type": "feature",
    "id": "pf_epithelial_trajectory_at2_scgb3a2_to_krt17",
    "action": "create",
    "title": "PF Epithelial Remodeling Trajectory: AT2 / SCGB3A2+ → Transitional AT2 (SFTPC+/AGER+) → KRT5−/KRT17+ (Slingshot + TooManyCells)",
    "cl_id": null,
    "parent": null,
    "notes": "Habermann 2020 Slingshot pseudotime (PF-only cells) + TooManyCells recapitulation: AT2 and SCGB3A2+ secretory cells converge on transitional AT2 (SFTPC+/AGER+, CAV1+, SOX4+), then proceed to the PF-exclusive KRT5−/KRT17+ SOX9hi population. TFBS: SOX family activation + NR1D1 repressor (nearly undetectable in PF). SOX4/SOX9 correlate with CDKN1A senescence. Caveat: resolution insufficient to assign single cells; distinct from mouse LNEP."
  },
  {
    "type": "feature",
    "id": "pf_fibroblast_subtype_spatial_zoning",
    "action": "create",
    "title": "PF Fibroblast Spatial Zoning — Subepithelial Myofibroblast / Subpleural HAS1hi / Diffuse PLIN2+ / Pan-LUM+",
    "cl_id": null,
    "parent": null,
    "notes": "Habermann 2020: three spatially segregated PF-expanded fibroblast states — ACTA2+ myofibroblasts (subepithelial around large airways, cystic remodeling), HAS1hi fibroblasts (IPF-exclusive, immediate subpleural, greater depth -> invasive), PLIN2+ lipofibroblast-like (diffuse interstitial/perialveolar) — over a shared LUM+ pan-fibroblast. Provides a spatial framework for PF stromal heterogeneity."
  },
  {
    "type": "feature",
    "id": "pf_matrix_epithelial_integrin_axis_itgb6",
    "action": "create",
    "title": "Fibroblast–Epithelial Matrix-Driven Integrin Axis (iTALK; epithelial ITGB6/αVβ6 ↔ fibroblast ECM collagen)",
    "cl_id": null,
    "parent": null,
    "notes": "Habermann 2020 iTALK interactome: matrix-driven signaling via integrin receptors is the central fibroblast->epithelial axis, enriched for PF-differentially expressed genes. Epithelial side is dominated by the KRT5−/KRT17+ population (predominant ITGB6/αVβ6 source); the reverse epithelial->mesenchymal network is broader (growth factors, cytokines, chemokines, Wnt co-receptors). HAS1hi excluded (subpleural, spatially separate); PLIN2+ and KRT5−/KRT17+ excluded from DE-enrichment due to insufficient control cells."
  },
  {
    "type": "feature",
    "id": "diseased_lung_marker_specificity_caveat",
    "action": "create",
    "title": "Marker Specificity Caveats in Diseased Lung (HOPX poor for AT1; VIM/S100A4 poor for mesenchymal)",
    "cl_id": null,
    "parent": null,
    "notes": "Habermann 2020: HOPX (claimed AT1 marker) shows poor specificity in diseased human lung; VIM and S100A4 show poor mesenchymal/immune discrimination — may confound histology-based colocalization and marker-based annotation. Recommend orthogonal markers (AGER/CAV1 for AT1; PDGFRA/DCN for mesenchymal)."
  },
  {
    "type": "assay",
    "id": "scrna_10x_3p_peripheral_lung_dissociation_habermann2020",
    "action": "create",
    "title": "Peripheral Lung Explant Dissociation + 10x 3′ Chromium scRNA-seq Workflow (Habermann 2020; SCTransform)",
    "cl_id": null,
    "parent": null,
    "notes": "Habermann 2020: single-cell suspensions of peripheral (<2 cm pleura) PF/control lung tissue, 10x Chromium 3' scRNA-seq, SCTransform normalization; 114,396 cells; no major site/batch effects; Seurat Transfer Anchors validated against GSE122960 (Reyfman) and GSE128033 (Morse)."
  }
]
```