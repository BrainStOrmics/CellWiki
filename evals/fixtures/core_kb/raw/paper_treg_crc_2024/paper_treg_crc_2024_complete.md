# Single-cell immune atlas of human colorectal cancer

**Year:** 2024  
**DOI:** 10.1038/s41590-024-0001  
**Species:** Homo sapiens  
**Tissues:** Colorectal tumor (`colorectal_tumor`), Matched peripheral blood (`peripheral_blood`)  
**Disease:** Colorectal cancer (`colorectal_cancer`)

## Abstract

We profiled 148,500 CD45+ immune cells across matched primary colorectal adenocarcinoma tumors and peripheral blood mononuclear cells (PBMCs) from 28 treatment-naive patients using 10x Genomics 5' scRNA-seq and paired TCR-seq (Evidence Tier 2: peer-reviewed multi-patient cohort with flow cytometry validation). Tumor-infiltrating lymphocytes showed pronounced enrichment of FOXP3+IL2RA+ regulatory T cells (`regulatory_t_cell`) and terminally exhausted PDCD1+HAVCR2+ CD8+ T cells (`cd8_exhausted_t_cell`), whereas peripheral blood retained circulating naive CD4+ T cells (`naive_cd4_t_cell`) lacking FOXP3 expression. In the myeloid compartment, TREM2+ tumor-associated macrophages (`tumor_associated_macrophage`) formed an immunosuppressive niche around the invasive margin.

## Results

### 1. Lymphoid Compartment and Regulatory T Cell Suppression

Differential abundance testing demonstrated a 4.6-fold expansion of `regulatory_t_cell` (CL:0000815) inside primary colorectal tumor lesions compared with matched peripheral blood (FDR < 1e-6). Tumor Tregs uniformly expressed `FOXP3` (log2FC = 3.42) and `IL2RA` (CD25, log2FC = 2.81). Ex vivo co-culture suppression assays confirmed that intratumoral FOXP3+IL2RA+ Tregs suppress autologous CD8+ effector T cell proliferation via IL-10 and TGF-beta signaling (Tier 2 functional validation). In contrast, circulating `naive_cd4_t_cell` (CL:0000895) in peripheral blood showed low basal `IL2RA` transcript detection and tested negative for `FOXP3` by both scRNA-seq and intracellular flow cytometry.

### 2. Exhausted CD8+ Tumor-Infiltrating Lymphocytes

Clonally expanded CD8+ tumor-infiltrating lymphocytes transitioned into a terminally exhausted state (`cd8_exhausted_t_cell`, CL:0011025) defined by co-expression of `PDCD1` (PD-1) and `HAVCR2` (TIM-3). Functional stimulation with anti-CD3/CD28 beads showed markedly reduced IFN-gamma secretion and impaired granzyme-mediated cytolytic activity relative to peripheral effector memory CD8+ T cells.

### 3. Myeloid Niche and TREM2+ Macrophages

Single-cell clustering of myeloid cells identified a dominant `tumor_associated_macrophage` population (CL:0000235) restricted to colorectal tumor stroma and absent from healthy peripheral blood. These macrophages expressed high `TREM2` levels and promoted extracellular matrix remodeling while correlating inversely with CD8+ T cell infiltration across all 28 tumors (Tier 2).

## Summary Marker Table

| Cell Population | Positive Markers | Negative Markers | Tissue Context | Evidence Tier |
| --- | --- | --- | --- | --- |
| Regulatory T Cell (`regulatory_t_cell`) | FOXP3, IL2RA | - | Colorectal tumor, Peripheral blood | Tier 2 |
| CD8 Exhausted T Cell (`cd8_exhausted_t_cell`) | PDCD1, HAVCR2 | - | Colorectal tumor | Tier 2 |
| Naive CD4 T Cell (`naive_cd4_t_cell`) | IL2RA (low) | FOXP3 | Peripheral blood | Tier 2 |
| Tumor-Associated Macrophage (`tumor_associated_macrophage`) | TREM2 | - | Colorectal tumor | Tier 2 |

## Methods Summary

Fresh surgical resections and paired blood draws were processed within 2 hours of collection. Dead cells were excluded using 7-AAD sorting. Libraries were sequenced on NovaSeq 6000 to a median depth of 52,000 reads/cell, aligned with Cell Ranger v7.1 against GRCh38, and annotated against Cell Ontology release 2024-01.
