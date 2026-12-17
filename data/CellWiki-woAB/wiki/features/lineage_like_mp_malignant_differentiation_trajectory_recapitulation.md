---
id: lineage_like_mp_malignant_differentiation_trajectory_recapitulation
type: feature
feature_kind: program
title: Lineage-Related MPs Recapitulate Developmental Differentiation Trajectories — Rationale for Differentiation Therapy
aliases: [lineage MPs, lineage-related MPs, differentiation trajectory recapitulation, lineage-hallmark MPs, developmental program recapitulation]
modalities: [rna]
key_cells: []
---

# Lineage-Related MPs Recapitulate Developmental Differentiation Trajectories

> Lineage-related meta-programs resemble **normal developmental cell types** — skin pigmentation, alveolar, astrocyte, NPC/OPC and oligodendrocyte programs[r1]. The authors argue this means malignant ITH **reuses differentiation programs**, which is the stated rationale for **differentiation therapy** as an axis orthogonal to killing proliferating cells[r1].

## Composition / Mapping

- **Lineage MPs listed**: **PDAC-classical (MP30)** ([[pdac_classical_mp30_luad_kras_ima_convergence]]), **skin pigmentation**, **alveolar**, **astrocyte**, **NPC/OPC**, **oligodendrocyte**, **glioma NPC**, **hemato-related**, **Ig**, **RBC**, **platelet**[r1].
- **Glioma is the clearest case**: **4 lineage-hallmark MPs = 36% of robust NMF programs** in glioma, i.e. lineage programs are among the **most abundant** MPs where they are present[r1].
- **Co-occurrence with a lineage-restricted mesenchymal MP**: glioma also carries **MP15 glioma-specific mesenchymal** ([[emt_mesenchymal_mp_family_hybrid_epithelial_mesenchymal]])[r1].
- **Frequency classes**: these are mostly **shared / context-specific** MPs, not among the 7 general hallmarks ([[eleven_hallmarks_transcriptional_ith_mp_families]])[r1].
- **Framework**: lineage MPs are one of the 11 MP families from 41 MPs / 5,547 programs ([[meta_program_relative_state_framework_3ca]])[r1].

## Cross-modal Behavior

- **Recapitulation is inferred from program-level similarity to developmental cell-type programs**, not from lineage tracing, methylation, or spatial position — the compendium is dissociated scRNA-seq only ([[gavish2023_3ca_pan_cancer_ith_compendium]])[r1].
- **Differentiation axis is orthogonal to proliferation**: the cell-cycle family is *negatively* correlated (slightly) with every other MP, and lineage programs feed the differentiation-therapy argument as a non-cytotoxic axis ([[cell_cycle_g1s_g2m_mp1_mp2_plus_episen_antagonism]])[r1].
- **Absence is informativeness-limited**: lineage MPs are **absent in ovarian and breast** cancer **despite extensive data**, and a **lenient** re-analysis recovered an **Androgen Receptor (AR)** program in a **small breast-cancer subset**; in low-data tumours (**osteosarcoma**) absence may simply reflect detection limits[r1].
- **Not coupled to immunity**: lineage MPs do not appear among the 6 significant tumour-level MP↔MPT coupling pairs ([[malignant_mp_to_tcell_mpt_coupling_same_process_and_proteasome]])[r1].
- **Gene-level caveat**: program identity is top-50-gene-set overlap; the same "lineage" process may be carried by different genes in different compartments ([[functional_enrichment_gene_level_discordance_across_compartments]])[r1].

## Specificity & Pitfalls

- **Absence ≠ absence of the biology**: the ovarian/breast result plus the lenient AR recovery is the compendium's explicit **detection-vs-biology caveat** — quote it whenever you report a missing lineage MP[r1].
- **Lenient re-analysis results are weak evidence**: the AR program was recovered in only a **small breast subset** and required loosening the pipeline; do not cite it as "breast cancer has an AR lineage MP"[r1].
- **Recapitulation ≠ cell of origin and ≠ differentiation block**: the program resembles a developmental cell type; this is not evidence about the tumour's cell of origin, nor about a specific differentiation-arrest mechanism[r1].
- **Differentiation therapy is an argument, not a result**: the compendium contains **no perturbation, no differentiation-inducing agent, no survival outcome**; the therapeutic claim is explicitly a rationale[r1].
- **Do not treat lineage MPs as cell identities**: they are continuous per-cell program scores, and MPs cover 59% of Louvain clusters[r1].
- **Rare/low-abundance and few-gene programs are outside reach**, so narrowly expressed lineage programs are structurally disadvantaged[r1].
- **Cross-cancer comparison of lineage MP counts is confounded by tumour number** (77 studies, 1,163 post-QC tumours, uneven per cancer type)[r1].

## References

- [r1] Gavish, A., Tyler, M., Greenwald, A. C., Hoefflin, R., Simkin, D., Tschernichovsky, R., ... & Tirosh, I. (2023). Hallmarks of transcriptional intratumour heterogeneity across a thousand tumours. Nature, 618(7965), 598-606. 10.1038/s41586-023-06130-4 | year: 2023 | if: 50.5 | weight: 49

## Notes

- Numbers to quote verbatim: **glioma lineage-hallmark MPs = 36% of robust NMF programs (4 lineage-hallmark MPs)**[r1].
- Developmental cell-type analogs named: **skin pigmentation, alveolar, astrocyte, NPC/OPC, oligodendrocyte**[r1].
- Caveat to quote: **lineage MPs absent in ovarian and breast despite extensive data; lenient method recovered an Androgen Receptor program in a small breast subset; osteosarcoma may be detection-limited**[r1].