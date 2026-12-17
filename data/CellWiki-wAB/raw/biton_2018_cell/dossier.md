# Biton et al. 2018 (Cell) — Dossier: T Helper Cell Cytokines Modulate Intestinal Stem Cell Renewal and Differentiation

## 1. Study Overview & Experimental System

Biton et al. (Cell 2018; DOI 10.1016/j.cell.2018.10.008) dissect how **CD4+ T helper cell cytokines** and **epithelial MHC class II (MHCII) expression** set the balance between **Lgr5+ intestinal stem cell (ISC) self-renewal** and **differentiation** in the mouse small-intestinal crypt. The central discovery is that **Lgr5+ ISCs are non-conventional antigen-presenting cells (APCs)**: they express MHCII (CD74, H2-Ab1, H2-Aa) plus non-canonical co-stimulatory ligands **Sectm1a/Sectm1b**, present processed antigen (DQ-Ova), and activate naïve OTII CD4+ T cells to IL-2 secretion and proliferation — an axis that is required for tuft-cell remodeling and worm clearance in *Heligmosomoides polygyrus* infection.

The **ISC compartment is resolved into three ordered states along a stem→differentiation pseudotime** (Haghverdi diffusion maps):

| State | Proliferation | MHCII | Position on pseudotime | Behavior |
|---|---|---|---|---|
| **ISC-I** | Low | MHCII-lo/− | Most "stem-like" (earliest) | Expands with IL-10 / Treg sufficiency and in T-cell-deficient mice (nude, TCRβ KO) |
| **ISC-II** | Proliferative | MHCII+ | Intermediate | Expanded in MHCIIΔgut and Foxp3-DTR (Treg-depleted) mice; rises in infection |
| **ISC-III** | Proliferative | MHCII+ | Most differentiated of ISC subsets | Significantly **reduced** in MHCIIΔgut; increased in Foxp3-DTR; shifts up in infection |

All three subsets are **Lgr5+ Olfm4+**, and are distributed similarly across duodenum, jejunum and ileum.

## 2. The ISC–Th/MHCII Regulatory Axis

**Tregs are the dominant IL-10 source in the lamina propria (LP)**, and IL-10 maintains the ISC niche: IL-10-treated organoids expand ISCs, shift pseudotime toward the stem-like end (ISC-I), and increase clonogenicity. In contrast, pro-inflammatory **Th1 / Th2 / Th17** programs (and their cytokines IFNγ, IL-13, IL-17A) drive **differentiation at the expense of self-renewal**:

- **↑ transit-amplifying (TA) cells**, more differentiated pseudotime;
- **Lineage-specific output** — Th1 (and IFNγ) up Paneth-specific genes; Th2 (IL-13) up tuft cells, down Paneth/goblet and clonogenicity; IL-22 (distinct from IL-10) boosts enterocyte numbers and organoid growth;
- **↑ MHCII in IECs** under Th1 co-culture (though low-dose IFNγ 0.5 U/mL alone was insufficient).

Receptors for IFNγ, IL-13, IL-4, IL-17A, IL-10rb and IL-22 are expressed on IECs/ISCs (IL-10ra low, bulk qPCR only). The proposed model: **the ISC–Th/MHCII axis titrates luminal inflammatory signals, with Tregs acting as negative feedback on differentiation to replenish the ISC pool.**

## 3. Mouse Models & Infection Phenotypes

**Genetic perturbation (homeostasis):**

- **MHCIIΔgut** (H2-Ab1^fl/fl × Villin-Cre-ERT2, 10 d Tam; 1,559 IECs): **+17.6% ISC proportion**, **+30.3% Lgr5-expressing cells** (validated by Lgr5/Olfm4 in situ); ↓crypt LP CD4+ cells; ↑ISC-II, ↓ISC-III.
- **MHCIIΔISC** (H2-Ab1^fl/fl × Lgr5-GFP-CreERT2): ablation in ISCs and progeny; ↑Lgr5-GFP+ ISCs (FACS/IFA); no OTII activation in co-culture; LP CD11c+ cells retain MHCII.
- **B6 nude** (athymic, T-cell deficient; 2,967 IECs, n=2): **+52.5% ISC fraction**; ↑TA, ↑enteroendocrine; ↓enterocyte progenitors; ISC markers over-represented (56/1,804 up-genes).
- **TCRβ KO** (9,488 IEC profiles, n=2): **+35.0% ISC pool**; ↓enterocyte progenitors; ↑goblet; ↑Lgr5 mRNA in situ.
- **Foxp3-DTR** (Treg depletion, DT 4–7 d): ↑proliferation (incl. ISCs); **aberrant IEC differentiation** — ↑enterocyte progenitors, ↑tuft, ↑goblet, ↓mature enterocytes; **↓ISC pool (66.3% decrease by clustering)**, ↓Lgr5 in situ, ↓ISC signature; ↑MHCII+ ISC-II/III, ↓MHCII− ISC-I; ↑Th cells in MLN, LP and near crypt Lgr5+ ISCs; no major gut inflammation or ↑cell death.

