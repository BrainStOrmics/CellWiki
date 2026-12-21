---
id: crc_caf_mycaf_acta2_contractile_cs26
type: cell_identity
granularity: cell_state
title: CRC Myofibroblast / myCAF (cS26) — Program pS03 (ACTA2) + Smooth-Muscle Program pS01 Shared with Pericytes and SMCs
aliases: [myCAF, Myofibroblast-like CAF, Myofibroblastic CAF, ACTA2+ CAF, pS03+ CAF, cS26, CRC myofibroblast]
cl_id: CL:0000186
parent: fibroblast
confused_with: [pericyte, smooth_muscle_cell, crc_caf_mmp3_cxcl8_icaf_luminal_vessel, crc_caf_cxcl14_bmp_epithelial_lining]
core_signature:
  rna:
    pos: [ACTA2, TAGLN, MYH11]
    neg: [CXCL14, MMP3, CXCL8]
---

# CRC Myofibroblast / myCAF (cS26)

> Contractile **myofibroblastic CAF** pole of the colorectal-cancer stroma: cluster **cS26** of the 11 CAF subsets, carrying the consensus-NMF contractile program **pS03** (`ACTA2`) together with a **smooth-muscle program pS01 that is shared with pericytes and smooth-muscle cells**[r1].

## Contexts

### Homo sapiens · Colon (primary colorectal cancer, MMRd and MMRp)
- **Taxonomy** (`consensus NMF` on `10x 3'` scRNA-seq, 371,223 cells / 34 MMRd + 28 MMRp patients): the stromal compartment resolves into **11 fibroblast (CAF) subsets — 6 tumour-predominant and 5 normal**; cS26 is the **canonical myofibroblast** of the tumour-predominant set[r1]
- **Program** (`consensus NMF`, stromal `pS*`): **pS03** = contractile program anchored by `ACTA2`; **pS01** = smooth-muscle program **shared with [[pericyte]] and [[smooth_muscle_cell]]**. Expression of `pS03` covers **cS26–cS28** plus tumour pericytes, so the myofibroblast pole is defined by the **overlap of pS03 with the mural pS01 program**, not by `ACTA2` alone[r1]
- **Lineage topology** (`PAGA`): the fibroblast and endothelial compartments were analysed with PAGA to place these clusters relative to one another; the myCAF pole is the contractile end of the fibroblast manifold[r1]
- **Compartment scale**: stromal cells are a small minority of the cohort (**15,457 stromal** of 371,223 cells) — the reason **stromal cells were excluded from the patient-level co-variation analysis** and were attached to multicellular hubs post hoc[r1]
- **Border caveat**: `10x` scRNA-seq **did not sample through the invasive border**; any border-proximal claim for contractile CAFs must come from imaging[r1]
- **Internal granulation-tissue frame**: the authors interpret the inflammatory luminal-interface hub (Hub 3) as a wound-healing/granulation-tissue-like program — contractile myofibroblasts are the expected stromal constituent of such a program, but this is an interpretation, not a tested mechanism[r1]

## Distinguishing

- **vs [[pericyte]] and [[smooth_muscle_cell]]**: the **`pS01` smooth-muscle program is shared by design** — tumour pericytes and SMCs score it as well, and `pS03` is also expressed in tumour pericytes, so **no single gene in this pair separates myCAF from mural cells**. Anchor on the combination `+ACTA2/TAGLN` **with** fibroblast lineage markers (`DCN`/`LUM`/`PDGFRA`, cf. [[fibroblast]]) and `-RGS5/-MCAM(CD146)-hi/-NOTCH3` for the mural alternative[r1].
- **vs [[crc_caf_mmp3_cxcl8_icaf_luminal_vessel]]**: myCAF vs iCAF is the orthologous stromal axis — myCAF = `pS03` (`ACTA2`) + `pS01`; iCAF = `pS13` (`MMP2/MMP3/CXCL8/CXCL1`) around dilated luminal vessels. **Cluster ranges overlap at cS28** (myCAF-like cS26–cS28; iCAF-like cS28, cS29), so an atlas cluster index never settles the call — assign by program[r1].
- **vs [[crc_caf_cxcl14_bmp_epithelial_lining]]**: the telocyte-like epithelium-lining CAF is `CXCL14+` with BMP/`FRZB` WNT inhibition; it is not a contractile state and its fraction is reduced in MMRd[r1].
- **vs [[crc_caf_grem1_rspo3_niche_redistribution]]**: the `GREM1+`/`RSPO3+` niche CAF is defined by stem-cell niche factors and intratumoural stromal bands, not by any contractile program[r1].
- **Naming caution**: `cS26`, `pS03`, `pS01` are **atlas cluster/program labels**; `myCAF` here is a program-level state descriptor, not a distinct Cell Ontology entity. Note `pS01` is **not** myCAF-specific — it is by definition shared with mural cells.

