---
id: skin_fetal_macrophage_dominant_first_trimester
type: cell_identity
granularity: cell_state
title: First-Trimester Fetal Skin Macrophage (dominant MP at 7–10 PCW; C1QC+ FCGR2A+ CTSB+)
aliases: [Fetal skin macrophage, First-trimester skin macrophage, Fetal macrophage, 7-10 PCW skin macrophage]
cl_id: CL:0000235
parent: macrophage
confused_with: [skin_macrophage_f13a1_nr4a1_mac2_lesional, macrophage, skin_langerhans_cell_lc1_proliferative]
core_signature:
  rna:
    pos: [C1QC, FCGR2A, CTSB]
---

# First-Trimester Fetal Skin Macrophage

> The **dominant mononuclear phagocyte** of human skin at 7–10 post-conception weeks; `C1QC+ FCGR2A+ CTSB+`. It is the developmental counterpart of the adult disease-expanded [[skin_macrophage_f13a1_nr4a1_mac2_lesional]] state, sharing a **91-gene conserved module** with it[r1].

## Contexts

### Homo sapiens · Skin (first trimester, 7–10 PCW)
- **RNA** (`10x 3′ scRNA-seq`, fetal skin): macrophages are the **dominant mononuclear-phagocyte (MP) compartment** in first-trimester skin[r1]
- **RNA**: +C1QC[r1], +FCGR2A[r1], +CTSB[r1] — the enriched module distinguishing fetal MPs from their adult counterparts[r1]
- **Protein** (`flow / IF` context): the fetal skin immune compartment is already populated; the authors emphasize that **DC1, DC2 and Langerhans cells are present by 7 PCW**, i.e. before bone-marrow haematopoiesis is established[r1]
- **Cross-stage alignment** (`Seurat TransferAnchors`, cross-dataset integration): fetal skin macrophages **align most closely with adult Mac2 (F13A1+ NR4A1+ NR4A2+ KLF4+)**, not with adult Mac1[r1]
- **Conserved module**: 91 genes shared with adult Mac2 — stress (`HSPA1A/HSPA1B/DNAJB1/JUN/FOSB`), chemotaxis (`CCL3/CCL4`), angiogenic/angiopoietin (`EGR1/PTGS2/SOCS3/IL6`); enriched GO terms include regulation of angiogenesis, leukocyte chemotaxis, TGFβ signalling, leukocyte adhesion, T-cell activation and IL-8 response[r1]
- **niche:fetal_skin_primitive_myeloid_pool** — the fetal MP compartment is not subdivided into the adult 14-state taxonomy; treat `C1QC/FCGR2A/CTSB` as a **module-level** signature, not as a validated gate[r1]

## Distinguishing

- **vs [[skin_macrophage_f13a1_nr4a1_mac2_lesional]] (adult Mac2)**: same conserved program, different developmental window and annotation frame. Fetal MPs are named by `C1QC/FCGR2A/CTSB`; adult Mac2 by `F13A1/NR4A1/NR4A2/KLF4`. Do **not** collapse the two into one cluster — the claim is **module conservation**, not clonal identity[r1].
- **vs adult Mac1 (`C1QB+ C1QC+ CD163+ MARCO+`)**: `C1QC` is shared with Mac1, so `C1QC+` **alone** cannot identify the fetal state; use `FCGR2A`/`CTSB` plus the fetal stage context[r1].
- **vs [[skin_langerhans_cell_lc1_proliferative]]**: fetal LCs are a separate lineage (Langerin+ `CD207+`) and, notably, fetal LCs correlate **poorly** with adult LCs — a contrast to the fetus↔Mac2 alignment[r1].
- **vs [[macrophage]] lineage anchor**: `CD68/CD14/CSF1R` lineage markers are shared; the fetal state is defined by module enrichment plus stage[r1].

## Annotation Pitfalls

- **Fetal LC ≠ adult LC, but fetal macrophage ≈ adult Mac2**: these two cross-stage alignments point in **opposite directions**. The poor fetal↔adult LC correlation is interpreted as a **yolk-sac / fetal-liver origin** for LCs (vs bone-marrow HSC origin in adults), whereas macrophage program conservation is interpreted as developmental program **re-use** in disease. Do not generalize either direction to the whole myeloid compartment[r1].
- **Narrow window**: the fetal comparator is only **7–10 PCW**; "absent in fetal" statements for later-arising populations (e.g. adult-type resident subsets) are out of scope and uninformative[r1].
- **`C1QC` is a double-edged marker**: it marks both fetal macrophages and adult Mac1 (the state that is **depleted** in lesional AD/psoriasis). `C1QC+` must never be used to claim "the fetal-aligned, disease-expanded macrophage"[r1].
- **No protein-level validation** of the fetal signature was reported; the fetal state rests on scRNA-seq + cross-dataset anchor transfer only[r1].

## References

- [r1] Reynolds, G., Vegh, P., Fletcher, J., Poyner, E. F. M., Stephenson, E., Goh, I., ... & Haniffa, M. (2021). Developmental cell programs are co-opted in inflammatory skin disease. Science, 371(6527), eaba6500. | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- **Companion context**: [[reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas]].
- **Linked feature**: [[skin_coopted_developmental_program_mac2_ve3_leukocyte_migration]] (the 91-gene Mac2↔fetal macrophage module; the parallel VE3↔fetal VE module is 112 genes).
- **Developmental haematopoiesis**: the co-presence of macrophages, DC1, DC2 and LCs at 7 PCW supports a **pre-bone-marrow** source for skin mononuclear phagocytes; see also the ILC-dominant lymphoid pool at this stage in [[skin_ilc_innate_lymphoid_skin_fetal_to_adult]][r1].