**Infection:**

- ***Salmonella enterica* (S. Typhimurium SL1344, 10^8 cells)** → Th1 response; ↑Paneth cells; ↑MHCII; ↓ISC-I program, ↑ISC-II/III; mild ↓pan-stem signature.
- ***Heligmosomoides polygyrus* (200 L3 larvae)** → Th2 response; ↑tuft cells; ↑MHCII; ISC shift similar to Salmonella.
- **α-MHCII blockade during *H. polygyrus*** → ↓tuft cell proportion, ↑ISC proportion (vs α-IgG control).
- **MHCIIgut−/− or MHCIIΔISC during *H. polygyrus*** → little/no tuft expansion, ↑Lgr5, **higher worm burden** (66 ± 12.46 vs 16.17 ± 5.94 worms/mouse, n=6/group, p<0.005).
- **MHCIIgut−/− post-infection** → 61.6% ↑DCs (not at baseline); among immune subsets only DCs and macrophages significantly affected; baseline ↑T-cell activation signature (further with infection).

## 4. Antigen Presentation & T-Cell Activation Readouts

- **DQ-Ova antigen processing:** ~10% of EpCAM+ cells are DQ-Ova+ (vs ~40% of DCs); DQ-Ova+ EpCAM+ cells are enriched for the stem signature. (Caveat: EpCAM+ cells used instead of Lgr5-GFP+ due to GFP/DQ-Ova fluorescence overlap.)
- **OTII co-culture:** Lgr5-GFP+ ISCs + Ova peptide + naïve OTII Th cells → **~3-fold higher IL-2** than EpCAM+GFP− IECs (DCs ~21-fold); **T-cell proliferation 65.8% (ISC) vs 89.5% (DC) vs 32.6% (EpCAM+GFP−)**. Requires MHCII (absent in MHCIIΔISC ISCs).
- **Crypt LP CD4+ T cells** sit in close proximity to Lgr5+ ISCs (intravital imaging, IFA); reduced in MHCIIΔgut crypts and after infection; villus LP CD4+ unchanged.

## 5. Assays, Cell Recovery & Notable Caveats

**Assays:** FACS-sorted EpCAM+ scRNA-seq (1,522 IECs; Seurat); organoid-condition scRNA-seq (cytokine/T-cell co-culture); CD45+ LP scRNA-seq (24,649 cells: DCs, macrophages, Th1/Th2/Th17/Tregs, ILCs; the tuft–ILC2 IL-25 axis is referenced); FACS (MHCII, Lgr5-GFP); IFA/RNA in situ (Lgr5, Olfm4, MHCII, Ki67); intravital imaging; DQ-Ova processing assay; OTII coculture; organoid clonogenicity (day-3 post-reseed, n=6/group); diffusion maps/pseudotime (Haghverdi); worm-burden counting.

**Caveats stated by the authors:** DQ-Ova assay on EpCAM+ (not Lgr5-GFP+) due to fluorophore overlap; Lgr5-GFP mosaic expression; ex vivo polarized Th cells imperfectly mimic in vivo (Th2 <20% IL-4/IL-13+); organoids do not fully diverge goblet/Paneth lineages; α-MHCII antibody cannot exclude indirect APC effects (DCs, ISC states); MHCIIΔISC crosses are mosaic, and immune profiling was not performed; in vivo MHCII presentation and indirect MHCII effects require further work.

## 6. Synthesis / Ontology-Level Takeaways

1. **A new APC identity for the gut epithelium:** MHCII+ Lgr5+ ISC (ISC-II/III) is a bona fide, functional, non-conventional APC — upending the view of epithelial MHCII as passive.
2. **Two-tier stem state model:** MHCII-lo/− ISC-I (quiescent, "deep stem") vs MHCII+ ISC-II/III (proliferative, differentiating) — a flow state that responds dynamically to Treg/IL-10 vs Th1/Th2/Th17 balance.
3. **Feedback loop:** Treg→IL-10→ISC self-renewal; Th→IFNγ/IL-13/IL-17A→differentiation; epithelial MHCII→Th activation→tuft remodeling→worm clearance — a closed ISC–Th–MHCII circuit.
4. **Therapy-relevant concept:** **Treg depletion** (anti-CTLA-4-like) produces aberrant epithelial differentiation (↑TA, ↑tuft, ↑goblet) with ISC loss, while **T-cell deficiency** expands the ISC pool — a cautionary note for checkpoint blockade in the gut.

