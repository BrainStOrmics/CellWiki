---
id: adult_mouse_liver_endothelial_gata4
type: cell_identity
granularity: cell_type
title: Adult Mouse Liver Endothelial Cell (Gata4 regulon; scavenging + immunoregulation; Nt5c3 artery / Aass capillary / Ptgs1 vein)
aliases: [Adult mouse liver EC, Liver EC (Kalucka 2020), Liver tissue cluster, Gata4+ liver endothelial cell, Hepatic EC, Liver EC subclusters]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [lssec_clec4g_lyve1, mavec_cd34_aqp1, adult_mouse_spleen_endothelial_gata6_nfic, endothelial_proliferating_mki67_li6_sp7]
core_signature:
  rna:
    pos: [Pecam1, Cdh5, Nt5c3, Aass, Ptgs1]
    neg: [Prox1, Lyve1, Ptprc]
---

# Adult Mouse Liver Endothelial Cell (Gata4 regulon)

> The **liver tissue cluster** of the Kalucka 2020 adult mouse EC atlas: all liver EC subclusters share a `Gata4`-driven regulon and a **scavenging + immunoregulation** functional signature, while the three vascular beds inside the liver are distinguished by a **metabolic** marker ladder — `Nt5c3` (arterial), `Aass` (capillary), `Ptgs1` (venous)[r1].

## Contexts

### Mus musculus · Liver (normal, adult; all beds)
- **RNA** (`10x single-tube scRNA-seq`, 11 tissues, >32,000 ECs, 78 subclusters; 86,766 reads/cell, 1,308 genes/cell): pan-endothelial gate +Pecam1[r1], +Cdh5[r1], -Ptprc[r1], -Prox1[r1] (lymphatics pooled separately)
- **Tissue-level identity**: in hierarchical clustering of all 78 subclusters, liver ECs group **with spleen** — the liver↔spleen pairing is one of the four organ pairings that define the tissue-first architecture of the atlas (see [[tissue_dominant_over_vascular_bed_ec_identity]])[r1]
- **Chromatin/regulon** (`SCENIC`, RcisTarget mm9, ~835 cells/tissue): **Gata4** is the tissue-defining regulon for liver ECs[r1]
- **GSVA program** (`615 MSigDB vascular gene sets`): **scavenging** and **immunoregulation** are the liver-enriched functional axes — the same two axes that dominate the spleen cluster[r1]
- **Bed-specific metabolic markers** (`1,180 metabolic genes`, tissue-clustering reproduced): **Nt5c3 = arterial**, **Aass = capillary**, **Ptgs1 = venous** — i.e. within one tissue cluster, bed identity is carried by *metabolic* genes rather than by the canonical artery/vein structural markers[r1]
- **Functional contrast**: the liver/spleen pairing (scavenging + immunoregulation) is the mirror of the brain/testis pairing (transmembrane transport, blood–tissue barrier) and of heart/muscle (membrane transport + redox + lipid uptake)[r1]
- **Sibling subclusters inside the liver cluster**: the proliferating subcluster **Li6** (**1.4%** of liver ECs, CDK/HMG program, `Mki67+`) — see [[endothelial_proliferating_mki67_li6_sp7]][r1]

### Mus musculus · Liver (normal, adult; per-bed detail)
- **Arterial bed**: `+Nt5c3`[r1]
- **Capillary/sinusoidal bed**: `+Aass`[r1]
- **Venous bed**: `+Ptgs1`[r1]
- **Barrier/exchange gene set**: the same tissue's ECs are placed in the scavenging/immunoregulation GSVA arm rather than in the transport arm used for brain/testis[r1]

## Distinguishing

- **vs [[lssec_clec4g_lyve1]]**: the human LSEC page is the **CLEC4G+/LYVE1+/FCN3+ CD34lo** sinusoidal gate, **human**, mCEL-Seq2, 67% of genes zonated along a porto-central axis[r2]. This page is an **adult mouse** tissue-level cluster whose defining axis is the **Gata4** regulon plus a **metabolic bed ladder** — the two are the *same organ's* endothelium described by **different frameworks** (organ cluster + regulon vs sinusoidal marker gate + zonation) and must not be treated as one identity[r1,r2].
- **vs [[mavec_cd34_aqp1]]**: MaVEC is the `CD34+ AQP1+ PECAM1hi CLEC4G−` pole; `Aqp1`/`Cd34` are not the liver-cluster markers here — this page's markers are `Nt5c3`/`Aass`/`Ptgs1`[r1,r2].
- **vs [[adult_mouse_spleen_endothelial_gata6_nfic]]**: the paired tissue cluster — same scavenging/immunoregulation GSVA arm, different regulons (`Gata6/Nr5a1/Nfic` vs `Gata4`) and a **cholesterol-metabolism** signature on the spleen side[r1].
- **vs [[endothelial_cxcl12_perivascular]]**: a human LARC tumour `CXCL12+` state with an entirely different frame (tumour, 10x 5′, `PECAM1+ DARC−` vein-like); it is **not** the mouse liver perivascular/sinusoidal counterpart being claimed here — related only by the general notion of perivascular endothelium[r3].
- **vs [[endothelial_proliferating_mki67_li6_sp7]]**: Li6 is a **state inside** this tissue cluster (1.4% of liver ECs), not a separate tissue identity[r1].
- **vs [[endothelial_cell]]**: the pan-endothelial backbone (`PECAM1/CDH5/VWF/CLDN5`) is inherited; tissue identity = `Gata4` + scavenging/immunoregulation + the three bed markers[r1].

