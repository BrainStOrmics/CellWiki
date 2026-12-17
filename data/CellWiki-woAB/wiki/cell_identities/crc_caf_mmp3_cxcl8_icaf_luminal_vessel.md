---
id: crc_caf_mmp3_cxcl8_icaf_luminal_vessel
type: cell_identity
granularity: cell_state
title: Inflammatory CAF (cS28/cS29; iCAF-like) — Program pS13 (MMP2+ MMP3+ CXCL8+ CXCL1+), Enriched Around Dilated Vessels at the Colonic Luminal Margin
aliases: [iCAF, Inflammatory CAF, pS13+ CAF, MMP3+ CAF, MMP3+ COL1A1+ CAF, CXCL8+ CAF, cS28/cS29]
cl_id: CL:0000057
parent: fibroblast
confused_with: [crc_caf_grem1_rspo3_niche_redistribution, crc_caf_mycaf_acta2_contractile_cs26, crc_caf_cxcl14_bmp_epithelial_lining, colon_fibroblast_iaf_il11_il13ra2_osmr]
core_signature:
  rna:
    pos: [MMP3, MMP2, CXCL8, CXCL1, COL1A1]
    neg: [ACTA2, CXCL14]
---

# Inflammatory CAF (cS28/cS29; iCAF-like)

> Colorectal-cancer **inflammatory CAF** state carried by the consensus-NMF stromal program **pS13** (`MMP2`, `MMP3`, `CXCL8`, `CXCL1`), spatially enriched **around dilated blood vessels at the colonic luminal margin** — the stromal arm of the inflammatory myeloid/neutrophil recruitment hub[r1].

## Contexts

### Homo sapiens · Colon (primary colorectal cancer, MMRd and MMRp)
- **Program** (`consensus NMF`, `10x 3'` scRNA-seq, 371,223 cells / 34 MMRd + 28 MMRp patients): **pS13** = `MMP2`, `MMP3`, `CXCL8`, `CXCL1`; the fibroblast compartment is resolved into **11 subsets (6 tumour-predominant, 5 normal)**, with the iCAF-like pole spanning **cS28/cS29**[r1]
- **MMR status**: **pS13 activity is higher in MMRd** than in MMRp — but the *spatial* enrichment below is present in **both** MMRd and MMRp[r1]
- **Spatial** (`IF/ISH`, 9 CRC specimens; 8 for luminal-margin staining): `MMP3+`/`COL1A1+` CAFs confirmed at the **colonic luminal margin**, around **dilated blood vessels**, in both MMRd and MMRp tumours[r1]
- **Spatial** (`IF/ISH` + `scRNA` deconvolution of the luminal interface): strong `CXCL1` signal in **non-myeloid / non-epithelial cells** at the luminal margin was attributed to `MMP3+` CAFs — placing this state in the `CXCL1/2/3/5/6/8` → `CXCR1/2` neutrophil-attraction axis ([[crc_multicellular_hub3_inflammatory_luminal_recruitment]])[r1]
- **Perturbation** (`in vitro`, CRC-derived fibroblasts + SNU-407 MMRd malignant line): **`IL1B` stimulation upregulates these chemokines in vitro** — the hub-3 cytokines induce the chemokine output of this state[r1]
- **Hub membership** (`post hoc attachment`): included in **Hub 3** on **shared genes and predicted TFs (`NF-κB`, `CEBPB`)**; **stromal cells were excluded from the patient-level co-variation analysis** (too few stromal cells per sample), so this edge is `inference`, not a co-variation-derived edge[r1]
- **Border caveat**: `10x` scRNA-seq **did not sample through the invasive border**, so luminal-margin/vessel-proximal localisation rests on imaging, not on the dissociation data[r1]
- **MMRp/MMRd positional context**: in MMRd the epithelium-lining position is instead occupied by [[crc_caf_grem1_rspo3_niche_redistribution]]; the two CAF states are therefore read as **distinct positional compartments** (luminal-perivascular vs epithelium-lining)[r1]

## Distinguishing