```json entity-manifest
[
  {
    "type": "cell_identity",
    "id": "intestinal_stem_cell_lgr5",
    "action": "update",
    "title": "Intestinal Stem Cell (Lgr5+) — resolved into ISC-I (MHCII-lo quiescent stem-like), ISC-II (MHCII+ proliferative intermediate) and ISC-III (MHCII+ proliferative, most differentiated); non-conventional MHCII+ APCs",
    "cl_id": "CL:0002250",
    "parent": "epithelial_cell",
    "notes": "Biton 2018: all subsets Lgr5+ Olfm4+; ISC-I MHCII-lo/Ki67-low, expands with IL-10/Tregs and in nude/TCRb-KO; ISC-II/III MHCII+ (CD74, H2-Ab1, H2-Aa, Sectm1a/b), present DQ-Ova antigen, activate OTII Th (IL-2 ~3x EpCAM+GFP-; proliferation 65.8% vs 89.5% DC); ISC-III lost in MHCIIΔgut. Distribution equal across duodenum/jejunum/ileum."
  },
  {
    "type": "cell_identity",
    "id": "isc_mhcii_pos_proliferative_isc2_isc3",
    "action": "create",
    "title": "MHCII+ Proliferative Lgr5+ ISC State (ISC-II / ISC-III; CD74+ H2-Ab1+ H2-Aa+ Sectm1a+ Sectm1b+) — Epithelial Non-Conventional Antigen-Presenting Stem Cell",
    "cl_id": "CL:0002250",
    "parent": "intestinal_stem_cell_lgr5",
    "notes": "Biton 2018: the MHCII+ Lgr5+ ISC compartment. ISC-II intermediate on pseudotime, expanded in MHCIIΔgut and Foxp3-DTR; ISC-III most differentiated, significantly reduced in MHCIIΔgut, increased in Foxp3-DTR and in Salmonella/H. polygyrus infection. Functional APC: ~10% of EpCAM+ DQ-Ova+ (vs ~40% DC), DQ-Ova+ cells stem-signature enriched; OTII co-culture IL-2 ~3-fold EpCAM+GFP-, proliferation 65.8%; MHCII-dependent (absent in MHCIIΔISC)."
  },
  {
    "type": "cell_identity",
    "id": "isc_mhcii_neg_quiescent_isc1",
    "action": "create",
    "title": "MHCII-lo/− Quiescent Stem-Like ISC (ISC-I; Ki67-low, earliest on stem→differentiation pseudotime)",
    "cl_id": "CL:0002250",
    "parent": "intestinal_stem_cell_lgr5",
    "notes": "Biton 2018: poorly proliferative, most stem-like by Haghverdi diffusion-map pseudotime; expands in IL-10-treated organoids and T-cell-deficient mice (B6 nude +52.5% ISC fraction; TCRb KO +35.0%); reduced in Foxp3-DTR and in Salmonella/H. polygyrus infection."
  },
  {
    "type": "context",
    "id": "biton2018_th_cytokine_isc_organoid_coculture",
    "action": "create",
    "title": "Biton 2018 Mouse Small-Intestinal IEC/ISC & LP-CD45 scRNA-seq + Th-Cytokine Organoid Co-Culture System (EPCAM+ FACS sort, 1,522 IECs; LP CD45+ 24,649 cells; OTII coculture; DQ-Ova; MHCIIΔgut/MHCIIΔISC/Foxp3-DTR/nude/TCRb-KO)",
    "cl_id": null,
    "parent": null,
    "notes": "Assays: Seurat scRNA-seq on FACS-sorted EpCAM+ IECs and LP CD45+ cells; polarized Th1/Th2/Th17/Treg co-culture and recombinant IL-10/IL-22/IL-13/IL-17A/IFNγ on organoids; OTII Th co-culture IL-2 + proliferation; DQ-Ova processing; organoid clonogenicity day-3; IFA/RNA in situ Lgr5/Olfm4/MHCII/Ki67; intravital imaging."
  },
  {
    "type": "feature",
    "id": "isc_mhcii_antigen_presentation_th_activation",
    "action": "create",
    "title": "Epithelial MHCII Antigen Presentation on Lgr5+ ISCs Mediates Th-Cell Activation (MHCII-dependent OTII IL-2 ~3-fold, proliferation 65.8% vs 89.5% DC vs 32.6% EpCAM+GFP−; DQ-Ova processed antigen)",
    "cl_id": null,
    "parent": null,
    "notes": "Biton 2018: Lgr5-GFP+ ISCs co-cultured with Ova peptide + naive OTII Th cells; requires MHCII, abolished in MHCIIΔISC. Caveat: DQ-Ova assay used EpCAM+ (not Lgr5-GFP+) due to GFP/fluorophore overlap; Lgr5-GFP mosaic; ex vivo Th polarization imperfect (Th2 <20% IL-4/IL-13+)."
  },
  {
    "type": "feature",
    "id": "isc_mhcii_axis_hpolygyrus_tuft_remodeling_clearance",
    "action": "create",
    "title": "Epithelial MHCII–H. polygyrus Axis: MHCII required for helminth-driven tuft-cell expansion and worm clearance (MHCIIgut−/−/MHCIIΔISC → little/no tuft expansion, ↑Lgr5, worm burden 66±12.46 vs 16.17±5.94, p<0.005)",
    "cl_id": null,
    "parent": null,
    "notes": "Biton 2018; also α-MHCII blockade (vs α-IgG) ↓tuft proportion, ↑ISC proportion; MHCIIgut−/− post-infection: +61.6% DCs (not baseline), only DCs/macrophages affected among immune subsets. Caveat: α-MHCII antibody cannot exclude indirect APC effects."
  },
  {
    "type": "feature",
    "id": "treg_il10_isc_selfrenewal_feedback_axis",
    "action": "create",
    "title": "Treg–IL-10 ISC Self-Renewal Feedback Axis (Tregs = major LP IL-10 source; IL-10 → ISC expansion, stem-like pseudotime, ↑clonogenicity)",
    "cl_id": null,
    "parent": null,
    "notes": "Biton 2018: LP scRNA-seq identifies Tregs as the dominant IL-10 source; IL-10-treated organoids expand ISCs and ↑clonogenicity. Opposed by Th1/Th2/Th17 cytokines (IFNγ, IL-13, IL-17A) which ↓ISC pool and ↑TA/differentiated pseudotime; IL-22 separately ↑enterocytes and organoid growth."
  },
  {
    "type": "feature",
    "id": "th_cytokine_isc_differentiation_lineage_skew",
    "action": "create",
    "title": "Th Cytokine-Driven ISC Differentiation & Lineage Skewing (Th1/IFNγ → ↑Paneth genes + IEC MHCII; Th2/IL-13 → ↑tuft, ↓Paneth/goblet, ↓clonogenicity; IL-17A → ↓ISC, ↑TA)",
    "cl_id": null,
    "parent": null,
    "notes": "Biton 2018: IEC/ISC express receptors for IFNγ, IL-13, IL-4, IL-17A, IL-10rb, IL-22 (IL-10ra low, bulk qPCR only); low-dose IFNγ (0.5 U/mL) alone insufficient for IEC MHCII up-regulation. Model: ISC–Th/MHCII axis titrates luminal inflammatory signal with Treg negative feedback."
  },
  {
    "type": "feature",
    "id": "foxp3_dtr_treg_depletion_aberrant_iec_differentiation",
    "action": "create",
    "title": "Treg Depletion (Foxp3-DTR, DT 4–7 d) → ↓ISC pool (−66.3% by clustering), ↓Lgr5 in situ, ↑ISC-II/III, ↑TA/enterocyte progenitors, ↑tuft, ↑goblet, ↓mature enterocytes; no major gut inflammation",
    "cl_id": null,
    "parent": null,
    "notes": "Biton 2018: ↑proliferation incl. ISCs and Ki67+ ISCs; ↑Th cells in MLN, LP and near crypt Lgr5+ ISCs; ↑MHCII+ ISC-II/III and ↓MHCII− ISC-I."
  },
  {
    "type": "feature",
    "id": "tcell_deficiency_isc_expansion_nude_tcrb_ko",
    "action": "create",
    "title": "T-Cell Deficiency Expands the Lgr5+ ISC Pool (B6 nude +52.5% ISC fraction, n=2, 2,967 IECs; TCRβ KO +35.0% ISC pool, n=2, 9,488 IEC profiles; ISC markers 56/1,804 upregulated)",
    "cl_id": null,
    "parent": null,
    "notes": "Biton 2018: also ↑TA and ↑enteroendocrine (nude), ↑goblet and ↑Lgr5 mRNA in situ (TCRb KO), ↓enterocyte progenitors in both."
  },
  {
    "type": "feature",
    "id": "mhcii_gut_ablation_isc_expansion_model",
    "action": "create",
    "title": "Epithelial MHCII Ablation Models — MHCIIΔgut (H2-Ab1fl/fl × Villin-Cre-ERT2, 10 d Tam): +17.6% ISC proportion, +30.3% Lgr5+ cells, ↓crypt LP CD4+ T cells, ↑ISC-II/↓ISC-III; MHCIIΔISC (Lgr5-GFP-CreERT2): ↑Lgr5-GFP+ ISCs, LP CD11c+ retain MHCII",
    "cl_id": null,
    "parent": null,
    "notes": "Biton 2018: validated by Lgr5/Olfm4 in situ (MHCIIΔgut) and FACS/IFA (MHCIIΔISC); no OTII activation in MHCIIΔISC co-culture; ΔISC crosses mosaic — immune profiling not performed."
  },
  {
    "type": "feature",
    "id": "salmonella_hpolygyrus_isc_state_shift",
    "action": "create",
    "title": "Infection-Induced ISC State Shift — Salmonella (Th1) and H. polygyrus (Th2, 200 L3): ↓ISC-I program, ↑ISC-II/ISC-III, ↑MHCII, mild ↓pan-stem; Salmonella ↑Paneth, H. polygyrus ↑tuft",
    "cl_id": null,
    "parent": null,
    "notes": "Biton 2018: S. Typhimurium SL1344 (10^8 cells) vs H. polygyrus; both shift the same stem state axis; H. polygyrus + α-MHCII blockade ↓tuft proportion and ↑ISC proportion."
  },
  {
    "type": "assay",
    "id": "epithelial_dq_ova_antigen_processing_flow",
    "action": "create",
    "title": "DQ-Ova Antigen-Processing Flow Assay on EpCAM+ IECs (~10% DQ-Ova+ vs ~40% of DCs; DQ-Ova+ cells enriched for stem signature)",
    "cl_id": null,
    "parent": null,
    "notes": "Biton 2018. Caveat: performed on EpCAM+ (not Lgr5-GFP+) due to GFP/DQ-Ova fluorescence overlap."
  },
  {
    "type": "assay",
    "id": "otii_th_coculture_il2_proliferation",
    "action": "create",
    "title": "Naïve OTII Th-Cell Co-Culture with Lgr5-GFP+ ISCs (Ova peptide; IL-2 secretion and T-cell proliferation readout; MHCII-dependent)",
    "cl_id": null,
    "parent": null,
    "notes": "Biton 2018: IL-2 ~3-fold higher than EpCAM+GFP- (DCs ~21-fold); proliferation 65.8% (ISC) vs 89.5% (DC) vs 32.6% (EpCAM+GFP−); abolished in MHCIIΔISC ISCs."
  },
  {
    "type": "assay",
    "id": "organoid_cytokine_clonogenicity_assay",
    "action": "create",
    "title": "Intestinal Organoid Cytokine/T-Cell Co-Culture + Clonogenicity Assay (day-3 post-reseed, n=6/group; IL-10, IL-22, IL-13, IL-17A, IFNγ, polarized Th1/Th2/Th17/Treg)",
    "cl_id": null,
    "parent": null,
    "notes": "Biton 2018: IL-10 ↑clonogenicity and stem-like pseudotime; IL-13 ↓clonogenicity and ↑tuft; IL-22 ↑enterocyte numbers and organoid growth; caveat: organoids do not fully diverge goblet/Paneth lineages."
  },
  {
    "type": "feature",
    "id": "isc_pseudotime_isc1_isc2_isc3_diffusion_map",
    "action": "create",
    "title": "ISC Stem→Differentiation Pseudotime Axis (Haghverdi diffusion maps) ordering MHCII-lo ISC-I → MHCII+ ISC-II → MHCII+ ISC-III",
    "cl_id": null,
    "parent": null,
    "notes": "Biton 2018: pseudotime position is the axis along which IL-10/Treg (stem-like) vs Th1/Th2/Th17 cytokines (differentiated) act; integrates with IFA, FACS and in situ Lgr5/Olfm4."
  },
  {
    "type": "feature",
    "id": "isc_sectm1a_sectm1b_noncanonical_costimulation",
    "action": "create",
    "title": "Non-Canonical Co-Stimulatory Ligands on MHCII+ ISCs (Sectm1a / Sectm1b) alongside canonical MHCII machinery (CD74, H2-Ab1, H2-Aa)",
    "cl_id": null,
    "parent": null,
    "notes": "Biton 2018: present in WT mouse ISCs by FACS/IFA, absent in constitutive MHCII-KO; proposed to support epithelial Th-cell activation in the absence of classical B7 costimulation."
  }
]
```