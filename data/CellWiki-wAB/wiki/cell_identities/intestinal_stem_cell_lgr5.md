---
id: intestinal_stem_cell_lgr5
type: cell_identity
granularity: cell_type
title: Intestinal Stem Cell (Lgr5+) — resolved into ISC-I (MHCII-lo quiescent stem-like), ISC-II (MHCII+ proliferative intermediate) and ISC-III (MHCII+ proliferative, most differentiated); non-conventional MHCII+ APCs
aliases:
- Intestinal stem cell
- ISC
- Lgr5+ ISC
- Crypt base columnar cell
- CBC
- Lgr5-EGFP-high
- ISC-I
- ISC-II
- ISC-III
- Lgr5-high ISC
- MHCII+ ISC
- isc_mhcii_pos_proliferative_isc2_isc3
- MHCII+ Proliferative Lgr5+ ISC State (ISC-II / ISC-III; CD74+ H2-Ab1+ H2-Aa+ Sectm1a+ Sectm1b+) — Epithelial Non-Conventional Antigen-Presenting Stem Cell
- MHC-II+ Lgr5+ ISC
- ISC-II/ISC-III
- Epithelial non-conventional APC
- MHCII+ intestinal stem cell
- Antigen-presenting ISC
cl_id: CL:0002250
parent: epithelial_cell
confused_with:
- intestinal_enterocyte
- intestinal_paneth_cell
- transit_amplifying_cell
- isc_mhcii_neg_quiescent_isc1
- conventional_dendritic_cell
core_signature:
  rna:
    pos:
    - Lgr5
    - Olfm4
    - Ascl2
    - Axin2
    - Slc12a2
    - Cd74
    - H2-Ab1
    - H2-Aa
    - Sectm1a
    - Sectm1b
    lo:
    - Ki67
    neg:
    - Alpi
    - Fabp1
    - Lyz1
    - Defa
    - Ki67
  protein:
    pos:
    - Lgr5-EGFP (reporter)
    - MHCII
---

# Intestinal Stem Cell (Lgr5+)

> Crypt-base columnar stem cell of the small intestinal epithelium; `Lgr5`-EGFP-**high** marks stem while `Lgr5`-EGFP-**low** marks transit-amplifying progeny.
>
> **State resolution (Biton 2018 [r3])**: the `Lgr5+ Olfm4+` ISC compartment is not homogeneous — it resolves into three ordered states along a stem→differentiation pseudotime: **ISC-I** (MHCII-lo/−, Ki67-low, most stem-like) → **ISC-II** (MHCII+, proliferative intermediate) → **ISC-III** (MHCII+, proliferative, most differentiated). The MHCII+ subsets (**ISC-II/ISC-III**) act as **non-conventional antigen-presenting cells** (CD74/H2-Ab1/H2-Aa + Sectm1a/Sectm1b). See [[isc_mhcii_neg_quiescent_isc1]] and [[intestinal_stem_cell_lgr5]].

## Contexts

### Mus musculus · Small intestine (normal)
- **RNA** (`10x 3' droplet`): Pan-ISC marker `+Lgr5`; stem–progenitor–immature–mature enterocyte pseudolineage resolved on diffusion map DC-1/DC-3[r1].
- **Protein** (`Lgr5-EGFP-IRES-CreERT2` reporter, FACS): **GFP-high = stem**, **GFP-low = transit-amplifying**; reporter line used for ISC identification and sorting[r1].
- **RNA** (`SMART-Seq2`, CD24a⁺ full-length): stem/progenitor clusters reproduced independently of droplet chemistry[r1].

### Mus musculus · Small intestine (regional — duodenum / jejunum / ileum)
- **RNA** (`10x 3' droplet`, diffusion map, 8,988 cells): ISCs separate by **region of origin** — proximal ISC marker `+Gkn3`, distal ISC marker `+Bex1` (Extended Data 4f)[r1].
- **Inference caution**: regional ISC markers are **foreshadowing** their regional enterocyte fate, based on diffusion-map separation only — **not** lineage-traced (see [[intestinal_enterocyte]])[r1].

### Mus musculus · Small intestine (*Salmonella enterica* SL1344, 48 h)
- **Composition** (`Wald test on per-mouse frequencies`): stem cells **collapse 20.7% → 6.4%** of IECs (FDR < 1e-10), with stress modules induced in the remaining stem cells (see [[salmonella_pan_epithelial_reg_antimicrobial_induction]])[r1].

