---
id: isc_mhcii_neg_quiescent_isc1
type: cell_identity
granularity: cell_state
title: MHCII-lo/− Quiescent Stem-Like ISC (ISC-I)
aliases:
- ISC-I
- ISC1
- ISC I
- MHCII-negative ISC
- MHCII-lo ISC
- Quiescent stem-like ISC
- Stem-like ISC state
- Deep stem ISC
cl_id: CL:0002250
parent: intestinal_stem_cell_lgr5
confused_with:
- intestinal_stem_cell_lgr5
- transit_amplifying_cell
core_signature:
  rna:
    pos:
    - Lgr5
    - Olfm4
    - Ascl2
    - Axin2
    lo:
    - Cd74
    - H2-Ab1
    - H2-Aa
    neg:
    - Mki67
    - Sectm1a
    - Sectm1b
  protein:
    lo:
    - MHCII
    - Ki67
---

# MHCII-lo/− Quiescent Stem-Like ISC (ISC-I)

> The **stem-most pole** of the Lgr5+ ISC compartment: `Lgr5+ Olfm4+`, `MHCII-lo/−`, `Ki67-low`, and the **earliest** state on the stem→differentiation pseudotime axis. The "deep stem" reserve that expands when Treg/IL-10 signalling is intact or T cells are absent.

## Contexts

### Mus musculus · Small intestine (normal, crypt)
- **RNA** (`10x 3' droplet`, FACS-sorted EPCAM+ IECs, 1,522 cells, Seurat): ISC-I is one of **three** states resolving the Lgr5+ ISC compartment (`ISC-I / ISC-II / ISC-III`); all three are `+Lgr5`, `+Olfm4` and are distributed **similarly across duodenum, jejunum and ileum**[r1].
- **RNA** (`diffusion map pseudotime`, Haghverdi): **ISC-I sits at the earliest ("most stem-like") position** of the stem→differentiation ordering `ISC-I → ISC-II → ISC-III` (see [[isc_pseudotime_isc1_isc2_isc3_diffusion_map]])[r1].
- **RNA / marker polarity**: ISC-I is distinguished from ISC-II/III by being **`MHCII-lo/−`** (low `Cd74`, `H2-Ab1`, `H2-Aa`); the MHCII machinery and the non-canonical co-stimulatory ligands `Sectm1a`/`Sectm1b` are a property of [[intestinal_stem_cell_lgr5]] (see [[isc_sectm1a_sectm1b_noncanonical_costimulation]])[r1].
- **Proliferation** (`Ki67` / `Mki67` in situ + IFA): ISC-I corresponds to the **poorly proliferative** ISC state (`Ki67`-low)[r1].

### Mus musculus · Small intestine (organoid, IL-10 / Treg co-culture)
- **Composition** (`organoid scRNA-seq`): **IL-10 shifts the ISC pseudotime toward the stem-like end and expands ISCs**, i.e. increases the ISC-I-like pole, and **increases clonogenicity** (day-3 post-reseed, n = 6/group)[r1]. See [[treg_il10_isc_selfrenewal_feedback_axis]], [[organoid_cytokine_clonogenicity_assay]].
- **Niche logic**: Tregs are the **dominant IL-10 source in the lamina propria** (LP CD45+ scRNA-seq, 24,649 cells), making Treg-derived IL-10 the candidate negative-feedback signal that replenishes the ISC-I compartment[r1].

### Mus musculus · Small intestine (T-cell deficiency — B6 nude, TCRβ KO)
- **Composition** (`B6 nude`, athymic, 2,967 IECs, n = 2): **+52.5% ISC fraction**; ISC markers over-represented (**56/1,804** up-regulated genes); also ↑TA, ↑enteroendocrine, ↓enterocyte progenitors[r1].
- **Composition** (`TCRβ KO`, 9,488 IEC profiles, n = 2): **+35.0% ISC pool**, ↓enterocyte progenitors, ↑goblet, ↑`Lgr5` mRNA in situ[r1].
- Interpretation: **removing T cells expands the ISC pool**, consistent with T-cell-derived pro-differentiation cytokines being the brake on the ISC-I pole (see [[tcell_deficiency_isc_expansion_nude_tcrb_ko]])[r1].

### Mus musculus · Small intestine (Foxp3-DTR, Treg depletion, DT 4–7 d)
- **Composition**: **↓ISC pool (−66.3% by clustering)**, ↓`Lgr5` in situ, ↓ISC signature; **↑MHCII+ ISC-II/III and ↓MHCII− ISC-I** — i.e. Treg depletion **empties the ISC-I pole** and pushes the residual compartment downstream[r1]. See [[foxp3_dtr_treg_depletion_aberrant_iec_differentiation]].
- **Accompanying phenotype**: ↑proliferation (including ISCs), ↑TA/enterocyte progenitors, ↑tuft, ↑goblet, ↓mature enterocytes; **no major gut inflammation** and no ↑cell death[r1].

### Mus musculus · Small intestine (*Salmonella enterica* SL1344 / *Heligmosomoides polygyrus*, 200 L3)
- **RNA** (`T helper-polarized infection`): **both** infections **↓ the ISC-I program** and **↑ISC-II/ISC-III**, with ↑MHCII and a mild ↓pan-stem signature — i.e. the state axis moves off ISC-I in a **Th1- and Th2- convergent** manner, despite opposite lineage output (*Salmonella* ↑Paneth; *H. polygyrus* ↑tuft)[r1]. See [[salmonella_hpolygyrus_isc_state_shift]].

