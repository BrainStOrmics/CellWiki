---
id: macro_cxcl10_tumor_restricted
type: cell_identity
granularity: cell_state
title: CXCL10+ M1-Like Macrophage (Patient-Restricted, Cystic-Associated)
aliases: [Macrophage_CXCL10, VS Macrophage_CXCL10, CXCL10+ macrophage (vestibular schwannoma), CXCL10hi IL1Ahi macrophage, T2-restricted macrophage]
cl_id: CL:0000235
parent: macrophage
confused_with: [macro_isg15_interferon, macro_cxcl3_cxcl2_cxcl8_inflammatory, macro_pl2g7_egr2_egr3_m2_resident, macro_lyve1_resident]
core_signature:
  rna:
    pos: [CXCL10, IL1A, CD68, C1QA]
    lo: [CD163]
    neg: [MKI67, LYVE1]
  protein:
    pos: [CD68]
    lo: [CD163]
---

# CXCL10+ M1-Like Macrophage (Patient-Restricted, Cystic-Associated)

> A **patient-restricted** M1-like macrophage state of vestibular schwannoma (VS), called M1 by an **IL1A-high / CD163-low** proxy[r1]. It is **not interpretable as a tumour-wide state**: 95% of its cells come from a **single tumor (T2)**[r1], and it was therefore **explicitly excluded** from the growth-rate bulk deconvolution marker panel because its apparent bulk association is confounded by that single-patient dominance[r1].

## Contexts

### Homo sapiens · Nerve / Cerebellopontine Angle (Vestibular Schwannoma, cystic)
- **RNA** (`10x Genomics Chromium 3' scRNA-seq`, 7 sporadic VS T1–T7 + 2 normal great auricular nerves N1/N2; 83,611 cells, 34 clusters → 14 major types): +CXCL10[r1], +IL1A[r1], lo:CD163[r1], -MKI67[r1]
- **Subgroup origin** (`Macrophage_CXCL10`, one of 6 macrophage subgroups from 18,396 macrophages / 16 clusters): M1-like by IL1A-high / CD163-low proxy[r1]
- **Distribution across tumors**: **95% of the subgroup's cells come from a single VS (T2)** — do not treat as a cohort-wide population[r1]
- **Radiological subtype**: enriched in **cystic VS (CVS) 50% vs solid VS (SVS) 10%** of macrophage cells[r1]
- **Program** (`GO`, ClusterProfiler): `prog:regulation of protein kinase activity`, `prog:intracellular signal transduction`, `prog:response to extracellular stimulus`[r1]
- **Tissue context in cystic VS**: macrophages in cystic VS **adhere tightly to neurovascular structures** and display M1 features[r1]
- **Growth axis**: no significant difference in macrophage M1/M2 proportions between slow- and fast-growing VS[r1] — this subgroup carries **no** validated growth-rate association
- **Protein** (mIF arm on 44 VS vs 5 nerves): this state has **no protein-level validation**; the validation panel targeted VEGFA / HIF-1α / S100B / SOX9 / DPT, not CXCL10 or IL1A[r1]

### Homo sapiens · Pan-cancer (tumor vs adjacent normal vs PBMC)
- **RNA** (`10x scRNA-seq` pan-cancer monocyte/macrophage atlas; 12 cancer types / 15 datasets / 135 donors / **n = 182,158 cells**; Seurat v5.0.1 + Harmony, KNN res 0.4): `CXCL10+` TAM is one of the **6 macrophage/monocyte-lineage states** derived from a 6-marker axis (`CXCL10`, `SPP1`, `C1QC`, `MACRO`, `LYVE1`, `MKI67`); the other 5 are `SPP1+`, `C1QC+`, `MACRO`, `LYVE1+`, `MKI67+`, alongside 2 monocyte compartments (`Mono-CD14`, `Mono-CD16`)[r2]
- **Tissue preference** (`Ro/e` vs adjacent normal & PBMC): **tumor-enriched**, together with `SPP1+`, `C1QC+` and `MKI67+` TAMs[r2]
- **Reconciliation with the VS cohort**: the pan-cancer `CXCL10+` state is defined on a **cohort-wide, multi-cancer** axis (Wilcoxon DEGs >25% expressing, adj p<0.05, log2FC>0.5), which is precisely what the single-patient VS cluster below lacks — the two share the `CXCL10` marker but **not** the evidentiary status[r1,r2]
- **Cohort**: [[pan_cancer_spp1_socs1_ifn_tam_atlas_sun2026]]

## Distinguishing

