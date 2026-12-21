---
id: adult_mouse_spleen_endothelial_gata6_nfic
type: cell_identity
granularity: cell_type
title: Adult Mouse Spleen Endothelial Cell (Gata6 + Nr5a1 + Nfic regulons; scavenging/cholesterol metabolism; Sp6 IFN-EC, Sp7 proliferating EC)
aliases: [Adult mouse spleen EC, Spleen EC (Kalucka 2020), Spleen tissue cluster, Gata6+ spleen endothelial cell, Nfic+ spleen endothelial cell, Sp6, Sp7]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [adult_mouse_liver_endothelial_gata4, endothelial_interferon_activated_isg15_cross_tissue, endothelial_proliferating_mki67_li6_sp7, lssec_clec4g_lyve1]
core_signature:
  rna:
    pos: [Pecam1, Cdh5]
    neg: [Prox1, Lyve1, Ptprc]
---

# Adult Mouse Spleen Endothelial Cell (Gata6 + Nr5a1 + Nfic regulons)

> The **spleen tissue cluster** of the Kalucka 2020 adult mouse EC atlas: three tissue-defining SCENIC regulons (**`Gata6`**, **`Nr5a1`**, **`Nfic`**), a **scavenging + immunoregulation** functional signature paired with liver, and a distinctive **cholesterol-metabolism** program. Two of its subclusters are the atlas-wide special states **Sp6** (IFN-activated) and **Sp7** (proliferating)[r1].

## Contexts

### Mus musculus · Spleen (normal, adult; all beds)
- **RNA** (`10x single-tube scRNA-seq`, 11 tissues, >32,000 ECs, 78 subclusters): pan-endothelial gate +Pecam1[r1], +Cdh5[r1], -Ptprc[r1], -Prox1[r1] (lymphatics pooled separately)
- **Chromatin/regulon** (`SCENIC`, RcisTarget mm9): **Gata6**, **Nr5a1** and **Nfic** are the tissue-defining regulons — the only tissue in the atlas with three named regulons[r1]
- **GSVA program** (`615 MSigDB vascular gene sets`): **scavenging** and **immunoregulation** — the same two axes as liver, and the basis for the liver↔spleen hierarchical pairing (see [[tissue_dominant_over_vascular_bed_ec_identity]])[r1]
- **Cholesterol metabolism**: the atlas attributes a **cholesteryl/cholesterol-metabolism** signature specifically to the spleen side of the liver↔spleen pair[r1]
- **Metabolic arm** (`1,180 metabolic genes`, same tissue clustering): spleen metabolic genes fall in the same tissue-grouped branch as liver, i.e. the scavenging/lipid-handling arm rather than the brain/testis transport arm[r1]
- **Subcluster Sp6 — IFN-activated**: spleen member of the cross-tissue interferon hub (`Isg15+`, 8 shared ISGs; 1.7–11.6% across brain/heart/muscle/spleen) — see [[endothelial_interferon_activated_isg15_cross_tissue]][r1]
- **Subcluster Sp7 — proliferating**: spleen member of the cross-tissue proliferation state, **0.6%** of spleen ECs, CDK/HMG program, 22 genes shared with liver Li6, `Mki67+` protein-validated — see [[endothelial_proliferating_mki67_li6_sp7]][r1]
- **Taxonomy position**: hierarchical clustering of all 78 subclusters groups spleen ECs by **organ** (with liver), not by vascular bed[r1]

## Distinguishing

- **vs [[adult_mouse_liver_endothelial_gata4]]**: the paired organ — same scavenging/immunoregulation GSVA arm and both in the oxidative/scavenging branch, but different regulons (`Gata4` vs `Gata6`/`Nr5a1`/`Nfic`), an added spleen **cholesterol-metabolism** signature, and different bed-specific metabolic markers (liver carries the `Nt5c3`/`Aass`/`Ptgs1` ladder; the spleen has no published equivalent)[r1].
- **vs [[lssec_clec4g_lyve1]]**: the human `CLEC4G+ LYVE1+ FCN3+` sinusoidal gate is a **liver** identity in a different species/platform; spleen shares only the scavenging GSVA arm — the shared program is not a shared marker panel[r1,r2].
- **vs [[endothelial_interferon_activated_isg15_cross_tissue]] / [[endothelial_proliferating_mki67_li6_sp7]]**: Sp6 and Sp7 are **subclusters inside** this tissue cluster — the tissue identity (regulons + scavenging/cholesterol) and the IFN/proliferation states are orthogonal axes[r1].
- **vs [[endothelial_ackr1_hev_like]]**: that page is the human tumour/large-intestine HEV-like `ACKR1/SELP/SELE/IL33/MADCAM1` venule; the spleen's `Nfic`/`Gata6` tissue program is not an HEV program and no `Madcam1`/`Ackr1` cluster was assigned to spleen in this atlas[r1,r3].
- **vs [[endothelial_cell]]**: the pan-endothelial gate is inherited; the three regulons + scavenging/cholesterol arm is the tissue addition[r1].