## Annotation Pitfalls

- **`ACTA2` alone is not a myCAF gate** in this atlas: it is the anchor of a **shared** contractile program expressed across cS26–cS28 and tumour pericytes. Requiring `+ACTA2` without a fibroblast-vs-mural discriminator systematically pulls pericytes/SMCs into the CAF gate (and strip-artefact-prone vessel fragments along with them).
- **Smooth-muscle contamination vs true myCAF**: because `pS01` is shared with SMC/pericyte, a myofibroblast call needs the fibroblast lineage markers in addition; drop-out of `DCN`/`LUM` in droplet data makes this a genuine pitfall, not a clean boundary.
- **`MYH11` is listed among the smooth-muscle pole markers** — its presence indicates the mural-arm overlap, not a separate cell type; do not create a `MYH11+ myCAF` split from this atlas.
- **Stromal hubs are post hoc**: stromal programs were not part of the co-variation graph, so no claim in this page is a hub-derived co-variation edge. Any "myCAF ↔ hub X" statement is `inference` and should be labelled as such[r1].
- **Not a malignant program**: contractile/muscle programs here are `pS*` (stromal); `pEpi*` programs belong to malignant/ epithelial pages.
- **Reading the MMR-status axis**: the atlas reports **no MMRd-vs-MMRp split for the contractile CAF pole** comparable to the pS13 (iCAF) activity difference — do not assume an MMRd-driven myCAF expansion[r1].

## References

- [r1] Pelka, K., Hofree, M., Chen, J. H., Sarkizova, S., Pirl, J. D., Jorgji, V., Bejnood, A., Dionne, D., Ge, W. H., Xu, K., Chao, S. X., Zollinger, D. R., Lieb, D. J., Reeves, J. W., Fuhrman, C. A., Hoang, M. L., Delorey, T., Nguyen, L. T., Waldman, J., Malani, D., ... & Regev, A. (2021). Spatially organized multicellular immune hubs in human colorectal cancer. Cell, 184(18), 4734-4752. 10.1016/j.cell.2021.08.003 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **`cl_id` note**: `CL:0000186` (myofibroblast cell) is used as an ontology anchor for this **state**; `parent: fibroblast` keeps the lineage explicit (the atlas treats these subsets as fibroblast/stromal clusters, with myofibroblasts resolved *within* the fibroblast compartment rather than as a separate compartment).
- **Atlas-internal structure**: 88 cell subsets resolved across 7 major lineages, with **204 consensus-NMF programs**; stromal programs carry the `pS*` prefix and are numbered separately from myeloid (`pM*`), T/NK/ILC (`pTNI*`) and epithelial (`pEpi*`) programs[r1].
- **Evidence layers**: program definitions = `10x 3'` droplet scRNA-seq; positional statements = whole-section IF/ISH in 9 CRC specimens; MMR-status associations = scRNA-seq cohort + external bulk validation (TCGA, Jorissen, Marisa) + Lee et al. 2020 scRNA-seq[r1].
- **Cohort caveats**: 2 patients excluded post hoc for concurrent haematologic neoplasms; median follow-up ~2 years, so stromal-state survival associations are not established by this study[r1].
- **Cross-reference**: tumour pericytes and SMCs share the pS01 program with this page and are the main confusion class; see [[pericyte]], [[smooth_muscle_cell]] and the endothelial page [[crc_endothelial_ps10_tip_angiogenic_proliferating]] for the vascular side of the remodelled tumour stroma (tumour vs normal stroma: ↑ endothelial cells and pericytes, ↓ lymphatic endothelial cells)[r1].