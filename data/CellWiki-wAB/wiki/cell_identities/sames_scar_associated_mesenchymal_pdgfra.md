---
id: sames_scar_associated_mesenchymal_pdgfra
type: cell_identity
granularity: cell_state
title: Scar-Associated Mesenchymal Cell (SAMes) — PDGFRA+ COL1A1/COL1A2/COL3A1 TIMP1+ (Cirrhosis-Expanded; HSC-Derived)
aliases: [SAMes, SAMesA, SAMesB, Mes(3), Scar-associated mesenchymal cell, PDGFRA+ scar mesenchymal cell]
cl_id: CL:0000057
parent: fibroblast
confused_with: [hepatic_stellate_cell, hsc_rgs5_homeostatic_scar_excluded, mycaf_lrrc15_terminal, smooth_muscle_cell]
core_signature:
  rna:
    pos: [PDGFRA, COL1A1, COL1A2, COL3A1, TIMP1]
    lo: [RGS5, IGFBP5]
    neg: [PTPRC, EPCAM, PECAM1]
---

# Scar-Associated Mesenchymal Cell (SAMes) — PDGFRA+ COL1A1/COL1A2/COL3A1 TIMP1+ (Cirrhosis-Expanded; HSC-Derived)

> Cirrhosis-expanded, **fibrotic-niche-restricted** mesenchymal cell (`Mes(3)`) gating `PDGFRA+ COL1A1+ COL1A2+ COL3A1+ TIMP1+` with `RGS5/IGFBP5` down[r1]. It is the **collagen-producing output organ** of the hepatic fibrotic niche and the receptor-bearing target of both [[samphi_scar_associated_macrophage_trem2_cd9]] and scar endothelial signalling[r1].

## Contexts

### Homo sapiens · Liver (Cirrhosis / fibrotic niche)
- **RNA** (`10x 3' v2 scRNA, CD45− NPC fraction`): +PDGFRA[r1], hi:COL1A1[r1], hi:COL1A2[r1], hi:COL3A1[r1], +TIMP1[r1], lo:RGS5[r1], lo:IGFBP5[r1], -PTPRC[r1], -PECAM1[r1], -EPCAM[r1]
- **Cluster**: `Mes(3)` in the 21-cluster/10-lineage liver-resident atlas (66,135 cells, 10 livers); annotated **SAMes**[r1]
- **Abundance & topography**: **expanded in cirrhosis** and maps to the **fibrotic niche**; the three scar populations (SAMΦ, SAEndo, SAMes) are topographically co-localised within collagen-positive septae[r1]
- **Collagen-restriction statement**: across **all** clusters of the atlas, **collagen I/III expression is restricted to the mesenchymal lineage** — i.e. `COL1A1/COL1A2/COL3A1` reads in a non-mesenchymal cluster are artefact, not identity[r1]
- **Trajectory (pseudotime + RNA velocity)**: **human HSC → SAMes**; the transition is accompanied by **↑ COL1A1, COL1A2, COL3A1, TIMP1** and **↓ RGS5, IGFBP5, ADAMTS1, GEM**[r1]
- **Subclusters**: **SAMesB = OSR1+** (also carrying portal-fibroblast markers; **periportal** in healthy liver, **scar-associated** in disease) and an **SAMesA-like** subcluster[r1]
- **Signalling input — macrophage arm**: `PDGFRA` receives **PDGFB** and `TNFRSF12A` receives **TNFSF12** from [[samphi_scar_associated_macrophage_trem2_cd9]]; both ligands induce primary human fibroblast/HSC proliferation and are blocked by receptor blockade — see [[fibrotic_neck_tnfsf12_pdgfb_samphi_to_sames_axis]][r1]
- **Signalling input — endothelial arm**: **NOTCH3** is localised on `PDGFRα+` SAMes in the fibrotic niche and is engaged by endothelial **JAG1/JAG2/DLL4**; cirrhotic EC + primary HSC co-culture raises fibrillar collagen and is **blocked by the Notch inhibitor dibenzazepine (DBZ)** and by **NOTCH3 knockdown** — see [[fibrotic_neck_saendo_jag_notch3_axis_dbz]][r1]
- **Functional readout**: sorted SAMΦ conditioned media increases **fibrillar collagen expression by primary human HSC**, i.e. the SAMes-equivalent output state is inducible by macrophage secretome in vitro[r1]

### Homo sapiens · Liver (Healthy / control)
- **RNA**: the homeostatic mesenchymal pole is [[hsc_rgs5_homeostatic_scar_excluded]] (`Mes(2)`, `RGS5+`), which is **absent from the fibrotic niche**[r1]; the OSR1+ SAMesB program is **periportal** in healthy liver and becomes **scar-associated** in disease[r1]
- **Comparator**: healthy-liver HSC/mesenchyme curated as [[hepatic_stellate_cell]] (`COL1A1/COL1A2/DCN/ACTA2/DES`, `-PECAM1 -PTPRC -EPCAM`)[r2]

