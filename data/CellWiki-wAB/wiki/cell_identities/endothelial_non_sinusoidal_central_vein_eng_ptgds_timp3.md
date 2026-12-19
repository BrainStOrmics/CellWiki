---
id: endothelial_non_sinusoidal_central_vein_eng_ptgds_timp3
type: cell_identity
granularity: cell_type
title: Non-Sinusoidal Hepatic Endothelium (Central Vein / Portal Artery-Vein, inferred) — ENG (CD105)+ PTGDS+ TIMP3+ RAMP3+ INMT+ (MacParland cluster 13)
aliases: [MacParland cluster 13, cluster 13 endothelium, liver non-sinusoidal endothelial cell, hepatic continuous endothelium, ENG+ PTPRB+ endothelium, central-vein endothelium (inferred), portal vessel endothelium (inferred), CD105+ liver endothelium]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [lssec_periportal_zone1_calcrl_ramp2_f8_cldn5, lsec_central_venous_cd32b_fcgr2b_stab2_clec4g_tolerogenic, mavec_cd34_aqp1, endothelial_lyve1_lymphatic]
core_signature:
  rna:
    pos: [ENG, PTPRB, RAMP3, PTGDS, TIMP3, RNASE1, INMT, LTC4S]
    lo: [LYVE1, STAB2, FCGR2B, CLEC4G]
  protein:
    pos: [CD105, CD31, VWF]
    neg: [PTPRC]
---

# Non-Sinusoidal Hepatic Endothelium (Central Vein / Portal Artery-Vein, inferred)

> Third and **least abundant** endothelial cluster of the total-liver-homogenate human liver atlas (MacParland 2018, cluster 13): pan-endothelial `ENG (CD105)+ PECAM1+ VWF+ PTPRB+` but **`LYVE1 / STAB2 / FCGR2B(CD32B)`-low/absent**, i.e. the one hepatic endothelial cluster that lacks the sinusoidal scavenger/tolerogenic program[r1]. The anatomic assignment — **central vein or portal artery/vein, i.e. non-sinusoidal (continuous-type) vessel endothelium — is INFERRED, not directly validated** by imaging, IHC or in-situ hybridisation in this study[r1].

## Contexts

### Homo sapiens · Liver (NDD grafts, total liver homogenate)
- **RNA** (`10x 3' v2 scRNA`, 5 neurologically-deceased donors, 8,444 cells, 20 clusters): +ENG[r1], +PECAM1[r1], +VWF[r1], +RAMP3[r1], +INMT[r1], +PTGDS[r1], +TIMP3[r1], +RNASE1[r1], +PTPRB[r1], +LTC4S[r1]
- **Abundance**: **least abundant of the three endothelial clusters** (cluster 11 > cluster 12 > cluster 13)[r1]. Cluster sizes in this dataset are **not** in-situ frequencies — total liver homogenate, no sorting, no enrichment, and dissociation-sensitive lineages are under-captured[r1]
- **Negative program (the discriminator)**: `lyve1-low`, `stab2-low`, `fcgr2b(cd32b)-low` — no sinusoidal scavenger-receptor / tolerogenic program[r1]
- **Zone-1 module depleted**: the periportal gene set carried by cluster 11 — `C7`, `MGP`, `ID1`, `LDB2`, `CD9`, `AQP1`, `SOX18` — is **depleted** here[r1]
- **Shared program with cluster 11** ([[lssec_periportal_zone1_calcrl_ramp2_f8_cldn5]]): translation, ER targeting, TNF activation[r1] — i.e. cluster 13 is not programmatically foreign to the periportal endothelium; it is **periportal-gene-poor** while retaining the same core endothelial housekeeping/TNF-response program
- **Exact anatomic slot unresolved**: central-vein endothelium vs portal artery/vein endothelium cannot be distinguished within this cluster from scRNA-seq alone; the authors label it "non-sinusoidal" and leave the vessel type open[r1]
- **No in-situ validation for this cluster**: the paper's only endothelial IHC was **CD32B (FCGR2B)**, which validated cluster 12 ([[lsec_central_venous_cd32b_fcgr2b_stab2_clec4g_tolerogenic]]) — the central-venous, Zone-2/3 tolerogenic LSEC — **not** cluster 13[r1]

## Distinguishing