### Mus musculus · Small intestine (*Heligmosomoides polygyrus*, day 10)
- **RNA**: stem-cell stress module induced at day 10, accompanying secretory expansion[r1].

### Mus musculus · Small intestine (normal, steady state)
- **RNA** (`10x 3' droplet`, FACS-sorted EPCAM+ IECs, 1,522 cells, Seurat): the `Lgr5+ Olfm4+` ISC compartment resolves into **three ordered states** along a Haghverdi diffusion-map pseudotime — **ISC-I** (`lo:MHCII`, `lo:Ki67`, earliest / most stem-like), **ISC-II** (`+MHCII`, proliferative, intermediate), **ISC-III** (`+MHCII`, proliferative, most differentiated)[r3]. All three subsets retain `+Lgr5`, `+Olfm4`[r3].
- **RNA** (`MHCII machinery + non-canonical co-stimulation`): ISC-II/ISC-III carry `+Cd74`, `+H2-Ab1`, `+H2-Aa` (classical MHCII) together with the non-canonical co-stimulatory ligands `+Sectm1a`, `+Sectm1b` — the latter confirmed at protein level by FACS/IFA and absent in constitutive MHCII-KO mice (see [[isc_sectm1a_sectm1b_noncanonical_costimulation]])[r3].
- **Regional distribution** (`per-subset frequencies`): ISC-I, ISC-II and ISC-III are distributed **equally across duodenum, jejunum and ileum** — the three-state axis is not a regional artifact (contrast the region-of-origin split above, [r1])[r3].
- **Pseudotime** (`Haghverdi diffusion maps`): ordering is MHCII-lo ISC-I → MHCII+ ISC-II → MHCII+ ISC-III, spanning the stem→differentiation axis (see [[isc_pseudotime_isc1_isc2_isc3_diffusion_map]])[r3].
- **Protein** (`Lgr5-EGFP (reporter)` FACS, `IFA`): all three subsets are Lgr5-EGFP-high; MHCII protein is detectable on the ISC-II/ISC-III fraction and low/absent on ISC-I[r3].
- **Spatial / proximity** (`intravital imaging`, `IFA`): crypt lamina-propria **CD4+ T cells sit in close proximity to Lgr5+ ISCs**[r3].

### Mus musculus · Small intestine (organoid, Th-cytokine / T-cell co-culture)
- **RNA** (`10x 3' droplet`, organoid-condition scRNA-seq): **IL-10** expands the ISC pool, shifts pseudotime toward the **stem-like end (ISC-I)**, and increases clonogenicity; pro-inflammatory **IFNγ (Th1)**, **IL-13 (Th2)** and **IL-17A (Th17)** push cells toward **differentiation** — ↑ transit-amplifying cells and a more differentiated pseudotime position (see [[treg_il10_isc_selfrenewal_feedback_axis]], [[th_cytokine_isc_differentiation_lineage_skew]])[r3].
- **Lineage skew**: Th1/IFNγ → ↑Paneth genes and ↑IEC MHCII; Th2/IL-13 → ↑tuft cells, ↓Paneth/goblet, ↓clonogenicity; IL-22 (distinct from IL-10) → ↑enterocytes and organoid growth[r3].
- **Assay caveat**: ex vivo polarized Th cells imperfectly mimic in vivo T-cell states (Th2 <20% IL-4/IL-13+), and organoids do not fully diverge goblet/Paneth lineages (see [[organoid_cytokine_clonogenicity_assay]])[r3].

### Mus musculus · Small intestine (T-cell deficiency — B6 nude, TCRβ KO)
- **Composition** (`scRNA-seq`, EPCAM+ IECs): T-cell deficiency **expands the Lgr5+ ISC pool** — **B6 nude +52.5%** ISC fraction (n=2 mice, 2,967 IECs) and **TCRβ KO +35.0%** ISC pool (n=2, 9,488 IEC profiles); ISC markers over-represented (**56 of 1,804 upregulated genes**), ↓ enterocyte progenitors, ↑ TA and ↑ enteroendocrine (nude), ↑ goblet and ↑ `Lgr5` mRNA in situ (TCRβ KO)[r3].
- **Interpretation**: the expansion is driven by the **MHCII-lo/− ISC-I** state (see [[tcell_deficiency_isc_expansion_nude_tcrb_ko]], [[isc_mhcii_neg_quiescent_isc1]])[r3].