## Distinguishing

- **vs [[hepatic_stellate_cell]]** (non-diseased-liver HSC/myofibroblast): shared `+COL1A1/+COL1A2` collagen-ECM program. The healthy-liver page resolves a single compound "stellate cell / myofibroblast" label without a quiescent-vs-activated partition[r2]; the cirrhotic atlas supplies that partition — `Mes(2) RGS5+` (homeostatic, scar-excluded) → `Mes(3) PDGFRA+ COL1A1hi TIMP1+` (SAMes, scar-resident)[r1].
- **vs [[hsc_rgs5_homeostatic_scar_excluded]]**: `RGS5` is the discriminating negative. SAMes are `lo:RGS5 / lo:IGFBP5 / lo:ADAMTS1 / lo:GEM`; the homeostatic HSC is `RGS5+` and **not** recovered from the fibrotic niche[r1].
- **vs [[mycaf_lrrc15_terminal]] / tumour myCAF entries**: tumour myCAF are `LRRC15+`-anchored and tumour-restricted; SAMes are a **cirrhosis scar** state anchored on `PDGFRA+ COL1A1/COL1A2/COL3A1 TIMP1+` and on being the NOTCH3/PDGFRA receptor pole of the intra-scar interactome[r1].
- **vs [[smooth_muscle_cell]] / `Mes(1)`**: `Mes(1)` is `MYH11+` vascular smooth muscle; SAMes are `MYH11−` (not reported positive) with high fibrillar collagens[r1].
- **`PDGFRA` alone is not sufficient**: `PDGFRA` is a generic fibroblast marker (see [[fibroblast]]); the cirrhosis-specific reading requires the `COL1A1/COL1A2/COL3A1 hi` + `TIMP1+` + `lo:RGS5` combination plus scar topography[r1,r3].

## Annotation Pitfalls

- **"mesenchymal cell" is the measurement, not a lineage re-assignment**: the `HSC → SAMes` trajectory (pseudotime + RNA velocity) makes SAMes **HSC-derived** in this atlas; do not annotate SAMes as a circulation-recruited fibroblast without additional evidence[r1].
- **`OSR1+` SAMesB is position-dependent**: the same `OSR1+` portal-fibroblast program is **periportal in healthy liver** and **scar-associated in disease** — its presence is not by itself a fibrosis claim; the address changes with disease[r1].
- **`COL1A1`/`COL3A1` ambient read-through**: because collagen I/III is mesenchymal-restricted, any collagen signal in an endothelial or macrophage cluster in this atlas should be read as ambient/doublet, and conversely the absence of collagen in a mesenchymal candidate is expected under droplet dropout[r1].
- **Dissociation and stress**: the workflow was designed for **<3 h** from patient to encapsulation using pronase/collagenase B; mesenchymal activation genes are dissociation-sensitive, so `ACTA2`/collagen induction in short-digest protocols must not be over-read as in-vivo activation (see [[scrna_10x_3p_liver_cd45_sort_ramachandran2019]])[r1].
- **Sorted-fraction denominators**: CD45+ and CD45− fractions were sorted separately, so SAMes proportions are within the CD45− NPC fraction, not whole-liver[r1].

## References

- [r1] Ramachandran, P., Dobie, R., Wilson-Kanamori, J. R., Dora, E. F., Henderson, B. E. P., Luu, N. T., ... & Henderson, N. C. (2019). Resolving the fibrotic niche of human liver cirrhosis at single-cell level. Nature, 575(7783), 512-518. 10.1038/s41586-019-1631-3 | year: 2019 | if: 50.5 | weight: 47
- [r2] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., ... & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. 10.1038/s41586-019-1373-2 | year: 2019 | if: 50.5 | weight: 47
- [r3] https://www.proteinatlas.org/ENSG00000134853-PDGFRA | year: na | if: na | weight: 20

## Notes

- Child state of [[fibroblast]] (`parent: fibroblast`, `CL:0000057`); the HSC lineage anchor is [[hepatic_stellate_cell]] (`CL:0000632`), and the HSC→SAMes trajectory is the reason both parents are relevant.
- Source atlas: [[human_cirrhotic_liver_cd45_npc_ramachandran2019]]; assay: [[scrna_10x_3p_liver_cd45_sort_ramachandran2019]].
- Druggable receptor poles hosted here: **PDGFRA**, **TNFRSF12A**, **NOTCH3** — the three therapeutic candidates named by the paper[r1].
- **Cross-species**: mouse CCl4 fibrosis comparators are aggregated against human clusters by canonical correlation analysis (CCA) — see [[sc_aggregation_cross_species_human_mouse_liver]].
- **Conflict status**: the HSC→SAMes trajectory with `↓RGS5` complements (does not contradict) the Aizarani non-diseased-liver compound "stellate cell / myofibroblast" label[r1,r2]; the unresolved quiescent-vs-activated partition flagged on [[hepatic_stellate_cell]] is partially answered here. Logged in `contradictions.md`.