- **vs [[lssec_periportal_zone1_calcrl_ramp2_f8_cldn5]] (cluster 11, Zone 1 LSEC)**: cluster 11 carries the adrenomedullin-sensitivity module `+CALCRL +RAMP2` and the zone-1 gene set (`C7`, `MGP`, `ID1`, `LDB2`, `CD9`, `AQP1`, `SOX18`), which is **depleted** in cluster 13. Cluster 13 instead carries `+ENG`, `+PTPRB`, `+RAMP3`, `+INMT`, `+PTGDS`, `+TIMP3`, `+RNASE1`, `+LTC4S`[r1]. Note both clusters share `PECAM1`/`VWF` — the pan-endothelial core cannot separate them[r1]
- **vs [[lsec_central_venous_cd32b_fcgr2b_stab2_clec4g_tolerogenic]] (cluster 12, Zone 2/3 LSEC)**: cluster 12 is the **scavenger/tolerogenic** pole — `+FCGR2B (CD32B)`, `+LYVE1`, `+STAB1`, `+STAB2`, `+CLEC1B`, `+CLEC4G`, `+FCN2`, `+FCN3`, `+CCL14`, `+CCL23`, `VWF-low` — and is the one validated in situ (CD32B IHC, strong central-venous Zones 2/3 staining with limited periportal labelling)[r1]. Cluster 13 is `LYVE1/STAB2/FCGR2B`-low and `VWF+`[r1]
- **vs [[endothelial_cell]] (lineage page)**: the lineage gate `+PECAM1 +CDH5 +VWF +CLDN5 -PTPRC` is satisfied here; the cluster-13 assignment is a **sub-lineage** call on top of it, and remains an inference[r1]
- **vs lymphatic endothelium**: `LYVE1` is **low/absent** and no `PROX1`/`PDPN` lymphatic program is reported, so this is not a lymphatic EC[r1]
- **vs [[mavec_cd34_aqp1]] (tumour endothelium, human liver HCC)**: the HCC-associated MaVEC-like endothelium is `CLEC4G-negative`, `+CD34 +PLVAP +AQP1 +COL4A2 +SPARC`; cluster 13 is from **non-diseased** liver and its distinguishing genes are `ENG/PTPRB/RAMP3/INMT/PTGDS/TIMP3`, not the MaVEC module. `AQP1` is **depleted** in cluster 13[r1] — do not equate the two

## Annotation Pitfalls

- **The zonal call is an INFERENCE**: the "non-sinusoidal / central vein / portal vessel" label was reached by exclusion (sinusoidal programs absent) plus pathway reasoning, **without smFISH, IHC or spatial transcriptomics**. Cite it always as "non-sinusoidal (central vein or portal vessel, inferred)"[r1]
- **Do not transport this cluster as a human "central vein endothelium" reference**: in the mouse lobule the pericentral endothelium is the **Wnt source** for hepatocyte zonation (see [[endothelial_cell]], [[liver_pericentral_wnt_morphogen_field_ec_source]]). MacParland 2018 does **not** report a Wnt-ligand program for cluster 13, and the mouse-pericentral-EC role was established by spatial reconstruction in a different species/platform. Assigning the Wnt-source function to cluster 13 is ungrounded extrapolation[r1]
- **`VWF+` is not "arterial"**: cluster 13 is `VWF+` while the Zone-2/3 LSEC cluster 12 is `VWF-low`; `VWF` polarity therefore separates cluster 13 from 12 but does **not** distinguish artery from vein inside cluster 13[r1]
- **Small cluster, low power**: the least abundant endothelial cluster in an 8,444-cell dataset — its marker list may still be incomplete, and absence of a program (e.g. `LYVE1`) should be read as *low/absent at cluster level*, not as a per-cell exclusion gate[r1]
- **Donor state**: neurologically-deceased-donor grafts are mildly inflamed (brain death); endothelial activation programs (TNF activation is shared with cluster 11) may be donor-state-driven rather than constitutive[r1]
- **No doublet filtering was applied** in this study (deferred because of binucleated hepatocytes and trafficking plasmablasts) — see [[scrnaseq_doublet_filter_as_cellbiology_filter_binucleate_plasmablast]]; a small endothelial cluster sitting between sinusoidal clusters is exactly the kind of population where residual doublets/ambient signal are not excluded by any library-size surrogate[r1]

## References

- [r1] MacParland, S. A., Liu, J. C., Ma, X.-Z., Innes, B. T., Bartczak, A. M., Gage, B. K., ... & McGilvray, I. D. (2018). Single cell RNA sequencing of human liver reveals distinct intrahepatic macrophage populations. Nature Communications, 9, 4383. 10.1038/s41467-018-06318-7 | year: 2018 | if: 14.7 | weight: 10.7

## Notes

- **Dataset**: 5 neurologically-deceased-donor livers (caudate lobe, segment 1), in-situ HTK flush, **no sorting or density-gradient enrichment** (total liver homogenate), 10x Genomics 3′ v2; 8,444 cells, 20 clusters, mean 5,227 UMIs / 1,313 genes per cell; QC ≥1,500 UMI with a hepatocyte-tolerant ≤50% mitochondrial cutoff. Context page: [[macparland2018_human_liver_scrna_atlas]] (pending)
- **Sibling endothelial states of the same axis**: [[lssec_periportal_zone1_calcrl_ramp2_f8_cldn5]] (cluster 11, Zone 1, most abundant) and [[lsec_central_venous_cd32b_fcgr2b_stab2_clec4g_tolerogenic]] (cluster 12, Zone 2/3, CD32B IHC-validated). Cluster 13 is the third, non-sinusoidal pole
- **What would resolve the assignment**: `ENG`/`PTPRB`/`PTGDS` in-situ hybridisation or IHC on human liver sections with vessel-type landmarks (`VWF`/`CD34` for arteries, portal-vein smooth muscle, central-vein `CD32B`-positive LSEC rim), plus mouse-human cross-species correlation; the study provides neither for this cluster[r1]
- **Evidence tier of the anatomic claim**: inferred (transcriptomic exclusion + pathway reasoning), **not** validated[r1]