### Mus musculus · Small intestine (epithelial MHCII ablation)
- **MHCIIΔgut** (`H2-Ab1^fl/fl` × `Villin-Cre-ERT2`, 10 d Tam; 1,559 IECs): **+17.6% ISC proportion**, **+30.3% `Lgr5`-expressing cells** (validated by `Lgr5`/`Olfm4` in situ), ↓ crypt LP CD4+ T cells; **↑ ISC-II, ↓ ISC-III**[r3].
- **MHCIIΔISC** (`H2-Ab1^fl/fl` × `Lgr5-GFP-CreERT2`, mosaic): ↑ Lgr5-GFP+ ISCs by FACS/IFA; lamina-propria CD11c+ cells retain MHCII (see [[mhcii_gut_ablation_isc_expansion_model]])[r3].

### Mus musculus · Small intestine (Treg depletion — Foxp3-DTR, DT 4–7 d)
- **Composition**: **↓ ISC pool (−66.3% by clustering)**, ↓ `Lgr5` in situ, ↓ ISC signature; **↑ MHCII+ ISC-II/ISC-III, ↓ MHCII− ISC-I**; ↑ proliferation including Ki67+ ISCs; ↑ Th cells in MLN, LP and near crypt Lgr5+ ISCs; no major gut inflammation; aberrant IEC differentiation (↑ enterocyte progenitors, ↑ tuft, ↑ goblet, ↓ mature enterocytes) (see [[foxp3_dtr_treg_depletion_aberrant_iec_differentiation]])[r3].

### Mus musculus · Small intestine (infection — *Salmonella* SL1344 and *H. polygyrus*, 200 L3)
- **RNA**: both infections shift the same ISC state axis — **↓ ISC-I program, ↑ ISC-II/ISC-III, ↑ MHCII**, with a **mild ↓ pan-stem signature**; *Salmonella* (Th1) additionally ↑Paneth cells, *H. polygyrus* (Th2) additionally ↑tuft cells (see [[salmonella_hpolygyrus_isc_state_shift]])[r3].
- **Ancillary readout**: `α-MHCII` blockade during *H. polygyrus* → ↓tuft-cell proportion, **↑ ISC proportion** vs α-IgG control; `MHCIIgut−/−` / `MHCIIΔISC` → little/no tuft expansion, ↑ `Lgr5`, higher worm burden (see [[isc_mhcii_axis_hpolygyrus_tuft_remodeling_clearance]])[r3].

### Homo sapiens · Small intestine and Colon (normal, 8-region atlas)
- **Taxonomy** (`10x Multiome snRNA + snATAC`): the crypt-base stem cell sits at the **top of the absorptive continuum** — stem > TA2 > TA1 > immature enterocyte > enterocyte — with **arbitrary boundaries** along a continuous trajectory rather than discrete clusters[r2]. See [[hickey2023_human_intestine_singlecell_atlas]].
- **RNA** (`snRNA-seq`, early/early-stem genes): `+RGMB`, `+SOX9`, `+SMOC2`, `+LGR5` mark the earliest stem state; `LGR5` is retained from [r1] and is now confirmed in human small intestine **and** colon[r2].
- **Chromatin + RNA** (`paired snATAC + snRNA`, 61 TFs with expression–motif r > 0.5): stem-cell master regulator `ASCL2`, together with `NFIX`, `NFIC`, `HNF1B` and `SOX9`; 48/61 TFs were reproduced in an independent snRNA + snATAC cohort by CCA[r2].
- **Chromatin** (`snATAC` TF deviation, colon vs small bowel): **FOX-motif accessibility is elevated in colon stem cells** relative to small-bowel stem cells — nominated as a candidate driver of the higher colon goblet-cell frequency (see [[intestinal_goblet_cell]]); this is a **motif-level association**, not an experimentally validated mechanism[r2].
- **Niche** (`L–R prediction`): crypt-niche fibroblasts supply the RSPO3 → `LGR5` input on this cell type (see [[colon_fibroblast_rspo3_isc_niche_wnt2b]]); Hickey 2023 annotates the homologous human crypt fibroblast as `RSPO3`-high + `GREM1`-high (WNT agonist + BMP antagonist)[r2].
- **Spatial** (`CODEX` community zonation): the crypt base is occupied by the **Adaptive-Immune-Enriched community** (ileum > colon), the top layer of the lumen-ward zonation hierarchy (see [[hickey2023_intestine_community_zonation_hierarchy]])[r2].
- **Absorptive trajectory** (`per-region pseudotime`): 67 TFs vary along the absorptive trajectory; **late-differentiation** accessible peaks are enriched for `HNF4` and `JUN`/`FOS` motifs, i.e. stem-state TF programs are extinguished along the same axis[r2].

