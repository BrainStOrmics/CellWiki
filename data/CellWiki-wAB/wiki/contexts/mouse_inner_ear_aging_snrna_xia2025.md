---
id: mouse_inner_ear_aging_snrna_xia2025
type: context
title: Mouse Inner Ear Aging snRNA-seq Atlas (Cochlea & Utricle; 3/12/24 mo, C57BL/6J, Xia 2025)
species: Mus musculus
tissue: Inner ear
uberon_id: null
aliases:
- Mouse inner ear aging atlas
- Xia 2025 inner ear
- C57BL/6J inner ear aging
- Cochlea + Utricle aging snRNA-seq
- ARHL inner ear atlas
conditions:
- normal
- aging
- ARHL
---

# Mouse Inner Ear Aging snRNA-seq Atlas (Cochlea & Utricle)

> Male C57BL/6J inner ear (**auditory cochlea** + **vestibular utricle**) profiled by 10x 3′ v3.1 snRNA-seq at **3 / 12 / 24 months**, n=20 mice per age: 12,355 cochlear nuclei → **21 cochlear cell types**, 14,398 utricular nuclei[r1]. The strain carries the hypomorphic *Cdh23*^753A allele, so a proportion of the aging signal is genetically conditioned. Hair cells had to be profiled as **nuclei** because adult mammalian inner-ear HCs are mechanically fragile and enzymatic dissociation returns very few HCs[r1].

## Spatial Compartments

- **Cochlear sensory epithelium (organ of Corti, apical + middle turns)**: [[cochlear_inner_hair_cell]] (inner row), [[cochlear_outer_hair_cell]] (three outer rows), separated/held by [[cochlear_pillar_deiters_cell]]; Hensen's, inner phalangeal/border, and sulcus cells flank the sensory strip, Boettcher's/Claudius cells sit laterally, and Reissner's membrane + tympanic border cells bound the cochlear duct (all grouped in [[cochlear_hensen_phalangeal_sulcus_cell]])[r1]
- **Utricular macula — striolar core**: striolar type I [[utricular_type_i_hair_cell_kcnj16]] (Kcnj16+) overlying [[utricle_supporting_cell]] SSC (Isl1+), the *Isl1*/*Kcnj16*-positive domain[r1]
- **Utricular macula — extrastriolar periphery**: [[utricular_type_i_hair_cell_agbl1]] (Agbl1+), [[utricular_type_ii_hair_cell_sox2]] (Bmp6+ Sox2+), [[utricular_type_ii_hair_cell_cdk15]] (Cdk15+), over ESC (Tectb+ Cyp26b1+; *Bmp6* mRNA localizes extrastriolarly)[r1]
- **Utricular roof / transitional domain**: three molecularly discrete roof epithelia REC1 (Nell1+), REC2 (Esrrb+), REC3 (Vcan+ Ntn1+) plus Rspo2+ TEC → [[utricular_roof_epithelial_cell]][r1]
- **Perilymphatic stroma & vessels**: [[inner_ear_macrophage_iba1]]; aged TNFα staining concentrates in **intercellular spaces and blood vessels** rather than inside HCs[r1]
- **Boundary caveat**: *Frem2*/*Slc26a7* co-localize ventral to the utricle, marking the **saccule / utricular-stroma boundary** — the putative 4th roof cluster ("REC4") was re-assigned to a **saccular** domain, not a true utricular roof subtype[r1]

## Cell Roster

### normal (3 mo)
- **Cochlear hair cells**: [[cochlear_inner_hair_cell]], [[cochlear_outer_hair_cell]][r1]
- **Cochlear nonsensory epithelium**: [[cochlear_pillar_deiters_cell]] (pillar + Deiters'), [[cochlear_hensen_phalangeal_sulcus_cell]] (Hensen's, inner phalangeal/border, inner/outer sulcus, Boettcher's/Claudius, Reissner's membrane, tympanic border)[r1]
- **Utricular hair cells**: [[utricular_type_i_hair_cell_agbl1]], [[utricular_type_i_hair_cell_kcnj16]], [[utricular_type_ii_hair_cell_sox2]], [[utricular_type_ii_hair_cell_cdk15]][r1]
- **Utricular nonsensory epithelium**: [[utricle_supporting_cell]] (ESC/SSC), [[utricular_roof_epithelial_cell]] (REC1/2/3 + TEC)[r1]
- **Immune / stromal**: [[inner_ear_macrophage_iba1]] (sparse; cochlear mean 1.0, utricular 1.1 IBA1+ cells per field)[r1]
- **Not resolvable in this atlas**: cochlear fibroblasts (explicitly not profiled)[r1]