## Annotation Pitfalls

- **Do not collapse liver EC to "LSEC"**: in this atlas the liver cluster is a **whole-organ** population spanning arterial, capillary and venous beds; the sinusoidal/LSEC read is one bed's interpretation. Annotating all `Pecam1+ Cdh5+` liver ECs as LSEC would erase the `Nt5c3`/`Aass`/`Ptgs1` ladder[r1].
- **Regulon ≠ marker**: `Gata4` is a **SCENIC regulon** (transcription-factor motif activity inferred from co-expression modules), not a transcript that must be high in every cell. Gating on `Gata4` mRNA will under-call the liver cluster; use the regulon concept for annotation, markers for gates[r1].
- **Bed markers here are metabolic, not structural**: `Nt5c3`, `Aass`, `Ptgs1` are enzymes. They are the atlas's *intra-tissue* bed readout and do not replace canonical arterial/venous structural panels (e.g. `Vwf`/`Vcam1` at trajectory poles, `Gkn3`/`Hey1` arterial, `Slc38a5` venous in brain) — see [[endothelial_arteriovenous_pseudotime_axis_adult_mouse]][r1].
- **Cross-tissue comparison is cluster-level**: the liver↔spleen pairing comes from hierarchical clustering of subcluster profiles + GSVA; there is **no** joint embedding with human liver atlases and no cross-species orthologue-level test[r1].
- **`Ptgs1` (COX-1) is not EC-specific**: it is expressed in platelets/megakaryocytes and other stromal cells; in a liver dissociation both liver ECs and contaminating haematopoietic cells can read `Ptgs1+` — the pan-endothelial gate is mandatory[r1].
- **Scavenging/immunoregulation is a GSVA score, not a function measurement**: no uptake assay, no antigen-presentation assay; the claim is a gene-set enrichment of 615 MSigDB vascular sets[r1].
- **Only 4 protein validations exist atlas-wide** (AQP7, ESM1, ISG15, MKI67); **no liver-cluster marker was validated at the protein level**[r1].
- **Mouse-only, healthy adult, 11 tissues**: no partial-hepatectomy, fibrosis or tumour liver was profiled; do not transfer the Gata4/scavenging label to diseased liver endothelium[r1].

## References

- [r1] Kalucka, J., de Rooij, L. P. M. H., Goveia, J., Rohlenova, K., Dumas, S. J., Meta, E., ... & Carmeliet, P. (2020). Single-cell transcriptome atlas of murine endothelial cells. Cell, 180(4), 764-779.e20. 10.1016/j.cell.2020.01.015 | year: 2020 | if: 45.5 | weight: 42.5
- [r2] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., ... & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. 10.1038/s41586-019-1373-2 | year: 2019 | if: 50.5 | weight: 47
- [r3] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3

## Notes

- `cell_type` child of [[endothelial_cell]] (`CL:0000115`); adult mouse **liver tissue cluster** of the Kalucka 2020 atlas — see [[kalucka2020_murine_endothelial_atlas]].
- **Anchor facts**: `Gata4` regulon (SCENIC); scavenging + immunoregulation (GSVA of 615 MSigDB vascular sets); bed ladder `Nt5c3` (arterial) / `Aass` (capillary) / `Ptgs1` (venous); pairs hierarchically with **spleen**[r1].
- **Cross-reference policy (deliberate, not a merge)**: [[lssec_clec4g_lyve1]] (human `CLEC4G+ LYVE1+ FCN3+` sinusoidal gate, porto-central zonation) and [[endothelial_cxcl12_perivascular]] (human tumour `CXCL12+` perivascular state) are recorded as **related but not identical** to this page — three different species/frameworks for liver(-adjacent) endothelium. No cross-dataset alignment was performed in any of the three[r1,r2,r3].
- **Where the organ-first principle puts this page**: liver EC is a member of the liver tissue cluster **before** it is an arterial/capillary/venous cell — see [[tissue_dominant_over_vascular_bed_ec_identity]].
- **Open questions**: ① does the `Gata4` regulon correspond to the human `GATA4` program retained in CHOL/LIHC tumour ECs (see [[organ_specific_ec_program_retention]])? ② does `Aass` (lysine degradation/glutamate) mark the sinusoidal scavenging bed *because* it reflects the periportal glutamine/ammonia handling of the lobule? ③ how do `Nt5c3`/`Aass`/`Ptgs1` map onto the 9-layer porto-central zonation coordinate of the mouse liver reconstruction (see [[endothelial_cell]])?[r1]