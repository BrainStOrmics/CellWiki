# SPP1 and TREM2 macrophage plasticity in colorectal liver metastasis and hepatocellular carcinoma

**Year:** 2025  
**DOI:** 10.1016/j.cell.2025.02.014  
**Species:** Homo sapiens  
**Tissues:** Liver metastasis (`liver_metastasis`)  
**Diseases:** Hepatocellular carcinoma (`hepatocellular_carcinoma`), Colorectal cancer (`colorectal_cancer`)

## Abstract

Metastatic colonization of the liver by colorectal adenocarcinoma reshapes hepatic myeloid states. Using spatial transcriptomics and 92,000 single-cell myeloid transcriptomes from 19 patients with colorectal `liver_metastasis` and 14 patients with primary `hepatocellular_carcinoma` (Evidence Tier 2), we demonstrate that `tumor_associated_macrophage` populations upregulate `SPP1` (Osteopontin) alongside `TREM2`. Strikingly, contrary to the purely immunosuppressive niche reported in primary colorectal tumors (`paper_treg_crc_2024`), hepatic TREM2+ macrophages in early-stage liver metastasis display a dual lipid-handling and pro-fibrotic capsule phenotype that restricts tumor micro-nodule expansion in functional depletion assays.

## Key Findings

### 1. SPP1+ Tumor-Associated Macrophages in Liver Metastasis

Within `liver_metastasis` lesions, `tumor_associated_macrophage` cells consistently co-expressed `SPP1` (Secreted Phosphoprotein 1, log2FC = 4.15, adj. p = 2.1e-18) and `TREM2`. Spatial proximity analysis showed `SPP1`+ TAMs enriched along desmoplastic fibrotic rims separating metastatic tumor nests from adjacent hepatic parenchyma in both `liver_metastasis` and `hepatocellular_carcinoma`.

### 2. Biological Contradiction on TREM2+ Macrophage Function

Previous primary colorectal tumor profiling (`paper_treg_crc_2024`) concluded that `TREM2`+ `tumor_associated_macrophage` cells uniformly suppress CD8+ T cell infiltration and drive tumor progression. In contrast, our lineage-tracing and antibody-blockade perturbation experiments in hepatic lesions (`liver_metastasis`) show that `TREM2`+ macrophages assemble a pro-fibrotic collagen barrier that limits metastatic nodule outgrowth, and TREM2 deficiency accelerates hepatic lesion burden (Tier 2 perturbation evidence). Thus, TREM2+ TAM function appears context-dependent between primary colorectal tumors and hepatic metastases.

### 3. Tissue & Disease Summary Table

| Entity | Category | Key Marker / Gene | Context / Role | Evidence Tier |
| --- | --- | --- | --- | --- |
| `liver_metastasis` | Tissue | `SPP1`, `TREM2` | Hepatic metastatic niche hosting `tumor_associated_macrophage` | Tier 2 |
| `hepatocellular_carcinoma` | Disease | `SPP1` | Primary liver cancer enriched with `tumor_associated_macrophage` | Tier 2 |
| `SPP1` | Marker Gene | `SPP1` (Osteopontin) | High positive expression in `tumor_associated_macrophage` | Tier 2 |

## Quantitative Validation

Multiplex immunofluorescence (CD68, TREM2, SPP1, PanCK) across 33 patient FFPE blocks confirmed high SPP1 protein co-localization in 78.4% (+/- 6.2%) of TREM2+ macrophages at the hepatic tumor-stroma border. Bulk RNA deconvolution across TCGA-LIHC further associated high `SPP1` macrophage scores with altered fibrotic remodeling signatures.