### aging (12 / 24 mo)
- **Transcriptional heterogeneity ↑ at 24 mo** — utricle: most populations, most notably [[utricular_type_i_hair_cell_kcnj16]] and [[utricular_type_ii_hair_cell_sox2]]; cochlea: Hensen's cells, [[cochlear_outer_hair_cell]], macrophage, astrocyte-like cell, sulcus cells, cochlear fibroblast 2[r1]
- **Largest aging DEG burdens** — cochlea: Reissner's membrane EC1, [[cochlear_inner_hair_cell]] (378 DEGs vs very few in OHC), tympanic border cells, cochlear glial cells; utricle: all HC subtypes, ESC, UF1, REC1[r1]
- **Subtype-resolved vulnerability**: [[utricular_type_ii_hair_cell_sox2]] = 1,116 aging DEGs (highest of any inner-ear HC type) → see [[inner_ear_hair_cell_aging_gene_modules]][r1]
- **DEG specificity**: 62.1% (cochlea) and 55.6% (utricle) of aging DEGs occur in a **single** cell type; largest single-type UpSet intersection = 456 genes[r1]
- **Expanded**: [[inner_ear_macrophage_iba1]] — IBA1+ cell numbers rise ~2× in the **stroma** of both organs (cochlea mean 2.2 at 24 mo vs 1.0 at 3 mo; utricle 3.3 vs 1.1), with more epithelial IBA1+ cells showing mature branching morphology and EdU⁺/IBA1⁺ cells proving in-situ proliferation → [[inner_ear_inflammaging_shared_signature]][r1]
- **Preserved / no significant loss**: utricular hair-cell number (contrast with progressive cochlear HC loss) — although [[utricular_type_ii_hair_cell_cdk15]] K⁺-channel transcripts fade with age[r1]
- **Delta (bulk whole inner ear)**: 542 up / 141 down persistent aging DEGs; HC markers *Cdh23*, *Ocm*, *Atp2a3* down; *Hspb1*, *Hsp1a1* + immune genes up[r1]

## Annotation Pitfalls

- **Basal cochlear turn excluded**: only apical + middle turns were dissected, so any "IHC-vulnerable" or base-to-apex gradient claim from this atlas is extrapolated; the paper's HC-loss base→apex statement comes from histology, not from these snRNA-seq profiles[r1]
- **Utricular "REC4" is saccular**: *Frem2*/*Slc26a7* colocalization places it at the saccule / utricular-stroma boundary — do not annotate it as a 4th utricular roof subtype[r1]
- **Classical Type I / II is insufficient in the utricle**: the four molecular subtypes (Agbl1/ Magt4c, Kcnj16/ Kcnj6, Bmp6/ Sox2, Cdk15/ Thsd7b) cut across the classical type I/II split; the earlier P2–6 utricle taxonomy (5 HC subtypes) is an immature/developmental transitional stage, not a mismatch[r1]
- **SOX2 is a within-HC marker, not a HC/SC separator** in the utricle: [[utricular_type_ii_hair_cell_sox2]] is SOX2⁺ while hair cells and supporting cells are both SOX2-competent — use MYO7A + F-actin morphology for the HC gate (see [[avian_sensory_hair_cell]] for the same trap in chicken)[r1]
- **snRNA-seq, not scRNA-seq**: these are **nuclei** — ribosome/RNA-splicing module dynamics may reflect nuclear RNA processing rather than cytoplasmic steady state; see [[snrna_seq]] for the general nuclear bias profile[r1]
- **No ambient/stress deconvolution of the macrophage TNFα signal**: TNFα attribution to IBA1⁺ macrophages rests on IF colocalization in tissue, with no causal macrophage perturbation[r1]
- **Strain caveat**: C57BL/6J carries *Cdh23*^753A (age-related hearing loss susceptibility), and only **male** mice were used[r1]
- **Bulk RNA-seq cannot separate HC-intrinsic from immune signal**: the persistent 542/141 DEG set mixes both compartments[r1]

## References

- [r1] Xia, M., et al. (2025). Single-nucleus profiling of mouse inner ear aging uncovers cell type heterogeneity and hair cell subtype-specific age-related signatures. Cell Reports. 10.1016/j.celrep.2025.115781 | year: 2025 | if: 7.5 | weight: 7

## Notes

- **Modalities stacked in this study**: 10x 3′ v3.1 snRNA-seq (sctransform, 3,000 HVGs, top 30 PCs, Leiden res 0.7 cochlea / 0.5 utricle); bulk RNA-seq at 3/11/20 mo (n=4); RNAscope; IF (MYO7A, SOX2, PVALB, F-actin, RBM25, LUC7L3, RPL13, IBA1, TNFα, γ-H2AX, EdU); RBM25 RIP-seq ([[rbm25_rip_seq]]); and lentiviral shRNA knockdown in inner-ear organoids ([[inner_ear_organoid_shrna_perturbation]])[r1]
- **Phenotype readouts**: progressive ABR threshold shift (8/16/24/32 kHz: ~26/22/38/53 dB at 3 mo → ~85/86/88/90 dB at 24 mo); ↑p16^INK4a, SAβ-gal, condensed chromatin, lipofuscin, swollen mitochondria (TEM)[r1]
- **Program features**: [[inner_ear_hair_cell_aging_gene_modules]] · [[inner_ear_inflammaging_shared_signature]] · [[rbm25_splicing_hair_cell_aging_axis]]
- **Lineage anchors**: hair cells inherit [[avian_sensory_hair_cell]] (CL:0000424) as the pan-HC node; nonsensory epithelia and macrophages inherit [[epithelial_cell]] and [[macrophage]] respectively.