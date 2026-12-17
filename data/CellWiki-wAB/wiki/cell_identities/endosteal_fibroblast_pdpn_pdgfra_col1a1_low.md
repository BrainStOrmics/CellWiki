---
id: endosteal_fibroblast_pdpn_pdgfra_col1a1_low
type: cell_identity
granularity: cell_type
title: Endosteal Fibroblast (Pdpn+ Pdgfra+ Col1a1-low; bone-facing side of endosteal lining, deep to osteoblasts)
aliases: [Endosteal fibroblast, Pdpn+ Pdgfra+ endosteal fibroblast, BM endosteal fibroblast, Endosteal stroma fibroblast]
cl_id: CL:0000057
parent: fibroblast
confused_with: [arteriolar_fibroblast_pdpn_pdgfra_tunica_externa, osteoblast, osteo_car_cell_arteriolar_cxcl12_alpl, ng2_msc_bone_marrow_pseudotime_apex, smooth_muscle_cell, fibroblast]
core_signature:
  rna:
    pos: [PDPN, PDGFRA]
    lo: [COL1A1]
    neg: [CXCL12, ALPL, BGLAP, TAGLN, PECAM1]
  protein:
    pos: [PDPN, CD140A]
    neg: [CD31, CD45]
---

# Endosteal Fibroblast

> Bone-facing `Pdpn+ Pdgfra+ Col1a1-low` fibroblast of the endosteal lining, positioned **deep to the osteoblasts**; the principal source of the osteoblast-sensed `Bmp`/`PTHrP`/`FGF` signals.

## Contexts

### Mus musculus · Femur Bone Marrow (normal, 8–12 wk C57BL/6J)
- **RNA** (`10x scRNA-seq`, whole femur): +Pdpn[r1], +Pdgfra[r1], **lo:Col1a1**[r1], -Cxcl12[r1], -Alpl[r1], -Bglap[r1], -Tagln[r1], -Pecam1[r1], -Ptprc[r1]
- **Protein** (`immunofluorescence`): PDPN+, CD140A (PDGFRA)+, CD31−, CD45−[r1]
- **Spatial** (`immunofluorescence`): located on the **bone-facing side of the endosteal lining, deep to the osteoblasts** — i.e. sub-osteoblastic, between the osteoblast layer and the bone surface[r1]
- **Spatial** (`CIBERSORT deconvolution of LCM-seq`): contributes to the **endosteal / sub-endosteal** niche profile, together with osteoblasts and chondrocytes[r1]
- **Niche exclusion**: **excluded from the arteriolar niche** — the `Pdpn+ Pdgfra+` programme is split across two anatomically distinct fibroblasts in this atlas, and this one is not arteriolar[r1]
- **Signaling role**: the **main source of osteoblast-sensed signals** — `Bmp`, `PTHrP` and `FGF` ligands in the signaling-enrichment analysis derive largely from endosteal fibroblasts rather than from CAR cells[r1]

## Distinguishing

- **vs [[arteriolar_fibroblast_pdpn_pdgfra_tunica_externa]]**: **both are `Pdpn+ Pdgfra+`** — the marker pair does **not** separate them. The operative split is **anatomical**: endosteal fibroblast = endosteal niche, bone-facing, deep to osteoblasts, `Col1a1-low`; arteriolar fibroblast = envelops `Sca1+/CD31+` arterioles, tunica externa collagen source[r1].
- **vs osteoblast**: osteoblasts are `Bglap(Osteocalcin)+ Col1a1-hi` and `Pdpn−`; the endosteal fibroblast is `Pdpn+` and **`Col1a1-low`**, so the `Col1a1-hi` gate does not mark it[r1].
- **vs [[osteo_car_cell_arteriolar_cxcl12_alpl]]**: Osteo-CAR is `Cxcl12+ Alpl+ Pdpn−`; this fibroblast is `Pdpn+ Cxcl12− Alpl−`[r1].
- **vs [[ng2_msc_bone_marrow_pseudotime_apex]]**: the MSC apex is `Cspg4(Ng2)+ Nes+ Pdpn−`; endosteal fibroblast is `Pdpn+` and lacks `Cspg4/Nes`[r1].
- **vs [[smooth_muscle_cell]]**: SMC is `Tagln(SM22)+ Acta2+ Pdpn−` and located in the arteriolar tunica media; endosteal fibroblast is `Pdpn+ Tagln−`[r1].
- **vs generic [[fibroblast]]**: the canonical `+COL1A1/+COL1A2/+DCN/+LUM` matrix-high fibroblast programme is **not** what defines this cell — here `Col1a1` is explicitly **low**, and identity is carried by `Pdpn`/`Pdgfra` plus niche position[r1].

## Annotation Pitfalls

- **`Pdpn+ Pdgfra+` is a two-cell hazard**: because both the endosteal and arteriolar fibroblasts carry the pair, **a `Pdpn+ Pdgfra+` cluster cannot be annotated without spatial information**. Assign by LCM-seq deconvolution/IF niche position, never by marker pair alone[r1].
- **`Col1a1-low` is the discriminator, not a dropout**: reading low `Col1a1` as technical dropout would collapse this cell into generic fibroblast or into osteoblast[r1].
- **Signaling direction is re-framed**: the paper reframes osteoblast-to-mesenchyme communication — `Bmp`/`PTHrP`/`FGF` sensed by osteoblasts come **from endosteal fibroblasts**, so attributing them to CAR cells is an error[r1].
- **Fibroblast abundance is inflated by crushing**: myofibroblasts and Schwann cells appear **only** in crushed-bone samples, and a **third fibroblast subset remains unassigned** — the fibroblast compartment of this atlas is not fully resolved[r1].
- **Endosteal `Alpl` ubiquity**: `Alpl` is universal at the endosteum in this dataset, blocking CAR-score normalization there; low `Alpl` should not be scored as a positive endosteal-fibroblast feature[r1].
- **Capture caveats**: osteoclasts, neurons and mature megakaryocytes were not recovered (size)[r1].

## References

- [r1] Baccin, C., Al-Sabah, J., Velten, L., Helbling, P. M., Grünschläger, F., Hernández-Malmierca, P., ... & Haas, S. (2020). Combined single-cell and spatial transcriptomics reveal the molecular, cellular and spatial bone marrow niche organization. Nature Cell Biology, 22(1), 38-48. 10.1038/s41556-019-0439-6 | year: 2020 | if: 17.3 | weight: 14.3

## Notes

- Cell Ontology anchor `CL:0000057` (fibroblast); `parent: fibroblast` — this is a tissue/niche-resolved fibroblast state, not a distinct lineage[r1].
- **Not a cytokine source**: unlike the CAR cells ([[car_cells_professional_cytokine_producers]]), this fibroblast is outside the highest-cytokine-diversity compartment; its signaling contribution is read at the osteoblast-sensed-ligand level ([[osteoblast_sensed_signals_from_endosteal_fibroblasts]])[r1].
- Paired reading: [[bone_marrow_niche_four_compartment_spatial_map]], [[lcm_seq_laser_capture_microdissection_rnaseq]], [[cibersort_deconvolution_of_lcmseq_niches]].
- **Assay provenance**: 7,497 cells, 32 clusters, 8–12-week C57BL/6J females, whole-femur dissociation; spatial assignment by CIBERSORT deconvolution of LCM-seq niches, complemented by immunofluorescence[r1].