### Mus musculus · Small intestine (MHCIIΔgut / MHCIIΔISC)
- **Composition** (`MHCIIΔgut`, `H2-Ab1^fl/fl` × `Villin-Cre-ERT2`, 10 d Tam, 1,559 IECs): **+17.6% ISC proportion**, **+30.3% `Lgr5`-expressing cells** (Lgr5/Olfm4 in situ), **↑ISC-II, ↓ISC-III**; ↓crypt LP CD4+ T cells[r1]. See [[mhcii_gut_ablation_isc_expansion_model]].
- **Caution**: the MHCIIΔgut expansion is reported as a **state-axis redistribution** (↑ISC-II, ↓ISC-III) alongside a larger ISC pool — the paper does **not** report a separately quantified ISC-I fraction for this model, so do not read `+17.6%` as an ISC-I-specific fold change[r1].

## Distinguishing

- **vs [[intestinal_stem_cell_lgr5]]**: the split is on **MHCII polarity + proliferation + pseudotime position** — ISC-I = `MHCII-lo/− Ki67-low`, earliest; ISC-II/III = `MHCII+ (Cd74/H2-Ab1/H2-Aa) Sectm1a+ Sectm1b+`, proliferative, downstream[r1]. Do **not** use MHCII alone in a snRNA-seq context where `Cd74`/MHCII transcripts dropout; pair with the pseudotime position and `Ki67`.
- **vs [[intestinal_stem_cell_lgr5]] (pan-ISC)**: the parent gate `Lgr5+ Olfm4+ Ascl2+ Axin2+` is shared by all three ISC states; ISC-I is **not** separable from the parent on stem markers alone[r1].
- **vs [[transit_amplifying_cell]]**: TA is `Lgr5`-EGFP-**low** and MHCII-negative in most contexts; ISC-I is `Lgr5`-EGFP-**high** with the Olfm4 stem program. The MHCII-lo phenotype is therefore **not** sufficient to call TA — use reporter intensity / `Lgr5`+`Olfm4` together[r1].
- **Microenvironment contrast**: [[intestinal_paneth_cell]] (crypt-base, `Lyz1+`/`Defa+`) is the ISC-I proximal niche neighbour; Paneth and ISC-I share the crypt base but are transcriptionally opposite on `Lgr5` vs `Lyz1`/`Defa`.
- **Not equivalent to a "resting/quiescent" uniformly Ki67-negative gate**: the paper's framing is **"poorly proliferative"**, and Treg depletion *increases* proliferation including in ISCs while *shrinking* the ISC-I pole — so a proliferative marker readout cannot be inverted into ISC-I identity without the MHCII + pseudotime axes[r1].

## References

- [r1] Biton, M., Haber, A. L., Rogel, N., Burgin, G., Beyaz, S., Schnell, A., ... & Xavier, R. J. (2018). T helper cell cytokines modulate intestinal stem cell renewal and differentiation. Cell, 175(5), 1307-1320. 10.1016/j.cell.2018.10.008 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **State, not type**: this page is `granularity: cell_state` — ISC-I is a *position* on a continuous stem→differentiation axis, not a discrete lineage; the parent [[intestinal_stem_cell_lgr5]] carries the pan-ISC identity (see [[isc_pseudotime_isc1_isc2_isc3_diffusion_map]])[r1].
- **Method caveat (pseudotime)**: the ISC-I/II/III ordering comes from **Haghverdi diffusion maps** on EPCAM+ FACS-sorted IECs — a *computational* ordering with no lineage-tracing or RNA-velocity confirmation in this paper[r1].
- **Sample size limits**: the T-cell-deficiency arms are **n = 2 mice per genotype** (nude 2,967 IECs; TCRβ KO 9,488 profiles) — treat the +52.5% / +35.0% ISC expansions as provisional effect sizes[r1].
- **MHCII readout is partly indirect**: `MHCIIΔISC` (`Lgr5-GFP-CreERT2`) crosses are **mosaic**, and immune profiling was **not** performed for that model; `MHCIIΔgut` deletes MHCII in the whole epithelium, so ISC-I changes there cannot be attributed to ISC-intrinsic MHCII alone[r1].
- **Directionality caution across perturbations**: T-cell **deficiency** and **MHCII ablation** both expand the ISC pool[r1], while **Treg depletion** contracts it (−66.3%)[r1] — these are not contradictory but bracket the axis: Treg/IL-10 signalling is required to *maintain* ISC-I, whereas T cells also supply pro-differentiation cytokines.
- **Cross-state negative gates are provisional**: the paper reports ISC-I as `MHCII-lo/−` rather than strictly negative — a fraction of ISC-I may carry low MHCII signal, so `-Cd74`-style hard exclusion is inappropriate (see [[biton2018_th_cytokine_isc_organoid_coculture]] for the full assay list and caveats).
- **No human counterpart is claimed here**: Biton 2018 is mouse-only, and no human ISC-I/II/III equivalent has been established in this wiki; do not transfer the ISC-I label to human snRNA atlases (see [[intestinal_stem_cell_lgr5]] for the human continuum framing).