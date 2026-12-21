---
id: rbm25_splicing_hair_cell_aging_axis
type: feature
feature_kind: program
title: "RBM25 RNA-Splicing Axis of Hair Cell Aging (U-rich CDS Binding; 15-Gene Shared Cochlear IHC / Utricular Type II HC1 Signature)"
aliases: [RBM25 aging axis, RBM25-LUC7L3 spliceosome aging program, Rbm25 HC aging signature, RBM25 splicing-senescence axis, ARHL splicing target]
modalities: [rna, protein]
key_cells: [cochlear_inner_hair_cell, utricular_type_ii_hair_cell_sox2, cochlear_outer_hair_cell]
---

# RBM25 RNA-Splicing Axis of Hair Cell Aging

> Age-accumulating spliceosome factor **RBM25** (with **LUC7L3**, **PRPF4B**, **SRRM1**) binds **U-rich exonic CDS** of hair-cell aging genes and sits upstream of TNFα-driven senescence in the inner ear; shRNA knockdown in inner-ear organoids gives the strongest rescue of any spliceosome hit tested[r1]. **Candidate therapeutic node for ARHL; entirely in vitro so far**[r1].

## Composition / Mapping

- **The module**: four spliceosome/RNA-processing effectors co-enriched in **12-month cochlear IHCs** — *Rbm25*, *Luc7l3*, *Prpf4b*, *Srrm1*[r1].
- **RBM25 protein accumulates with age in hair cells** (IF intensity, arbitrary units):
  - Cochlea: 3 mo ≈ 25 → 12 mo ≈ 56 → **24 mo ≈ 47** (rise then partial fall)[r1]
  - Utricle: 3 mo ≈ 24 → 12 mo ≈ 38 → **24 mo ≈ 46** (monotonic rise)[r1]
  - LUC7L3 protein accumulation was confirmed in aged HCs in both organs; PVALB + F-actin defined HC identity in these stains[r1]
- **Ribosome arm of the same axis**: *Rpl13*, *Rpsa*, *Rps24*, *Rps8*; **RPL13 protein validated in both organs**[r1].
- **Binding distribution (RIP-seq, see [[rbm25_rip_seq]])**: mRNA **CDS 59.6%**, 3′UTR 13.7%, 5′UTR 13.2%, stop codon 9.3%, start codon 4.1% — i.e. predominantly **exonic coding sequence**; U-rich consensus motifs enriched (p=7.5e-6, 8.2e-6)[r1].
- **304 RBM25-bound genes** are enriched for ECM organization, mRNA processing, RNA splicing, apoptosis regulation, protein phosphorylation, and spliceosome subcomplex components[r1].
- **Exon-level direct binding peaks** validated at *Ptgds* (exons 2–4) and *Rgs11* (exons 5–7)[r1].

## The 15-Gene Shared Axis

Venn: **304 RBM25-bound genes ∩ 198 cochlear IHC aging DEGs ∩ 908 utricular Type II HC1 aging DEGs = 15 shared genes**[r1].

- *Ptgds*, *Mybpc1*, *Cntfr*, *Srsf5*, *Calm1*, *Igf2bp2*, *Brd9*, *Rgs11*, *Apoe*, *Eef2*, *Rpl37a*, *Ncl*, *Clu*, *Rpl18a*, *Fau*[r1]
- Interpretation: a single splicing factor's binding repertoire intersects the aging DEG sets of **the two most vulnerable hair-cell types in the two organs** ([[cochlear_inner_hair_cell]] and [[utricular_type_ii_hair_cell_sox2]]), which is the paper's argument for a cross-organ shared aging mechanism[r1]

## Perturbation Evidence (organoid, in vitro)

