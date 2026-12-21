---
id: osteo_car_cell_arteriolar_cxcl12_alpl
type: cell_identity
granularity: cell_type
title: Osteo-CAR Cell — Cxcl12+ Alpl+ Sp7-high LepR-low Bone Marrow Stromal Cell (CD200-hi CD61-hi; arteriolar and non-vascular)
aliases: [Osteo-CAR, OsteoCAR, Osteo-CXCL12-abundant reticular cell, Cxcl12-abundant reticular cell (osteogenic), Alpl+ CAR cell, CD200hi CD61hi stromal cell, P3 WIF1-high LepR+ MSC, P4 SPP1-high IBSP-high LepR+ MSC, osteo-primed LepR+ perivascular cell]
cl_id: CL:0002506
parent: ng2_msc_bone_marrow_pseudotime_apex
confused_with: [adipo_car_cell_perisinusoidal_cxcl12, ng2_msc_bone_marrow_pseudotime_apex, endosteal_fibroblast_pdpn_pdgfra_col1a1_low, arteriolar_fibroblast_pdpn_pdgfra_tunica_externa, osteolineage_bone_marrow_three_state_o1_o2_o3, bm_endothelial_arteriolar_sca1_ly6a]
core_signature:
  rna:
    pos: [CXCL12, ALPL, SP7]
    lo: [LEPR]
    neg: [PDPN, TAGLN, PECAM1, BGLAP]
  protein:
    pos: [CD200, CD61, CXCL12, ALPL]
---

# Osteo-CAR Cell

> `Cxcl12+ Alpl+ Sp7(osterix)-hi Lepr-lo` bone marrow reticular stromal cell occupying the **arteriolar** and **non-vascular** niches; the osteogenic arm of the CAR compartment and the only cell type assigned to the non-vascular niche. In the LepR-Cre lineage-sorted atlas it corresponds to the **osteo-primed `P3 (Wif1-high)` and `P4 (Spp1-high Ibsp-high)`** cells — the osteogenic pole of the [[lepr_msc_adipo_osteo_pseudotime_continuum_5fu_p5]][r2].

## Contexts

### Mus musculus · Femur Bone Marrow (normal, 8–12 wk C57BL/6J)
- **RNA** (`10x scRNA-seq`, whole femur): +Cxcl12[r1], +Alpl[r1], **hi:Sp7**[r1], lo:Lepr[r1], -Pdpn[r1], -Tagln[r1], -Pecam1[r1], -Bglap[r1]
- **Morphology** (`imaging`): **reticular** (process-bearing) morphology, i.e. a stromal network cell rather than a plump osteoblast[r1]
- **Protein / surface proxy**: CD200-hi, CD61-hi — the `CD200hi CD61hi` surface bin, which is **shared with the Ng2+ MSC apex** and is therefore not by itself discriminative[r1]
- **Spatial** (`immunofluorescence`): adjacent to and covering **Sca1+ / CD31+ arterioles** — the arteriolar-niche stromal component[r1]
- **Spatial** (`CIBERSORT deconvolution of LCM-seq`): contributes to the **arteriolar** niche profile AND is the **sole population assigned to the non-vascular niche**[r1]
- **Spatial** (`RNA-Magnet`): predicted destination = **arteriolar niche**, recapitulating the LCM-seq enrichment[r1]
- **Functional class**: a **"professional cytokine-producing cell"** — CAR cells collectively show the highest cytokine diversity and highest cytokine-mRNA fraction, sourcing `Cxcl12`, `Kitl(Scf)`, `Il7`, `Csf1`[r1]
- **Arteriolar cytokine economy**: together with [[arteriolar_fibroblast_pdpn_pdgfra_tunica_externa]], [[smooth_muscle_cell]] and [[bm_endothelial_arteriolar_sca1_ly6a]], forms the arteriolar niche whose net cytokine/GF output is significantly higher than the non-vascular niche (p<0.001)[r1]