<!-- merged from isc_mhcii_pos_proliferative_isc2_isc3 -->
### Mus musculus · Small intestine (normal, steady state)
- **RNA** (`10x 3' droplet`, FACS-sorted EPCAM+ IECs, 1,522 cells, Seurat): `+Lgr5`, `+Olfm4`, `+Cd74`, `+H2-Ab1`, `+H2-Aa`, `+Sectm1a`, `+Sectm1b`; proliferative (Ki67+ by IFA) — this is the state pair that separates from `lo:MHCII` ISC-I on a Haghverdi diffusion map[r3]. See [[intestinal_stem_cell_lgr5]].
- **Pseudotime** (`Haghverdi diffusion maps`): **ISC-II = intermediate**, **ISC-III = most differentiated** of the three ISC states; ordering ISC-I (MHCII-lo) → ISC-II → ISC-III (see [[isc_pseudotime_isc1_isc2_isc3_diffusion_map]])[r3].
- **Regional distribution**: ISC-II and ISC-III are distributed **equally across duodenum, jejunum and ileum** — this state axis is orthogonal to the region-of-origin axis (`Gkn3`/`Bex1`)[r3].
- **Protein** (`FACS`): MHCII surface protein detected on **Lgr5-EGFP (reporter)**-high ISCs; absent in constitutive MHCII-KO[r3].
- **Non-canonical co-stimulation** (`FACS`/`IFA`): `Sectm1a`/`Sectm1b` protein present on WT ISCs and absent in MHCII-KO mice — proposed to substitute for classical B7 costimulation (see [[isc_sectm1a_sectm1b_noncanonical_costimulation]])[r3].
- **Spatial / proximity** (`intravital imaging`, `IFA`): crypt lamina-propria CD4+ T cells sit in close proximity to Lgr5+ ISCs[r3].

### Mus musculus · Small intestine (organoid, antigen-presentation readouts)
- **Antigen processing** (`DQ-Ova flow`, EpCAM+ IECs): ~10% of EpCAM+ IECs are **DQ-Ova+** vs ~40% of DCs, and the DQ-Ova+ IECs are **enriched for the stem signature** — i.e. antigen processing concentrates in the stem-state fraction (see [[epithelial_dq_ova_antigen_processing_flow]])[r3].
- **Functional APC** (`OTII co-culture`, Lgr5-GFP+ ISCs + Ova peptide + naïve OTII Th cells): **IL-2 ~3-fold higher** than EpCAM+GFP− IECs (DCs ~21-fold); **T-cell proliferation 65.8% (ISC) vs 89.5% (DC) vs 32.6% (EpCAM+GFP−)**; response is **MHCII-dependent** and absent in `MHCIIΔISC` ISCs (see [[otii_th_coculture_il2_proliferation]], [[isc_mhcii_antigen_presentation_th_activation]])[r3].

### Mus musculus · Small intestine (epithelial MHCII ablation)
- **MHCIIΔgut** (`H2-Ab1^fl/fl` × `Villin-Cre-ERT2`, 10 d Tam; 1,559 IECs): **↑ ISC-II but ↓ ISC-III** — i.e. MHCII loss does **not** delete the MHCII+ half of the compartment; it re-balances the axis and simultaneously expands the overall ISC pool (+17.6% ISC proportion, +30.3% `Lgr5+` cells)[r3]. See [[mhcii_gut_ablation_isc_expansion_model]].
- **MHCIIΔISC** (`H2-Ab1^fl/fl` × `Lgr5-GFP-CreERT2`, mosaic): ↑ Lgr5-GFP+ ISCs; no OTII activation in co-culture; lamina-propria CD11c+ cells retain MHCII (so the ablation is epithelial-restricted)[r3].

### Mus musculus · Small intestine (Treg depletion — Foxp3-DTR, DT 4–7 d)
- **RNA**: **↑ MHCII+ ISC-II/ISC-III** and **↓ MHCII-lo ISC-I**, against an overall **−66.3% ISC-pool decrease** and ↑ proliferation including Ki67+ ISCs; ↑ Th cells in MLN, LP and near crypt Lgr5+ ISCs; no major gut inflammation (see [[foxp3_dtr_treg_depletion_aberrant_iec_differentiation]])[r3].