- Model: vestibular-like inner-ear organoid, transcriptomically concordant with in vivo inner ear; lentiviral shRNA knockdown + TNFα challenge ([[inner_ear_organoid_shrna_perturbation]])[r1]
- **Ranked rescue of TNFα-induced SAβ-gal** (median % positive cells): **shRbm25 ~22** > shLuc7l3 ~35 > shPrpf4b ~60 > shSrrm1 ~65, vs shNC+TNFα ~75 → **Rbm25 > Luc7l3 > Prpf4b > Srrm1**[r1]
- shRbm25 also lowered TNFα-induced **γ-H2AX** (DNA damage), **MitoSOX** (oxidative stress) and **cleaved caspase-3** (apoptosis); MYO7A used as HC-integrity readout[r1]
- **LPS also elevates RBM25** in cochlear hair cells → the axis is responsive to inflammatory input, not only to age[r1]

## Cross-modal Behavior

- **RNA (snRNA-seq)**: *Rbm25*/*Luc7l3*/*Prpf4b*/*Srrm1* are enriched transcriptionally only at the **12-month** cochlear timepoint, i.e. the transcript signal is transient[r1]
- **Protein (IF)**: RBM25 **protein** keeps accumulating into 24 mo in both organs — transcript dynamics and protein abundance are **decoupled**, so a 24-mo cochlear IHC must not be called RBM25-low from snRNA-seq alone[r1]
- **RNA–RNA (RIP-seq)**: binding is exonic-CDS-dominant, so target genes are best read out as **bound exons**, not promoter-proximal events[r1]

## Specificity & Pitfalls

- **Similarity to general stress/senescence programs**: the up-arm shares ribosome/RNA-splicing GO terms with the ubiquitous ribosome arm and with inflammaging modules ([[inner_ear_hair_cell_aging_gene_modules]], [[inner_ear_inflammaging_shared_signature]]) — discriminate by *Rbm25*/*Luc7l3* co-enrichment and by nuclear-vs-cytoplasmic dynamics, not by GO term alone[r1]
- **Organ difference**: the ribosome/splicing module rises **continuously** in vestibular HCs but is **short-lived** (12 mo peak) in cochlear HCs — the cochlear RBM25 trajectory (25→56→47) and utricular one (24→38→46) are the protein-level counterpart of that organ divergence[r1]
- **No in vivo validation**: no *Rbm25* loss-of-function mouse, no causal macrophage perturbation, and fibroblasts were never profiled; all rescue data are organoid + shRNA[r1]
- **Nuclear profiling bias**: this is snRNA-seq ([[snrna_seq]]); apparent splicing-module dynamics may partly reflect nuclear RNA processing rather than steady-state cytoplasmic splicing output[r1]
- **Not a marker of a cell type**: RBM25 is broadly expressed; use it as an aging-state variable, never as an identity gate for [[cochlear_inner_hair_cell]] or [[utricular_type_ii_hair_cell_sox2]][r1]
- **Two of the 15 genes are themselves shared aging up-genes** (*Ptgds*, *Apoe*) whose kinetics are rise-then-fall across organs — binding does not imply monotonic target upregulation[r1]

## References

- [r1] Xia, M., et al. (2025). Single-nucleus profiling of mouse inner ear aging uncovers cell type heterogeneity and hair cell subtype-specific age-related signatures. Cell Reports. 10.1016/j.celrep.2025.115781 | year: 2025 | if: 7.5 | weight: 7

## Notes

- **Context page**: [[mouse_inner_ear_aging_snrna_xia2025]] · **Assays**: [[rbm25_rip_seq]], [[inner_ear_organoid_shrna_perturbation]]
- **Sibling programs**: [[inner_ear_hair_cell_aging_gene_modules]] (module-level view) · [[inner_ear_inflammaging_shared_signature]] (macrophage/TNFα upstream arm)
- **Mechanistic chain proposed by the authors**: inflammaging (TNFα⁺ stromal [[inner_ear_macrophage_iba1]]) → RBM25/LUC7L3 spliceosome accumulation in HCs → mis-spliced aging targets (*Ptgds*, *Rgs11*) → senescence, DNA damage, oxidative stress, apoptosis[r1]
- **Caveat on directionality**: whether RBM25 accumulation is cause or consequence of HC senescence is unresolved; the organoid rescue favors a permissive/required role for TNFα-induced senescence[r1]