### Mus musculus · Femur Bone Marrow (normal, 8–10 wk; LepR-Cre × Rosa26-LSL-tdTomato, lineage-sorted)  <!-- substate: P3 WIF1-high / P4 SPP1-high -->
- **RNA** (`10x scRNA-seq`, CD45⁻Ter119⁻tdTomato⁺ perivascular/MSPC sort; 9,622 steady-state cells): the `Lepr+` perivascular compartment resolves into an **adipogenic↔osteogenic pseudotime continuum** whose **osteogenic pole** is this cell: **P3 = `Wif1`-high** and **P4 = `Spp1`-high `Ibsp`-high**[r2]
- **Substate markers**: +Wif1[r2] (P3), +Spp1[r2] (P4), +Ibsp[r2] (P4), on the `Lepr+` backbone +Lepr[r2], +Cxcl12[r2], +Kitl[r2], +Il7[r2]
- **Contrast against the adipogenic pole** ([[adipo_car_cell_perisinusoidal_cxcl12]]): P1/P2 are `Mgp`-high (`P1`) / `Lpl`-high (`P2`), `Vcam1`-high, `Cd63`-low, CFU-F-enriched and `Esm1+`; the osteo-primed P3/P4 sit at the **opposite end** of the same trajectory[r2]
- **Protein / surface proxy**: **CD200/CD63**-defined `LepR+` cells are described as **trabecular-localised** — i.e. the osteo-primed pole maps onto the trabecular/endosteal surface rather than the central sinusoids[r2]
- **Spatial**: P3/P4 position on the **trabecular** side of the marrow, consistent with the osteogenic arm of the continuum[r2]
- **Cytokine/GF output**: the `Lepr+` perivascular compartment is a major source of `Cxcl12`, `Kitl`, `Il7`, `Il15`, `Il34`, `Csf1`, `Bmp4`, `Ccl19`, `Ccl2` — a pool contributed by the whole continuum, not separable to one substate by this analysis[r2]
- **Stress behavior**: after 5-FU the continuum **contracts at the osteolineage pole** while P2 expands and a novel adipo-primed **P5** state appears — the osteo-primed P3/P4 are therefore the *depleted* arm under chemotherapy (see [[bone_marrow_5fu_stress_niche_response_program]])[r2]

## Distinguishing

- **vs [[adipo_car_cell_perisinusoidal_cxcl12]]**: the **`Alpl` split is the primary discriminant** — Osteo-CAR is `Alpl+`, Adipo-CAR is `Alpl−`. Supporting axes: `Sp7-hi / Lepr-lo` (Osteo) vs `Lepr-hi / Sp7-lo` (Adipo), and surface `CD200-hi CD61-hi` vs `CD200-mid CD61-lo`[r1]. In the lineage-sorted LepR-Cre atlas the same split reads as the **pseudotime poles**: `Wif1`-high `Spp1`-high `Ibsp`-high (P3/P4, osteo-primed, this page) vs `Mgp`-high `Lpl`-high `Vcam1`-high `Cd63`-low (P1/P2, adipogenic, Adipo-CAR)[r2].
- **vs [[ng2_msc_bone_marrow_pseudotime_apex]]**: the MSC apex is `Cspg4(Ng2)+ Nes+ Cxcl12-neg/lo` and shares the `CD200hi CD61hi` bin with Osteo-CAR; the usable split is `+Cspg4/+Nes` + `Cxcl12-lo` (MSC) versus `Cxcl12+` and a reticular, vessel-associated position (Osteo-CAR)[r1].
- **vs [[osteolineage_bone_marrow_three_state_o1_o2_o3]]**: the Col2.3-Cre osteolineage states O1/O2/O3 are `Col1a1`-high bone-lining osteoblasts (`Bglap(Osteocalcin)+` in O3, `Col16a1`/`Fbn1`/`Igf1` in O1/O2); Osteo-CAR keeps `Sp7` but is `Bglap−`, `Col1a1`-low and **reticular** — high `Sp7` alone, or `Ibsp+` alone, must not be read as an osteoblast[r1,r2]. Note that `Spp1`/`Ibsp` belong to the **osteo-primed perivascular** programme in the LepR-Cre atlas[r2], while the mature mineralising output (`Bglap`, highest `Col1a1`) sits in O3[r2].
- **vs [[endosteal_fibroblast_pdpn_pdgfra_col1a1_low]] / [[arteriolar_fibroblast_pdpn_pdgfra_tunica_externa]]**: fibroblasts are `Pdpn+ Pdgfra+` and (endosteal) `Col1a1-low`; Osteo-CAR is `Pdpn−` and is *not* the source of the osteoblast-sensed `Bmp`/`PTHrP`/`FGF` signals — those come from endosteal fibroblasts[r1].
- **vs [[bm_endothelial_arteriolar_sca1_ly6a]]**: arterial EC is `Pecam1+ Cdh5+ Ly6a(Sca-1)+ Pdpn−` with `Cxcl12/Kitl` **orders of magnitude below** CAR cells; the arteriolar `Cxcl12`/`Kitl` pool is stromal[r1].

## Annotation Pitfalls