- **vs [[macro_cxcl3_cxcl2_cxcl8_inflammatory]]**: both are M1-like by the same IL1A-high/CD163-low proxy, but the CXCL3/CXCL2/CXCL8 subgroup is **reproducible across cases** (fast ~90% vs slow 10%) and was retained in the growth-model marker panel, whereas this CXCL10+ state is a **T2-restricted, cystic-associated** cluster that the authors **excluded** from that panel[r1]. Chemokines differ: `CXCL10` here versus `CXCL2/CXCL3/CXCL8` (with `S100A8/A9`, `HMOX1`) there[r1].
- **vs [[macro_isg15_interferon]]**: an ISG15+ IFN-state is a **pan-cancer, reproducible** CXCL10-expressing cluster (see [[m1_m2_coexpression_caveat]]); this VS cluster is not the same entity — its support is one patient, and the two must not be merged on `CXCL10` alone[r1]. The Sun 2026 atlas keeps `CXCL10+`, `ISG15+`-equivalent and `SPP1+` states as **separate** pan-cancer states, confirming that `CXCL10` alone cannot split them either[r2].
- **vs [[spp1_macrophage]] (`SPP1+` TAM)**: both are Ro/e tumor-enriched in the 6-state pan-cancer taxonomy, so tissue preference does **not** separate them; they sit on opposite ends of the 6-marker axis and differ in program — `SPP1+` is angiogenesis/TGFβ/immune-suppression-high, `CXCL10+` is the IFN-axis-chemokine pole[r2]. In mouse models, `Spp1` loss pushes TAMs toward a `Cxcl9+/Cxcl10+` ISG-high state, i.e. the `CXCL10+` pole is the **de-repressed** counterpart of `SPP1+`[r2].
- **vs [[macro_pl2g7_egr2_egr3_m2_resident]]** and **[[macro_lyve1_resident]]**: the M2-proxy pole is CD163-high (`PLA2G7`, `EGR2/EGR3`, `LYVE1`) and dominates normal nerves (`Macrophage_LYVE1`: N1 60%, N2 70%)[r1]; this state is `lo:CD163`, and the M1/M2 split is a **proxy axis only** ([[m1_m2_coexpression_caveat]])[r1].
- **vs [[monocyte]]**: monocyte-lineage identity is not asserted here; the cluster is defined by `CXCL10/IL1A` on a CD68+ myeloid backbone, and the study assigned macrophage states by cluster rather than by monocyte/macrophage gating[r1].

## Annotation Pitfalls

- **Single-patient dominance (pseudoreplication)**: with 95% of cells from T2, a naive cluster-level pseudobulk comparison would report a "CXCL10+ M1-like state enriched in cystic VS" that is in fact **one tumor's idiosyncrasy**. The authors themselves flagged this and removed the cluster from the bulk marker panel[r1].
- **IL1A/CD163 is not a validated polarization readout**: M1/M2 labeling in this cohort rests on an `IL1A` (M1) vs `CD163` (M2) proxy with no functional assay, and in vivo M1/M2 signatures are known to co-express — see [[m1_m2_coexpression_caveat]][r1].
- **Cystic association is confounded**: CVS 50% vs SVS 10% inherits the same T2 dominance (T2 is a cystic/slow case); the two factors cannot be separated in a 7-tumor cohort[r1].
- **Not a candidate biomarker**: do not propagate this cluster into bulk-signature panels or growth predictors; the deconvolution design deliberately **excludes** it (see [[vs_growth_rate_bulk_deconvolution_signature]])[r1].
- **`CXCL10` is IFN-inducible, not lineage-defining**: `CXCL10` also appears in interferon-response programmes in macrophages and in antigen-presenting cells; a `CXCL10`-only gate cannot recover this state[r1].
- **Normal-nerve comparator is fragile**: the reference arm is 2 isolated great auricular nerves, vulnerable to differential dissociation survivability, so "tumor-restricted" statements rest on a weak baseline[r1].
- **`CXCL10` is IFN-inducible, not lineage-defining (pan-cancer confirmation)**: the Sun 2026 atlas resolves `CXCL10+` as one of six pan-cancer TAM states on a continuous marker axis, alongside an `ISG15+` IFN-state; `CXCL10` alone can neither recover this state nor separate it from the ISG15⁺ state[r1,r2].
- **肿瘤富集并不能区分极性**：在泛癌框架中，`CXCL10+`、`SPP1+`、`C1QC+`、`MKI67+` **四个** TAM 状态同时为 Ro/e 肿瘤富集，故"tumor-enriched"不是 `CXCL10+` 状态的定义性特征[r2]。
- **本页实体与泛癌实体的范围差异**：本页（VS，`n = 7` 肿瘤，95% 细胞来自 T2）是 `CXCL10+` 状态的**单患者特例**；泛癌 `CXCL10+` 状态来自 135 donors 跨癌整合。请在注释时明确引用是哪一层证据，勿将二者等同[r1,r2]。

## References

- [r1] Huo, Z., et al. (2024). Single-cell transcriptomes reveal the heterogeneity and microenvironment of vestibular schwannoma. Neuro-Oncology, 26(3), 444-457. 10.1093/neuonc/noad201 | year: 2024 | if: 16.4 | weight: 15.4
- [r2] Sun, L., et al. (2026). An SPP1-SOCS1 pathway constrains interferon responses in tumor-associated macrophages and shapes an immunosuppressive tumor microenvironment. Immunity. 10.1016/j.immuni.2026.04.001 | year: 2026 | if: 25.5 | weight: 25.5

## Notes

- Canonical Cell Ontology anchor: `CL:0000235`. Modelled as a `cell_state` of [[macrophage]] (`parent: macrophage`).
- **Synthesis position**: this is the negative-control example of the VS macrophage analysis — it shows how a **single-patient cluster** can masquerade as a disease-associated state, which is why [[bulk_rnaseq_cluster_marker_deconvolution]] imposes a size-and-ratio cluster-selection rule before marker deconvolution.
- Directly related pages: [[macro_cxcl3_cxcl2_cxcl8_inflammatory]] (the growth-linked M1-like counterpart retained in the model), [[macro_pl2g7_egr2_egr3_m2_resident]] (M2-proxy pole), [[m1_m2_coexpression_caveat]] (why M1/M2 labels are proxy-only), [[vs_growth_rate_bulk_deconvolution_signature]] (the model it was excluded from).
- **Cohort context**: [[vestibular_schwannoma_sporadic_cohort_huo2024]]; validation arm [[mihc_codex]].