## Annotation Pitfalls

- **`Gata6`/`Gata4` are not spleen/liver-exclusive TFs** — GATA factors are expressed in endoderm, mesothelium and cardiac lineages; they are used here as **SCENIC regulons** (inferred activity on EC-only input), not as transcript gates. Do not gate ECs on `Gata6` mRNA[r1].
- **`Nr5a1` (SF-1) is the gonadal/adrenal steroidogenic master TF**: its appearance as a *spleen EC* regulon is unexpected and is an expression-co-module inference, not evidence of steroidogenesis. Treat it as a regulon-activity observation pending validation; it is a prime candidate for an ambient/contamination check (adrenal-gland or gonadal tissue carry-over would be the usual source)[r1].
- **`Nfic` (nuclear factor I C) is a ubiquitous-ish TF**: its regulon activity is shared across many cell types; it is a weak tissue-defining signal on its own and cannot be a standalone annotation[r1].
- **Scavenging/cholesterol are GSVA readouts, not measurements**: no lipoprotein uptake assay, no cholesterol quantification; the spleen's cholesterol signature is a gene-set enrichment on 615 MSigDB vascular sets[r1].
- **Subcluster labels Sp6/Sp7 are not tissue markers**: a per-cell annotator trained on the spleen tissue cluster will absorb the IFN and proliferating cells into "spleen EC". Report the subcluster label if you claim those states[r1].
- **Spleen dissociation is red-cell/lymphocyte-heavy**: the tissue is full of erythrocytes (`Hba-a1/Hba-a2/Hbb-bs` were explicit exclusion markers) and lymphocytes; the `Ptprc` exclusion plus `Pecam1`/`Cdh5` gate is the only guard against immune contamination. Note the general atlas-wide caution that "leukocyte"-labelled cells can be mis-annotated endothelium in the reverse direction[r1].
- **No protein validation, no spatial validation**: the four atlas immunostains (AQP7, ESM1, ISG15, MKI67) cover the Sp6/Sp7 *states* (ISG15, MKI67) but no spleen **tissue** marker; red pulp/white pulp territory is not resolved (no spatial modality)[r1].
- **Mouse-only, healthy adult, 11 tissues**: no immunisation, infection or splenectomy; the spleen's white-pulp/red-pulp zonation is not modelled, and no marginal-zone/HEV-like population is reported[r1].

## References

- [r1] Kalucka, J., de Rooij, L. P. M. H., Goveia, J., Rohlenova, K., Dumas, S. J., Meta, E., ... & Carmeliet, P. (2020). Single-cell transcriptome atlas of murine endothelial cells. Cell, 180(4), 764-779.e20. 10.1016/j.cell.2020.01.015 | year: 2020 | if: 45.5 | weight: 42.5
- [r2] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., ... & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. 10.1038/s41586-019-1373-2 | year: 2019 | if: 50.5 | weight: 47
- [r3] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3

## Notes

- `cell_type` child of [[endothelial_cell]] (`CL:0000115`); adult mouse **spleen tissue cluster** of the Kalucka 2020 atlas — see [[kalucka2020_murine_endothelial_atlas]].
- **Anchor facts**: `Gata6` + `Nr5a1` + `Nfic` regulons (SCENIC); scavenging + immunoregulation (GSVA); cholesterol-metabolism signature; contains **Sp6** (IFN-EC) and **Sp7** (proliferating EC, 0.6%)[r1].
- **Paired-organ logic**: liver↔spleen is the atlas' scavenging/immunoregulation pair; the organ-first clustering principle is recorded at [[tissue_dominant_over_vascular_bed_ec_identity]].
- **Open questions**: ① is the `Nr5a1` regulon a genuine spleen EC program or tissue carry-over? ② what is the spleen's analogue of the liver `Nt5c3`/`Aass`/`Ptgs1` bed ladder (none was published)? ③ do Sp6/Sp7 lie in red pulp or white pulp (needs spatial validation, absent here)?[r1]