- **`Alpl` is ubiquitous at the endosteum**: the paper explicitly reports that universal endosteal `Alpl` **blocks CAR-score normalization there** — so in endosteal-dissected samples `Alpl+` cannot separate Osteo-CAR from endosteal stroma/osteoblast lineage[r1]. This bites hardest exactly where the osteo-primed pole lives (the **trabecular** surface, per the CD200/CD63 localisation)[r2].
- **`Spp1`/`Ibsp` are not osteoblast-exclusive**: `Spp1`(osteopontin) and `Ibsp` are classically bone-matrix genes, yet here they mark the **osteo-primed LepR+ perivascular** substate P4; conversely the mature osteolineage marker `Bglap` sits with O3. Do not collapse P4 into the osteolineage on the strength of `Spp1`/`Ibsp`[r2].
- **Two niches, one population**: Osteo-CAR is assigned to **both** the arteriolar and the non-vascular niche. Reading it as "arteriolar only" loses the non-vascular compartment entirely; conversely the non-vascular niche contains **no other** cell type in this atlas[r1]. The lineage-sorted atlas places the osteo-primed pole at the **trabecular** surface — a third spatial framing of the same cells (trabecular ≈ endosteal, which [[bone_marrow_niche_four_compartment_spatial_map]] covers) [r2].
- **Non-vascular ≠ silent**: the non-vascular niche has **significantly lower** net cytokine/GF output (p<0.001, limma/voom + Wilcoxon) but is not devoid of cytokine transcripts[r1].
- **`Cxcl12` transcript dropout**: droplet scRNA-seq `Cxcl12` counts are shallow; identity must lean on `Alpl`/`Sp7`/`Lepr` polarity and the `CD200/CD61` surface bin[r1]. The same caveat applies to the lineage-sorted atlas, where the `Lepr+` pool is called out for `Cxcl12`/`Kitl`/`Il7` as a **compartment-level** statement rather than a per-cluster one[r2].
- **`CD63` vs `CD61`**: the two atlases use different surface panels for the same split — [r1] uses `CD200-hi CD61-hi` (shared with the Ng2+ MSC apex), [r2] uses `CD200/CD63` (low on the adipogenic pole, `Cd63`-low P1/P2). `CD63` is `Cd63`-low in the adipogenic arm, so the two panels are **not interchangeable**; record which panel was used[r1,r2].
- **Capture caveats**: osteoclasts, neurons and mature megakaryocytes were missed (size); myofibroblasts/Schwann cells were detected **only** in crushed-bone samples, and fibroblast abundance is inflated by crushing[r1]. The lineage-sorted atlas uses a **Cre-tdTomato FACS gate** (`Lepr-Cre`) rather than unbiased capture, so tdTomato-negative stroma is not represented there[r2].

## References

- [r1] Baccin, C., Al-Sabah, J., Velten, L., Helbling, P. M., Grünschläger, F., Hernández-Malmierca, P., ... & Haas, S. (2020). Combined single-cell and spatial transcriptomics reveal the molecular, cellular and spatial bone marrow niche organization. Nature Cell Biology, 22(1), 38-48. 10.1038/s41556-019-0439-6 | year: 2020 | if: 17.3 | weight: 14.3
- [r2] Tikhonova, A. N., Dolgalev, I., Hu, H., Sivaraj, K. K., Hoxha, E., Cuesta-Domínguez, Á., ... & Aifantis, I. (2019). The bone marrow microenvironment at single-cell resolution. Nature, 569(7755), 222-228. 10.1038/s41586-019-1104-8 | year: 2019 | if: 50.5 | weight: 47

## Notes

- Cell Ontology anchor used: `CL:0002506` (CXCL12-abundant reticular cell). The same CL id is used by [[adipo_car_cell_perisinusoidal_cxcl12]] because CL does not resolve the two CAR arms — the `Alpl` polarity, not the ontology id, is the operative distinction[r1].
- **CD200/CD61 warning**: the `CD200hi CD61hi` surface bin is shared with the Ng2+ MSC apex, so citing it as an Osteo-CAR-specific gate is an error[r1]. The `CD200/CD63` panel of [r2] is **not** a re-measurement of the same bin — treat the two as separate surface readouts.
- `parent: ng2_msc_bone_marrow_pseudotime_apex` follows the paper's RNA-velocity hierarchy (MSC apex → CAR cells); it is an inference, not a clonal lineage trace[r1]. [r2] independently places the `Lepr+` perivascular compartment on a **continuous adipogenic↔osteogenic pseudotime**, consistent with (but not proving) the same hierarchy[r2].
- **Cross-atlas identity mapping (inference, not stated by either paper)**: this page's `Cxcl12+ Alpl+ Sp7-hi Lepr-lo` osteo-primed state is read here as the homologue of Tikhonova's `P3 (Wif1-high)` / `P4 (Spp1-high Ibsp-high)` osteo-primed LepR+ cells. The mapping rests on a shared ontology (osteogenic pole of the BM mesenchymal continuum) rather than on a joint embedding; the two use **different genetic labelling** (unbiased whole-femur capture [r1] vs `Lepr-Cre`-tdTomato sorted [r2]), different surface panels and different delivery models (steady state [r1] vs steady state + 5-FU [r2])[r1,r2].
- Paired reading: [[car_cells_professional_cytokine_producers]], [[vascular_vs_nonvascular_niche_cytokine_output]], [[bone_marrow_niche_four_compartment_spatial_map]], [[osteoblast_sensed_signals_from_endosteal_fibroblasts]], [[lepr_msc_adipo_osteo_pseudotime_continuum_5fu_p5]], [[bone_marrow_5fu_stress_niche_response_program]].
- **Arteriolar layering (RNA-Magnet)**: the predicted arrangement captures the tunica layering — SMC attracted to arterial EC, fibroblasts attracted to SMC, Osteo-CAR attracted to the arterial/SMC axis[r1].
- **Context page for [r2]**: [[tikhonova2019_bone_marrow_microenvironment_scrna]].