### Mus musculus · Small intestine (infection — *Salmonella* SL1344, *H. polygyrus*)
- **RNA**: both infections **↑ ISC-II/ISC-III** and ↑ MHCII, with **↓ ISC-I program** and a mild ↓ pan-stem signature; the shift is along the same state axis in a Th1 (*Salmonella*) and a Th2 (*H. polygyrus*) context (see [[salmonella_hpolygyrus_isc_state_shift]])[r3].
- **Functional consequence** (`H. polygyrus` + `MHCIIgut−/−` or `MHCIIΔISC`): little/no tuft-cell expansion, ↑ `Lgr5`, and **higher worm burden** (66 ± 12.46 vs 16.17 ± 5.94 worms/mouse, n=6/group, p<0.005) — epithelial MHCII on this compartment is required for helminth-driven tuft remodeling and clearance (see [[isc_mhcii_axis_hpolygyrus_tuft_remodeling_clearance]])[r3].

### Mus musculus · Small intestine (T-cell deficiency — B6 nude, TCRβ KO)
- **Composition** (opposite direction to the above): T-cell-deficient mice **expand** the ISC pool but skew it toward the **MHCII-lo/− ISC-I** state — B6 nude +52.5% ISC fraction (2,967 IECs, n=2), TCRβ KO +35.0% ISC pool (9,488 IEC profiles, n=2) (see [[tcell_deficiency_isc_expansion_nude_tcrb_ko]])[r3].

## Distinguishing

- **vs [[intestinal_enterocyte]]**: continuous pseudolineage shared; ISC are `Lgr5`-hi, `Ascl2+`, `Olfm4+`, `Axin2+`, `Slc12a2+` and lack `Alpi`/`Fabp1`/`Krt20`[r1].
- **vs transit-amplifying**: same markers, discriminated by **Lgr5-EGFP reporter intensity** (GFP-high stem vs GFP-low TA) rather than by transcriptome alone[r1].
- **vs [[intestinal_paneth_cell]]**: Paneth cells are also crypt-base and `Lyz1+`/`Defa+`; ISC are `-Lyz1`, `-Defa`, and are recovered poorly in large-cell-enriched sorts.
- **vs transit-amplifying (human atlas framing)** [r2]: the human atlas treats stem → TA2 → TA1 → immature enterocyte → enterocyte as a **single absorptive continuum with arbitrary cut-points**[r2]; the mouse reporter-based GFP-high/GFP-low split[r1] has no direct human equivalent, so human "stem" versus "TA" labels are **threshold-dependent** and should not be compared across papers as fixed populations.
- **Stem TF gate** [r2]: human `ASCL2` + `SOX9` + `SMOC2` + `LGR5` with motif support for `ASCL2`/`NFIX`/`NFIC`/`HNF1B`/`SOX9` is the recommended cross-species-consistent gate; `LGR5` alone is insufficient in snRNA-seq because of dropout in nuclear data.
- **Colon vs small-bowel stem cells are not equivalent** [r2]: FOX-motif accessibility differs systematically between regions, so a single pan-intestinal stem signature will under-represent the colonic regulatory state.
- **vs [[isc_mhcii_neg_quiescent_isc1]] (ISC-I)** [r3]: same `Lgr5+ Olfm4+` core; ISC-I is `lo:MHCII`, `lo:Ki67`, and sits at the **earliest** position of the stem→differentiation pseudotime; it is the state that expands with IL-10/Treg sufficiency and in T-cell-deficient (nude / TCRβ KO) mice.
- **vs [[intestinal_stem_cell_lgr5]] (ISC-II / ISC-III)** [r3]: `+Cd74`, `+H2-Ab1`, `+H2-Aa`, `+Sectm1a`, `+Sectm1b`, proliferative, and the only ISC states that present processed antigen (DQ-Ova) and activate naïve OTII CD4+ T cells. **MHCII is the discriminator** — `Lgr5` alone cannot separate the three states[r3].
- **ISC-II vs ISC-III** [r3]: both MHCII+ and proliferative; separated by **pseudotime position** (ISC-II intermediate, ISC-III most differentiated) and by **opposite behaviour in MHCIIΔgut** (↑ ISC-II vs ↓ ISC-III). There is no single-gene gate reported — do not treat them as transcriptionally interchangeable labels[r3].
- **ISC states are NOT a regional axis** [r3]: unlike the region-of-origin split (`Gkn3` proximal / `Bex1` distal) recorded from [r1], the ISC-I/II/III axis is distributed **equally across duodenum, jejunum and ileum**[r3]. Keep the two axes separate — they are orthogonal and neither subsumes the other.
- **Epithelial MHCII+ ISC vs conventional APC (DC)** [r3]: do not annotate a `Cd74+ H2-Ab1+ H2-Aa+` epithelial cluster as a DC/macrophage — Lgr5+ ISCs are **non-conventional APCs** of epithelial origin (`EPCAM+`, `CD45−`). Their potency is lower: OTII proliferation 65.8% (ISC) vs 89.5% (DC) vs 32.6% (EpCAM+GFP−), and IL-2 ~3-fold over EpCAM+GFP− vs ~21-fold for DCs[r3].

