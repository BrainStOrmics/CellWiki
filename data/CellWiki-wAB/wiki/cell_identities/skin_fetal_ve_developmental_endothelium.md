---
id: skin_fetal_ve_developmental_endothelium
type: cell_identity
granularity: cell_state
title: First-Trimester Fetal Skin Vascular Endothelium — Aligned with Adult VE3 (leukocyte adhesion/trafficking)
aliases: [Fetal skin VE, Fetal vascular endothelium, Fetal VE3-like endothelium, 7-10 PCW skin vascular EC]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_cell, skin_lymphatic_ec_le1_le2_pdpn_lyve1, skin_fibroblast_mmp2_col1a1_fb1]
core_signature:
  rna:
    pos: [PECAM1, ACKR1, SNCG]
    neg: [LYVE1, PDPN]
---

# First-Trimester Fetal Skin Vascular Endothelium

> Vascular endothelium of human skin at **7–10 PCW**; it aligns transcriptionally with the **adult VE3** state (`SNCG+ ACKR1^hi IL6+ IL33+ SELE+ ICAM1+`, post-capillary venular / HEV-like) and expresses **leukocyte adhesion and trafficking** genes — the **developmental counterpart** of the disease-expanded `ACKR1+` venular endothelium[r1].

## Contexts

### Homo sapiens · Skin (first trimester, 7–10 PCW)
- **RNA** (`10x 3′ scRNA-seq`, fetal skin): +PECAM1 (CD31)[r1], +ACKR1[r1], +SNCG (γ-synuclein)[r1], -LYVE1[r1], -PDPN[r1]
- **Cross-stage alignment** (`Seurat TransferAnchors`, cross-dataset integration): fetal skin vascular EC aligns **with adult VE3**, the venular/HEV-like state, rather than with VE1/VE2[r1]
- **Conserved module**: **112 genes** shared between fetal VE and adult VE3; enriched GO terms include regulation of angiogenesis, leukocyte chemotaxis, TGFβ signalling, leukocyte adhesion, T-cell activation and IL-8 response; the module contains stress (`HSPA1A/HSPA1B/DNAJB1/JUN/FOSB`), chemotaxis (`CCL3/CCL4`) and angiogenic/angiopoietin (`EGR1/PTGS2/SOCS3/IL6`) genes[r1]
- **Functional reading**: fetal skin VE is already **leukocyte-trafficking competent** — a developmental specialization that the adult state re-uses at sites of inflammation[r1]
- **niche:fetal_skin_primitive_vasculature** — the fetal vasculature is not resolved into the adult VE1/VE2/VE3 taxonomy; the VE3 assignment is an **alignment**, not a re-annotation[r1]

### Homo sapiens · Skin (adult — reference comparator for this state)
- **RNA** (`10x 3′ scRNA-seq`): adult VE3 is ~**2% of ECs**, `SNCG+ ACKR1^hi IL6+ IL33+ SELE+ ICAM1+`[r1]
- **Protein / Spatial** (`IHC`, `whole-mount IF`): SNCG+ PECAM1+ cells mark **distended superficial dermal vessels** in situ[r1]
- **Disease behaviour (context for the developmental alignment)**: VE3 expands in AD non-lesional (p = 1.3 × 10⁻²) and lesional (p = 1.5 × 10⁻⁴), and in psoriasis non-lesional (p = 1.3 × 10⁻³) and lesional (p = 6.2 × 10⁻⁹); ACKR1 IHC confirms expansion (AD p = 3.0 × 10⁻⁵; psoriasis p = 2.4 × 10⁻¹³ vs healthy); VE3 **declines 12 weeks post-methotrexate** (p = 5.0 × 10⁻²)[r1]

## Distinguishing

- **vs [[skin_lymphatic_ec_le1_le2_pdpn_lyve1]]**: lymphatic EC are `+LYVE1/+PDPN/+PROX1`; fetal/adult VE3-side vascular EC are `LYVE1− PDPN−` and `PECAM1(CD31)`-positive[r1].
- **vs [[endothelial_cell]] pan-endothelial gate**: `PECAM1/CDH5/VWF/CLDN5` are shared; the VE3-aligned/developmental state is specified by **`ACKR1^hi` + `SNCG`**, plus the adhesion program (`SELE`, `ICAM1`, `IL6`, `IL33`)[r1].
- **vs [[skin_fibroblast_mmp2_col1a1_fb1]]**: fibroblasts are `COL1A1/COL1A2/MMP2/NT5E+`, `PECAM1−`; EC vs fibroblast is not a subtle call in this atlas[r1].
- **Fetal VE ≠ fetal VE3 "cell type"**: the claim is a **transcriptomic alignment + conserved 112-gene module**, not that a fetal vessel is anatomically a post-capillary venule. The fetal vasculature is developmentally immature[r1].

## Annotation Pitfalls

- **Do not call fetal EC "VE3"**: state explicitly that the fetal endothelium **aligns with** (is transcriptionally most similar to) adult VE3. Naming it VE3 conflates an anatomical/segment label with an alignment result[r1].
- **`ACKR1` is broad**: ACKR1 (DARC) is the Duffy antigen receptor expressed by venular EC generally, not a VE3-exclusive marker; combined with `SNCG`/`SELE`/`ICAM1` it identifies the HEV-like state[r1].
- **Dissociation-stress overlap**: the fetal-conserved module includes `HSPA1A/HSPA1B/DNAJB1/JUN/FOSB`; the authors re-included the analysis after removing a dissociation-stress module and report conclusions hold — apply the same control when scoring this module in new data[r1].
- **Fetal window only 7–10 PCW**: later vascular maturation/remodelling (and thus whether the VE3-like program persists) is outside the sampling frame[r1].

## References

- [r1] Reynolds, G., Vegh, P., Fletcher, J., Poyner, E. F. M., Stephenson, E., Goh, I., ... & Haniffa, M. (2021). Developmental cell programs are co-opted in inflammatory skin disease. Science, 371(6527), eaba6500. | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- **Companion context**: [[reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas]].
- **Linked features**: [[skin_coopted_developmental_program_mac2_ve3_leukocyte_migration]] (112-gene VE3↔fetal VE module), [[skin_ackr1_cxcl8_ve3_mac2_lymphocyte_recruitment_axis]] (ACKR1 on VE3 ↔ CXCL8/IL-8 on Mac2; F13A+/ACKR1+/CD31+ apposition), [[skin_disease_resolution_mac2_ve3_methotrexate_tracking]].
- **Method note**: EC and EC-adjacent states were profiled with the 10x droplet arm after FACS enrichment of epidermis/dermis ([[skin_facs_epidermis_dermis_contiguous_gate_sort]]); validation by ACKR1 IHC, flow cytometry in psoriasis, and AutoGeneS deconvolution of bulk RNA-seq (GSE121212)[r1].