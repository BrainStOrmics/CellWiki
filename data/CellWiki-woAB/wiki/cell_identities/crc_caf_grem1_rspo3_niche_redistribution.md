---
id: crc_caf_grem1_rspo3_niche_redistribution
type: cell_identity
granularity: cell_state
title: GREM1+ RSPO3+ Niche CAF — Tumor-Redistributed Stem-Cell Niche Fibroblast (Stromal Bands Extending into Tumor Body)
aliases: [GREM1+ RSPO3+ CAF, GREM1+ fibroblast, RSPO3+ CAF, Niche CAF, Crypt-niche CAF, GREM1+/MMP3+ CAF (Pelka cS cluster set)]
cl_id: CL:0000057
parent: colon_fibroblast_rspo3_isc_niche_wnt2b
confused_with: [crc_caf_cxcl14_bmp_epithelial_lining, crc_caf_mmp3_cxcl8_icaf_luminal_vessel, crc_caf_mycaf_acta2_contractile_cs26]
core_signature:
  rna:
    pos: [GREM1, RSPO3, MMP3]
    neg: [CXCL14, ACTA2]
---

# GREM1+ RSPO3+ Niche CAF — Tumor-Redistributed Stem-Cell Niche Fibroblast

> Colorectal-cancer CAF state carrying the **dual crypt-niche signal** (`RSPO3` WNT agonist + `GREM1` BMP antagonist) that, in the normal colon, is confined **below the crypt base / muscularis mucosae** but in tumors is expressed in **stromal bands extending into the tumour body** — a spatial redistribution of stem-cell niche factors rather than a new cell type[r1].

## Contexts

### Homo sapiens · Colon (normal, homeostasis)
- **Spatial** (`RNA ISH / IF`, 9 CRC specimens incl. matched normal): `RSPO3` and `GREM1` are normally **restricted to the region beneath the crypt base and the muscularis mucosae**, i.e. the pericryptal niche compartment[r1]
- **Positional context** (`scRNA` + imaging): the **anatomical position normally occupied by epithelium-lining fibroblasts** in the normal colon is taken by `CXCL14+` BMP-expressing telocyte-like fibroblasts (see [[crc_caf_cxcl14_bmp_epithelial_lining]]), which inhibit WNT via BMPs/`FRZB` — the **inverse** signal to this page's RSPO3/GREM1 pair[r1]
- **Corroboration** (independent intestine atlas, see parent page): human crypt fibroblasts are `RSPO3`-high / `GREM1`-high in an 8-region `10x Multiome` + CODEX atlas, establishing the `RSPO3/GREM1` pair as the canonical human crypt-niche fibroblast signature (documented on [[colon_fibroblast_rspo3_isc_niche_wnt2b]])[r1]

### Homo sapiens · Colon (primary colorectal cancer, MMRd and MMRp)
- **Spatial** (`IF/ISH`, whole-section imaging): in tumours, `GREM1`/`RSPO3` are expressed in **stromal bands that extend into the tumour body** — no longer confined below the crypt base[r1]
- **Spatial** (`IF/ISH`, MMRd): in **MMRd** tumours these cells **occupy the anatomical positions normally held by `CXCL14+` BMP-expressing fibroblasts**, i.e. the epithelium-lining position is re-labelled by a WNT-agonist/BMP-antagonist CAF[r1]
- **Program** (`consensus NMF`, stromal programs): attaches to **Hub 3** (inflammatory myeloid/neutrophil recruitment hub) on **shared genes / transcription-factor evidence** — `NF-κB` and `CEBPB` — rather than by direct co-variation across patients, because **stromal cells were excluded from the co-variation analysis** (too few stromal cells per sample)[r1]
- **Chemokine output** (`scRNA` + imaging): `GREM1+`/`MMP3+` CAFs are one of the predicted sources of the **CXCR1/2 ligands `CXCL1/2/3/5/6/8`** that recruit neutrophils to the malignant–lumen interface; strong `CXCL1` signal in non-myeloid / non-epithelial cells at the luminal margin was attributed to `MMP3+` CAFs (see [[crc_multicellular_hub3_inflammatory_luminal_recruitment]])[r1]
- **Perturbation** (`in vitro`, CRC-derived fibroblasts): `IL1B` stimulation **upregulates the hub-3 chemokines in vitro**, consistent with an IL-1–driven inflammatory CAF state[r1]
- **MMRd vs MMRp**: no cluster-level MMRd/MMRp split is reported for this state; the reported MMR-status difference is **positional** (in MMRd the cells sit in the epithelium-lining, `CXCL14+` CAF position) rather than abundance-based[r1]

## Distinguishing