- **vs [[crc_caf_mycaf_acta2_contractile_cs26]]**: the iCAF–myCAF split is the primary stromal axis — myCAF is `ACTA2+` on program **pS03** (+ smooth-muscle **pS01**), whereas this page is defined by `MMP2/MMP3/CXCL8/CXCL1` (pS13) with no contractile program requirement. Note the atlas reports `pS03` in cS26–cS28, so **cluster-level `ACTA2` overlap does not convert an iCAF call into a myCAF call** — assign by program, not by cluster id[r1].
- **vs [[crc_caf_grem1_rspo3_niche_redistribution]]**: `MMP3` is shared and both are pre-fixed "GREM1+/MMP3+" in hub-3 language; discriminate by **`RSPO3/GREM1` niche pair + stromal bands inside the tumour body** (niche CAF) versus **pS13 chemokine program + perivascular luminal margin** (this page)[r1].
- **vs [[crc_caf_cxcl14_bmp_epithelial_lining]]**: `CXCL14+` BMP-expressing telocyte-like CAF lines epithelium and is `CXCL14+`; here `CXCL14` is not the discriminant and the position is perivascular/luminal. The `CXCL14+` CAF fraction is reduced in MMRd — a **different** stromal axis of MMR-status variation from the pS13-activity difference[r1].
- **vs [[colon_fibroblast_iaf_il11_il13ra2_osmr]] (UC IAF)**: the ulcerative-colitis IAF is `IL11/IL24/IL13RA2/OSMR/FAP/TWIST1` CAF-like and expands 189-fold in inflammation. **These marker sets do not overlap with pS13** (`MMP2/MMP3/CXCL8/CXCL1`) and the two were derived in different tissues/diseases and platforms — treat as **parallel iCAF-like states in two systems**, never as the same entity, and never mutually substitute the marker panels.
- **Naming caution**: `cS28`/`cS29` are **atlas cluster labels**, and the text reports myCAF-like (cS26–cS28) and iCAF-like (cS28, cS29) ranges that **overlap at cS28** — do not treat a cluster index as a cell type, and do not resolve that overlap by pick-one assignment[r1].

## Annotation Pitfalls

- **`MMP3` is not an iCAF-specific gate**: `MMP3` appears in both the hub-3/niche-CAF language and the pS13 definition; require the chemokine program (`CXCL8`/`CXCL1`) or the perivascular-luminal position to assign this state.
- **Positional evidence is imaging-only** in this atlas. The scRNA-seq dissociation did not traverse the invasive border, so "luminal margin" cannot be inferred from a dissociated sample.
- **Hub 3 attachment is post-hoc** (`NF-κB`/`CEBPB` predicted TFs + shared genes) because stromal cells were too sparse per patient for co-variation analysis; keep this labelled `inference`.
- **`CXCL8`/`CXCL1` are low-abundance secreted transcripts** — droplet dropout is high, and the in-vitro validation was performed on **bulk** stimulated fibroblasts/malignant cells, not at single-cell resolution.
- **MMRd vs MMRp double-reading**: pS13 **activity** is MMRd-higher, while the luminal-margin `MMP3+/COL1A1+` localisation is present in **both**. Do not write "iCAF is an MMRd-specific state".
- **Not a malignant program**: `pEpi06` (`CXCL1/2/3/CCL20`) is the *malignant-epithelial* chemokine program on a separate page; keep stromal pS13 and epithelial pEpi06 accounting separate even when both feed the same `CXCR1/2` axis.

## References

- [r1] Pelka, K., Hofree, M., Chen, J. H., Sarkizova, S., Pirl, J. D., Jorgji, V., Bejnood, A., Dionne, D., Ge, W. H., Xu, K., Chao, S. X., Zollinger, D. R., Lieb, D. J., Reeves, J. W., Fuhrman, C. A., Hoang, M. L., Delorey, T., Nguyen, L. T., Waldman, J., Malani, D., ... & Regev, A. (2021). Spatially organized multicellular immune hubs in human colorectal cancer. Cell, 184(18), 4734-4752. 10.1016/j.cell.2021.08.003 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **Compartment scale**: of 371,223 high-quality cells, only **15,457 were stromal** — the reason stromal programs were excluded from the patient-level co-variation graph and attached to hubs post hoc[r1].
- **External validation**: bulk cohorts (TCGA, Jorissen, Marisa) and the Lee et al. 2020 CRC scRNA-seq dataset were used to corroborate MMR-status associations; hub 3 itself is recapitulated in Lee et al. 2020[r1].
- **`cl_id` note**: `CL:0000057` (fibroblast) borrowed; `parent: fibroblast` — this is a tumour-associated *state* that spans two atlas clusters (cS28/cS29), not a distinct lineage.
- **Interpretation offered by the authors**: the hub-3 configuration is likened to a **wound-healing / granulation-tissue program**, plausibly triggered by luminal damage (microbial ligands, dead-cell signals) at necrosis-rich sites (7/8 specimens)[r1]. This is an interpretation, not a tested mechanism.
- **Coordinate with the UC IAF page**: the ulcerative-colitis `IL11/IL13RA2/OSMR` IAF is a different, non-overlapping marker set from a different disease system; the two pages are deliberately kept separate (see Distinguishing).