<!-- merged from isc_mhcii_pos_proliferative_isc2_isc3 -->
- **vs [[isc_mhcii_neg_quiescent_isc1]] (ISC-I)**: the ONLY clean discriminator is **MHCII** — ISC-II/III are `+Cd74/+H2-Ab1/+H2-Aa` and proliferative (Ki67+), ISC-I is `lo:MHCII`/`lo:Ki67` and earliest on pseudotime. Both are `Lgr5+ Olfm4+`, so `Lgr5`/`Olfm4` cannot be used to separate them[r3]. Negative gate relative to ISC-I: `-Lyz1`, `-Defa`, `-Alpi`, `-Fabp1` exclude Paneth and mature enterocyte identity (see [[intestinal_paneth_cell]], [[intestinal_enterocyte]])[r3].
- **vs [[intestinal_stem_cell_lgr5]] (pan-ISC)**: this page is a **state** within the pan-ISC identity, not a sibling type. All ISC-II/III cells are Lgr5+ ISCs; the reverse is not true (ISC-I is Lgr5+ but MHCII-lo)[r3].
- **vs [[transit_amplifying_cell]]**: TA cells are MHCII-negative and Lgr5-EGFP-**low**; ISC-II/III are MHCII-positive and Lgr5-EGFP-**high**. Do not annotate a `Cd74+ H2-Ab1+` proliferative epithelial cluster as TA[r3].
- **vs conventional DC / macrophage (false-APC pitfall)**: ISC-II/III are **`EPCAM+ CD45−` epithelial** cells. A `Cd74+ H2-Ab1+ H2-Aa+` cluster in an EPCAM+-sorted IEC dataset is **not** a contaminating DC — but equally, a `Cd74+` cluster in a **CD45+** LP dataset must not be called an ISC. Gate on `EPCAM`/`CD45` before reading MHCII as either signal[r3].
- **ISC-II vs ISC-III are not interchangeable** [r3]: both MHCII+ and proliferative, but **oppositely affected by MHCIIΔgut** (↑ ISC-II / ↓ ISC-III) and at different pseudotime positions. No single-gene gate was reported; treat the split as pseudotime-threshold-dependent and state the threshold or state the parent label `ISC-II/ISC-III`.
- **Potency is lower than a DC** [r3]: OTII proliferation 65.8% vs 89.5% (DC); IL-2 ~3-fold over EpCAM+GFP− vs ~21-fold for DCs. Do not describe this compartment as "DC-equivalent" antigen presentation.
- **MHCII+ ISC ≠ all epithelial MHCII**: villus enterocytes also express MHCII (and ↑ it under Th1/IFNγ). This page is restricted to the **Lgr5+ stem state**; do not extend the APC label to bulk IECs[r3].

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Hervieu, A., Denefel, K., Avraham-Davidi, I., ... & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46
- [r2] Hickey, J. W., Becker, W. R., Nevins, S. A., Ginsburg, A., Newman, J. E., Greene, C. S., ... & Neumann, E. K. (2023). Organization of the human intestine at single-cell resolution. Nature, 619(7970), 572-584. 10.1038/s41586-023-05915-x | year: 2023 | if: 50.5 | weight: 49
- [r3] Biton, M., Haber, A. L., Rogel, N., Burgin, G., Beyaz, S., Schnell, A., ... & Regev, A. (2018). T helper cell cytokines modulate intestinal stem cell renewal and differentiation. Cell, 175(5), 1307-1320.e22. 10.1016/j.cell.2018.10.008 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **Reporter caveat**: stem vs TA split depends on the `Lgr5-EGFP-IRES-CreERT2` allele; reporter intensity is a proxy, not a lineage trace, and GFP-low TA cells are downstream of GFP-high stem[r1].
- Regional ISC identity is **inferred** from diffusion-map separation (Extended Data 4f); without fate mapping, do not treat `Gkn3`/`Bex1` as proven lineage determinants.
- **Detection power**: a negative-binomial sampling model shows all cell types >0.75% prevalence are detectable at 99% confidence; rare states below this threshold require enrichment ([[negative_binomial_sampling_power_model_iec]]).
- Crypt-enriched dissociation (used here) actually **favors** stem/TA recovery while depleting mature enterocytes ([[intestinal_large_cell_enriched_epithelial_sort]]).
- **Cross-species marker extension** [r2]: the human atlas adds `SOX9`, `SMOC2`, `RGMB` as **early stem-state genes** while keeping `LGR5`; `LGR5` is *not* usable as a standalone human snRNA gate (nuclear dropout), so prefer the `SOX9`/`SMOC2` + `ASCL2` combination when the readout is snRNA-seq.
- **TF evidence tier** [r2]: `ASCL2` (master), `NFIX`, `NFIC`, `HNF1B`, `SOX9` come from an **expression–motif correlation screen (r > 0.5)** with 48/61 TFs reproduced in an independent cohort by CCA — this is **regulatory inference**, not perturbation/footprinting-validated causality (contrast the goblet `ATOH1` footprint, which was directly footprint-confirmed in the same study).
- **FOX-motif finding is a hypothesis, not a mechanism** [r2]: elevated FOX-motif accessibility in colon stem cells is offered as a *candidate driver* of higher colonic goblet frequency; no knockout/perturbation test was performed.
- **Stem/TA boundary caveat** [r2]: the human absorptive continuum boundaries are explicitly described as **arbitrary**, so stem-cell proportion differences across papers/regions may reflect cut-point choice rather than biology.
- **Regional ISC separation (mouse, [r1]) vs human atlas [r2]**: [r1] inferred region-of-origin ISC states from diffusion maps; the human study instead emphasizes regional **regulatory-program** differences (FOX-motif accessibility) and region-specific differentiation genes. These are complementary but not equivalent claims — do not merge them.
- **QC/protocol context** [r2]: snRNA was processed with DecontX ambient correction and DoubletFinder; a **3× median droplet-count rule** was applied to limit ambient RNA, and multi-lineage doublet clusters were re-clustered and removed. Stem-cell calls in this atlas are therefore subject to those filters.
- **Three-state ISC resolution** [r3]: **all** three Biton 2018 subsets are `Lgr5+ Olfm4+` — the ISC-I/II/III split is a **state axis, not a lineage split**. `ISC-I` (MHCII-lo, Ki67-low, earliest on pseudotime), `ISC-II` (MHCII+, proliferative, intermediate), `ISC-III` (MHCII+, proliferative, most differentiated). The single discriminator across the axis is **MHCII** (plus pseudotime position)[r3].
- **ISC-II/ISC-III are non-conventional APCs** [r3]: `CD74+ H2-Ab1+ H2-Aa+ Sectm1a+ Sectm1b+`; present processed antigen (DQ-Ova) and activate naïve OTII CD4+ T cells in an **MHCII-dependent** manner (abolished in `MHCIIΔISC` ISCs). ~10% of EpCAM+ IECs are DQ-Ova+ (vs ~40% of DCs) and the DQ-Ova+ IECs are **enriched for the stem signature** — see [[isc_mhcii_antigen_presentation_th_activation]], [[epithelial_dq_ova_antigen_processing_flow]], [[otii_th_coculture_il2_proliferation]][r3].
- **Direction of the MHCII perturbation** [r3]: ablating epithelial MHCII **expands** the ISC pool (MHCIIΔgut: +17.6% ISC proportion, +30.3% `Lgr5+` cells), and the expansion is accompanied by **↑ ISC-II / ↓ ISC-III** — i.e. MHCII loss does not simply delete the MHCII+ states; it re-balances the axis. Do not read "↓ ISC-III" as "↓ ISC"[r3].
- **Treg/IL-10 vs Th-cytokine polarity** [r3]: **Tregs are the dominant IL-10 source in the lamina propria**; IL-10 → ISC expansion, stem-like pseudotime, ↑ clonogenicity. Conversely Th1/Th2/Th17 cytokines (IFNγ, IL-13, IL-17A) → differentiation at the expense of self-renewal (↑ TA). The proposed model is a closed **ISC–Th–MHCII circuit** with Tregs as negative feedback on differentiation[r3].
- **Treg depletion vs T-cell deficiency go in OPPOSITE directions** [r3]: `Foxp3-DTR` (Treg depletion, DT 4–7 d) **reduces** the ISC pool (−66.3% by clustering; ↓ `Lgr5` in situ) with ↑ ISC-II/ISC-III, whereas complete **T-cell deficiency** (B6 nude +52.5%, TCRβ KO +35.0%) **expands** it (ISC-I–skewed). Do not treat "fewer T cells" as a single axis — the Treg:Th balance, not T-cell number alone, sets the sign[r3].
- **DQ-Ova assay caveat** [r3]: the antigen-processing assay was run on **EpCAM+ IECs, not Lgr5-GFP+ ISCs**, because GFP and DQ-Ova fluorescence overlap; the "stem-signature enrichment" of DQ-Ova+ cells is therefore an **inference from scRNA-seq signature scoring**, not a direct Lgr5-GFP/DQ-Ova double-positive measurement[r3].
- **Reporter mosaic caveat** [r3]: `Lgr5-GFP` expression is **mosaic** in vivo (repeated by the authors), and `MHCIIΔISC` (Lgr5-GFP-CreERT2) crosses are mosaic — ISC fractions from FACS/IFA therefore carry an under-counting bias[r3].
- **Chimeric / indirect-effect caveat** [r3]: `MHCIIΔgut` ablates MHCII in all IECs, so shifts in the ISC axis cannot be attributed to ISC-autonomous MHCII alone; and `α-MHCII` antibody blockade cannot exclude indirect effects via DCs or other ISC states. In vivo MHCII presentation and indirect MHCII effects require further work (author-stated)[r3].
- **Cross-species caution** [r2,r3]: the ISC-I/II/III three-state axis and `Sectm1a`/`Sectm1b` co-stimulation are defined in **mouse small intestine**; no human equivalent has been reported, so do not port `CD74`/`H2-Ab1`/`H2-Aa` as a human ISC subtype gate. Equally, the human atlas ([[hickey2023_human_intestine_singlecell_atlas]]) frames stem→TA as a continuum with arbitrary cut-points[r2] — a different granularity from [r3]'s discrete three-state resolution, and the two are not directly comparable.
- **Keep the axes separate** [r1,r2,r3]: (a) region-of-origin ISC state (`Gkn3` proximal / `Bex1` distal, [r1]); (b) human regional **regulatory-program** differences (FOX-motif accessibility, [r2]); (c) mouse ISC-I/II/III **state** axis on pseudotime ([r3]); (d) Lgr5-EGFP reporter intensity stem-vs-TA ([r1]). Four distinct axes — none should be used as evidence for another.