- **vs [[crc_caf_cxcl14_bmp_epithelial_lining]]**: mutually exclusive positional programs and **opposite WNT polarity** — this page is `GREM1+ RSPO3+` (BMP antagonism + WNT agonism), the telocyte-like CAF is `CXCL14+` with BMP ligands + `FRZB` (WNT inhibition). In **MMRd**, the `CXCL14+` CAF fraction is reduced and this niche CAF occupies its anatomical slot[r1]. Do **not** treat the two as two states of one cluster — the discriminant is the marker pair plus position, and they compete for the same tissue position.
- **vs [[crc_caf_mmp3_cxcl8_icaf_luminal_vessel]]**: `MMP3` is shared (`GREM1+`/`MMP3+` CAF wording appears in both the hub-3 attachment and the iCAF description) — the iCAF-like state is anchored by the **pS13 program (`MMP2/MMP3/CXCL8/CXCL1`)** and by **perivascular luminal-margin** position around dilated vessels, whereas this page is anchored by the `RSPO3/GREM1` niche pair and by **stromal bands inside the tumour body**. `MMP3+` alone does not assign either state[r1].
- **vs [[crc_caf_mycaf_acta2_contractile_cs26]]**: myCAF/myofibroblast pole is `ACTA2+` with the smooth-muscle program `pS01`; this state is not defined by any contractile program[r1].
- **vs parent [[colon_fibroblast_rspo3_isc_niche_wnt2b]]**: identical niche-factor logic (RSPO3–LGR5 ISC support), but the **homeostatic** crypt-niche fibroblast is positional-restricted below the crypt base, whereas this tumour state is defined by **loss of that positional restriction**. Map by marker pair + position, not by cluster number.
- **Naming caution**: the Pelka 2021 label is a **NMF program / cluster-set annotation** (`pS13`, `cS`-prefixed stromal clusters), not an ontologically distinct cell type; `GREM1+/MMP3+ CAF` here is a **program-level descriptor**, and the CAF subsets in that atlas number 11 (6 tumour-predominant, 5 normal)[r1].

## Annotation Pitfalls

- **Positional, not abundance, readout**: the defining claim of this page is spatial redistribution. Any annotation pipeline that drops spatial information (dissociated `10x 3'` scRNA-seq only) will see a generic crypt-niche fibroblast and **miss the redistribution entirely** — imaging/ISH is the primary evidence layer[r1].
- **Stromal exclusion caveat**: this state was **not** derived from the patient-level co-variation graph; its hub-3 membership is a **post-hoc attachment on shared genes and predicted TFs (`NF-κB`, `CEBPB`)**. Treat hub-3 involvement as `inference`, not as a co-variation-derived edge[r1].
- **scRNA-seq did not sample the invasive border** (safety/purity); all border/luminal/positional statements in this atlas come from imaging, so border-localised niche-factor redistribution must be cited as imaging-layer[r1].
- **`GREM1`/`RSPO3` are niche ligands, not cell-identity markers**: both are low-abundance secreted factors and droplet dropout is high. Gate on the pair **plus** the positional evidence, never on a single transcript count.
- **Not to be confused with malignant-cell BMP/WNT programs**: the niche-factor statements here are **stromal** (`pS`-prefixed) programs; malignant epithelial programs (`pEpi*`) are declared on separate pages.

## References

- [r1] Pelka, K., Hofree, M., Chen, J. H., Sarkizova, S., Pirl, J. D., Jorgji, V., Bejnood, A., Dionne, D., Ge, W. H., Xu, K., Chao, S. X., Zollinger, D. R., Lieb, D. J., Reeves, J. W., Fuhrman, C. A., Hoang, M. L., Delorey, T., Nguyen, L. T., Waldman, J., Malani, D., ... & Regev, A. (2021). Spatially organized multicellular immune hubs in human colorectal cancer. Cell, 184(18), 4734-4752. 10.1016/j.cell.2021.08.003 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **Evidence layers**: (a) `10x 3'` droplet scRNA-seq of 371,223 cells from 34 MMRd + 28 MMRp patients (88 cluster subsets, 204 consensus-NMF programs) supplies the **program**; (b) whole-section **IF/ISH** in 9 CRC specimens (8 for luminal-margin staining) supplies the **spatial redistribution** claim; (c) **external bulk cohorts** (TCGA, Jorissen, Marisa) supply the MMR-status associations[r1].
- **Mouse precedent for the proposed trigger**: the authors propose **IL-1–induced `RSPO3` in `GREM1+` mesenchyme** based on a mouse precedent, not on data in this paper — cite as `hypothesis with mouse precedent`, and note that the only in-vitro perturbation performed here was `IL1B` stimulation on CRC fibroblasts and the SNU-407 malignant line (which validated chemokine induction, **not** `RSPO3` induction)[r1].
- **`cl_id` note**: `CL:0000057` (fibroblast) is borrowed; `parent: colon_fibroblast_rspo3_isc_niche_wnt2b` encodes the shared niche-factor biology (RSPO3 → LGR5 on ISCs). This atlas does not assign a distinct Cell Ontology term to CAF states; all stromal subsets are cluster-level annotations.
- **Hub-3 shared-gene attachment**: `NF-κB` / `CEBPB` are **predicted** transcription factors, not measured TF activity; do not read them as validated regulators of `GREM1`/`RSPO3`.
- **Cohort caveat**: 2 patients were excluded post hoc for concurrent haematologic neoplasms (myelofibrosis/AML; multiple myeloma); median follow-up ~2 years limits survival-level inference for stromal states[r1].