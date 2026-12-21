---
id: hsc_rgs5_homeostatic_scar_excluded
type: cell_identity
granularity: cell_state
title: Homeostatic Hepatic Stellate Cell — RGS5+ (Mes(2)); Absent from the Fibrotic Niche
aliases: [Mes(2), RGS5+ HSC, Homeostatic HSC, Quiescent-like HSC, RGS5+ hepatic stellate cell]
cl_id: CL:0000632
parent: hepatic_stellate_cell
confused_with: [sames_scar_associated_mesenchymal_pdgfra, hepatic_stellate_cell, smooth_muscle_cell, pericyte]
core_signature:
  rna:
    pos: [RGS5, IGFBP5, ADAMTS1, GEM]
    lo: [COL1A1, TIMP1]
    neg: [PTPRC, EPCAM, PECAM1]
---

# Homeostatic Hepatic Stellate Cell — RGS5+ (Mes(2)); Absent from the Fibrotic Niche

> The **homeostatic** mesenchymal pole of the human liver: `RGS5+ IGFBP5+ ADAMTS1+ GEM+` with low fibrillar-collagen output (`Mes(2)`)[r1]. Its defining disease property is a **negative** one — `RGS5+` cells are **absent from the fibrotic niche**, i.e. this is the mesenchyme that is *displaced* when the scar forms[r1].

## Contexts

### Homo sapiens · Liver (Cirrhosis / fibrotic niche — ABSENT)
- **Absence statement (primary claim)**: `RGS5+` cells are **not recovered from the fibrotic niche** in human cirrhosis; the scar mesenchyme is instead [[sames_scar_associated_mesenchymal_pdgfra]][r1]
- **Trajectory evidence**: along the **human HSC → SAMes** pseudotime/RNA-velocity axis, `RGS5, IGFBP5, ADAMTS1, GEM` are **downregulated** — the four genes that define this page are exactly the genes lost during fibrogenesis[r1]
- **Interpretation**: displacement, not necessarily death — the atlas supports a *transition* (homeostatic program extinguished) rather than a formal demonstration of apoptotic loss[r1]

### Homo sapiens · Liver (Healthy / control)
- **RNA** (`10x 3' v2 scRNA, CD45− NPC fraction`): +RGS5[r1], +IGFBP5[r1], +ADAMTS1[r1], +GEM[r1], lo:COL1A1[r1], lo:TIMP1[r1], -PTPRC[r1], -PECAM1[r1], -EPCAM[r1]
- **Cluster**: `Mes(2)` in the 21-cluster/10-lineage liver-resident atlas (66,135 cells, 10 livers; n=5 healthy, n=5 cirrhotic)[r1]
- **Neighbouring mesenchymal clusters**: `Mes(1)` = `MYH11+` vascular smooth muscle, `Mes(3)` = [[sames_scar_associated_mesenchymal_pdgfra]], `Mes(4)` = mesothelial[r1]
- **Comparator (non-diseased liver, independent atlas)**: [[hepatic_stellate_cell]] — `COL1A1+ COL1A2+ DCN+ ACTA2+ DES+`, `-PECAM1 -PTPRC -EPCAM`[r2]

## Distinguishing

- **vs [[sames_scar_associated_mesenchymal_pdgfra]]**: this is the primary discrimination. SAMes = `PDGFRA+ COL1A1hi COL1A2hi COL3A1hi TIMP1+` **and** `lo:RGS5/lo:IGFBP5/lo:ADAMTS1/lo:GEM`, scar-localised; this page = the reciprocal polarity, non-scar. Note the two are **not** a simple marker flip on a single gene — use the combined `RGS5/IGFBP5/ADAMTS1/GEM` ↕ `COL1A1/COL1A2/COL3A1/TIMP1` axis[r1].
- **vs [[hepatic_stellate_cell]]** (parent): the parent page covers the non-diseased-liver stellate/myofibroblast compartment resolved with `ACTA2/DES` and a **compound** quiescent-or-activated label, and explicitly flags that the quiescent-vs-activated partition is unresolved there[r2]. This child supplies the cirrhosis-context partition using the `RGS5` program and an **explicit scar-exclusion** statement[r1]. `ACTA2` is not the discriminator here — `RGS5` program loss is.
- **vs [[smooth_muscle_cell]] / `Mes(1)`**: `Mes(1)` is `MYH11+`; this page is not `MYH11+`-anchored.
- **vs [[pericyte]]**: `RGS5` is also a pericyte/mural marker — in this atlas the `RGS5+` mesenchymal cluster is **annotated as stellate/homeostatic mesenchyme** on the strength of its liver position and its loss along the HSC→SAMes axis, not by `RGS5` alone[r1]. Requires a mural negative (e.g. `MYH11`/`PDGFRB` context) before annotating pericyte.

## Annotation Pitfalls

- **`RGS5` is not pericyte-exclusive**: `RGS5` is shared between pericytes/mural cells and this homeostatic mesenchymal state; a `RGS5+` cluster in liver must be assigned by the mesenchymal neighborhood + disease behaviour, not by `RGS5` positivity alone[r1].
- **"Absent from the fibrotic niche" is a spatial/abundance claim, not proof of elimination**: the paper's evidence is absence from the scar-associated clusters plus trajectory-based downregulation of the four genes; it does not establish apoptosis or emigration[r1].
- **`lo:COL1A1` here is relative**: this is a low-output homeostatic program, not a collagen-null cell; the atlas's collagen-restriction statement (collagen I/III confined to the mesenchymal lineage across all clusters) means a `COL1A1` read in a non-mesenchymal cluster is artefact, and a low `COL1A1` read in `Mes(2)` is expected rather than informative[r1].
- **Sorted-fraction denominator**: the CD45− NPC fraction was FACS-sorted separately from CD45+, so this state's proportions live inside the non-parenchymal fraction only[r1].
- **Digest sensitivity**: dissociation was <3 h pronase/collagenase B by design; short-digest protocols can activate mesenchymal cells ex vivo (see [[scrna_10x_3p_liver_cd45_sort_ramachandran2019]]) — a "homeostatic" signature in a long-digest dataset may be underestimated[r1].

## References

- [r1] Ramachandran, P., Dobie, R., Wilson-Kanamori, J. R., Dora, E. F., Henderson, B. E. P., Luu, N. T., ... & Henderson, N. C. (2019). Resolving the fibrotic niche of human liver cirrhosis at single-cell level. Nature, 575(7783), 512-518. 10.1038/s41586-019-1631-3 | year: 2019 | if: 50.5 | weight: 47
- [r2] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., ... & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. 10.1038/s41586-019-1373-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- Child state of [[hepatic_stellate_cell]] (`parent: hepatic_stellate_cell`, `CL:0000632`), which remains the lineage anchor; this page is the **homeostatic, scar-excluded** pole and exists to make the displacement readable as a named entity.
- Reciprocal partner: [[sames_scar_associated_mesenchymal_pdgfra]] (the cirrhosis-expanded, HSC-derived scar mesenchyme).
- Source atlas: [[human_cirrhotic_liver_cd45_npc_ramachandran2019]]; assay: [[scrna_10x_3p_liver_cd45_sort_ramachandran2019]].
- **Conflict status**: no direct contradiction with [r2] — [r2] leaves the quiescent-vs-activated partition unresolved and flags it in its Notes; [r1] supplies that partition. Logged in `contradictions.md` as a **resolution**, not a conflict.
- **Open question**: whether `RGS5+` homeostatic HSCs are still present in cirrhotic liver outside the scar (e.g. in parenchymal nodules) but simply not sampled in the sorted fractions; the paper reports absence from the niche, not absence from the organ[r1].