<!-- merged from isc_mhcii_pos_proliferative_isc2_isc3 -->
- **Naming provenance**: `ISC-II` and `ISC-III` are Biton 2018 cluster labels; the pair is kept on one page because the paper reports no single-gene gate separating them — only pseudotime position and opposite behaviour in `MHCIIΔgut`. Split into `granularity: cell_state` sub-pages only if a later study provides a stable discriminator.
- **`granularity: cell_state`** with `parent: intestinal_stem_cell_lgr5` — this is a state of the Lgr5+ ISC, not an independent lineage. `cl_id` `CL:0002250` is borrowed from the parent as an ontology placeholder and does **not** imply a distinct CL term for the MHCII+ state.
- **DQ-Ova caveat** [r3]: performed on EpCAM+ IECs (not Lgr5-GFP+ ISCs) because GFP and DQ-Ova fluorescence overlap; the stem-signature enrichment of DQ-Ova+ cells is a **signature-scoring inference**, not a double-positive measurement.
- **Mosaicism** [r3]: `Lgr5-GFP` is mosaic in vivo and the `MHCIIΔISC` cross is mosaic; the authors did not perform immune profiling on the ΔISC cross.
- **Co-culture caveat** [r3]: ex vivo polarized Th cells imperfectly mimic in vivo states (Th2 <20% IL-4/IL-13+); organoids do not fully diverge goblet/Paneth lineages.
- **Antibody-blockade caveat** [r3]: `α-MHCII` blockade cannot exclude indirect effects via DCs or other ISC states.
- **Mouse-only** [r3]: the MHCII+ ISC state and `Sectm1a`/`Sectm1b` co-stimulation are described in mouse small intestine; no human counterpart has been reported. Do not port `CD74`/`H2-Ab1`/`H2-Aa` as a human ISC subtype gate, and do not equate this state with the human absorptive-continuum framing of [[intestinal_stem_cell_lgr5]].
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `isc_mhcii_pos_proliferative_isc2_isc3` (`MHCII+ Proliferative Lgr5+ ISC State (ISC-II / ISC-III; CD74+ H2-Ab1+ H2-Aa+ Sectm1a+ Sectm1b+) — Epithelial Non-Conventional Antigen-Presenting Stem Cell`) into `intestinal_stem_cell_lgr5` with lossless `[rN]` preservation.
