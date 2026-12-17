---
id: cd8_t_trm_znf683
type: cell_identity
granularity: cell_state
title: Tissue-Resident Memory CD8+ T Cell (Trm, ZNF683+/CXCR6+/ITGAE+)
aliases:
- CD8T_Trm_ZNF683
- Trm
- CD8 Trm
- ZNF683+ CD8 T cell
- CXCR6+ ITGAE+ CD8 T cell
- CD8 tissue-resident memory T cell
- cd8_t_trm_znf683_cxcr6
- ZNF683+CXCR6+ Trm
- CD8.c10
- CD8.c10-ZNF683-CXCR6
- ZNF683+ CXCR6+ Trm
- tissue-resident memory CD8 T cell
cl_id: CL:0000905
parent: cd8_t_cell
confused_with:
- cd8_t_cell
- cd8_t_precursor_exhausted_texp
- cd8_t_exhausted_layn
- cd8_t_mait_klrb1
- cd8_t_isg15
core_signature:
  rna:
    pos:
    - ZNF683
    - CXCR6
    - ITGAE
    - CD69
    - ITGA1
    - CD8A
    - CD3D
    lo:
    - GZMK
    - TCF7
    - IL7R
    neg:
    - MKI67
    - KLRD1
    - SELL
---

# Tissue-Resident Memory CD8+ T Cell (Trm, ZNF683+/CXCR6+/ITGAE+)

> Non-recirculating, tissue-anchored CD8+ T cell state defined by the residency transcription factor `ZNF683` (Hobit) and the retention/anchoring program `CXCR6`/`ITGAE`(CD103)/`CD69`; in the neoadjuvant NSCLC atlas it is a **TIME-Teff-enriched** state, i.e. it tracks with the immune archetype that has the best recurrence-free survival.

## Contexts

### Homo sapiens · Lung (NSCLC / neoadjuvant anti-PD-1 + platinum chemotherapy)
- **RNA** (`10x 5' scRNA + paired scTCR-seq`, 234 NSCLC patients, 1,254,749 CD45+ immune cells, 51 immune subtypes): +ZNF683[r1], +CXCR6[r1], +ITGAE[r1], -MKI67[r1]; the authors describe the cluster as carrying the canonical lung residency program with `CD69`/`ITGA1` retention genes[r1]
- **Cluster label**: `CD8T_Trm_ZNF683` within the 24 resolved T/NK subtypes; the identity `id` drops the cluster prefix and the original label is kept in `aliases`[r1]
- **TIME-subtype distribution**: enriched in **TIME-Teff** (NMF rank=5 patient archetypes; TIME-Teff n=86, MPR 64.0%, best RFS) — see [[time_subtype_classification_nmf5]][r1]
  - Within TIME-Teff the accompanying CD8 states are [[cd8_t_mait_klrb1]] (MAIT) and effector-memory `GZMK+NR4A1+` cells, with early-activation genes `IL7R`/`TCF7`/`GZMK` — i.e. Trm sits in the *non-exhausted* effector arm rather than the exhaustion arm[r1]
  - **Reciprocal depletion in TIME-Treg** (n=31, MPR 6.5%, worst RFS), where the CD8 compartment is dominated instead by Tex and terminal Tex ([[cd8_t_exhausted_layn]] relatives) [`CXCL13+ PDCD1+ TOX+ CTLA4+ HAVCR2+ TIGIT+ LAYN+`][r1]
- **Opposite pole — the exhaustion axis**: Trm is not part of the `CXCL13+` exhaustion continuum (Texp → terminal Tex); the terminal Tex of this cohort is uniquely `ENTPD1+ LAYN^hi`[r1]
- **Clonal context**: clonal expansion was analysed on 214 patients with high-quality TCR data (144,162 expanded CD8+ T cells / 15,615 clonotypes, ≥3 cells per identical TCRα+β clonotype); the Tex-relevant clonotype axis and the `Texp%` prognostic metric are defined on that compartment, not on Trm — see [[texp_fraction_prognostic_axis]], [[scrna_tcr_10x_5p_paired]][r1]
- **Response framing**: the reported response associations (MPR ≤10% RVT; pCR 0% RVT; RFS) are read at the **patient-architecture (TIME subtype) level**; the study does not report a Trm-specific hazard ratio, so Trm's association with response is inferred from TIME-Teff membership rather than from a per-subtype Cox model[r1]
- **Sampling caveat**: only post-treatment resections were sequenced (no routine pre-treatment biopsies); response was scored by residual viable tumour on H&E[r1]

<!-- merged from cd8_t_trm_znf683_cxcr6 -->
### Homo sapiens · Pan-cancer (tumor / adjacent normal / blood)
- **RNA** (`scRNA`, minicluster + Harmony, 397,810 T cells / 316 donors / 21 cancer types): +ZNF683[r2], +CXCR6[r2], +ITGAE[r2], +CD8A[r2], +CD3D[r2], -SELL[r2]
- **Cluster label**: `CD8.c10` within the 17-metacluster CD8 vocabulary; the identity `id` drops the cluster index and the original label is kept in `aliases`[r2]
- **Frequency**: **0.15** of CD8+ T cells pan-cancer — the 4th most abundant CD8 metacluster (Shannon diversity 0.67 across the 17)[r2]
- **Split from `ZNF683+CXCR6-` Tm**: the atlas resolves **`ZNF683+CXCR6+` Trm (0.15)** separately from **`ZNF683+CXCR6-` Tm (0.06)**. CXCR6 is the discriminator, and the split is functionally consequential: only the CXCR6+ Trm is the exhaustion origin[r2]
- **P2 exhaustion origin**: Trm is the entry point of **path P2** — `Tn → IL7R+ Tm → ZNF683+CXCR6+ Trm → terminal Tex` — while path **P1** runs through the GZMK route (`GZMK+ early Tem → GZMK+ Tem → GZMK+ Tex → terminal Tex`). Both routes co-occur within individual tumours but show **cancer-type preference in usage**[r2]
- **Transition to terminal Tex**: pTrans **0.15** to terminal Tex — the **second strongest** edge after the GZMK+ Tex bridge (0.32), and above GZMK+ early Tem (0.09), OXPHOS- Tex (0.08) and TCF7+ Tex (0.055)[r2]
- **Negative correlation with terminal Tex**: Trm is **negatively correlated** with terminal Tex (as is GZMK+ Tem) in the metacluster correlation analysis — the two poles of the Tex/Trm axis that defines the immune types[r2]
- **Survival**: the Trm-high tumour immune types (C3–C8) carry better survival — pan-cancer **HR = 0.66 (95% CI 0.49–0.88), p = 0.0048**, FDR<0.05 for `Tex^lo Trm^hi` (Cox, age/gender/stage-adjusted). Cancer-specific favourable HRs: KIRP 0.18, KIRC 0.25, ACC 0.3, LIHC 0.3, SKCM 0.45, MESO 0.6, LUAD 0.65; unfavourable: STAD 1.5, LUSC 1.3, CRC 1.2. See [[t_cell_immunotype_c1_c8_tex_trm_axis]][r2]
- **ICB response**: in an external melanoma anti-PD-1 dataset, **responders are enriched for `Tex^lo Trm^hi` (Fisher P=0.025)** and show lower terminal Tex and higher naive T[r2]
- **TCR clonotype ancestry of pTRT**: Trm contributes clonal ancestry to the potentially tumour-reactive pool that ends up in terminal Tex and the ISG+ state[r2]
- **ISG+ bridge**: clonotypes are shared across `ZNF683+CXCR6+` Trm / `GZMK+ Tex`, the ISG+ CD8+ T state, and terminal Tex; ISG+ CD8+ T sits between non-exhausted and exhausted (pTrans ~0.10 with terminal Tex)[r2]
- **Immunotyping role**: CD8.c10 (ZNF683+CXCR6+ Trm) is a defining component of the **C3–C8** immune types (~0.25 of the composition), paired with CD4.c17 IFNG+ Tfh/Th1[r2]

### Homo sapiens · Colorectum (CRC / treatment-naive; tumour + adjacent normal mucosa)
- **RNA** (`plate-based full-length scRNA-seq + paired TCRαβ`, 12 patients: 4 MSI-H / 8 MSS): +CD69[r3], +ITGAE(CD103)[r3] —— 上皮内/固有层的驻留门控
- **Cluster label**: 该队列的两个驻留类簇 —— **`CD8_C05-CD6`**（lamina-propria TRM）与 **`CD8_C06-CD160`**（IEL 变体）；原始簇名收入 `aliases`[r3]
- **`CD8_C05-CD6` = lamina-propria TRM**: `CD69+ ITGAE+`，**正常粘膜限制**（非肿瘤限制）[r3]
- **`CD8_C06-CD160` = IEL / MAIT-like**: `CD69+ ITGAE+` 叠加 **NK markers** 与 **`SLC4A10`**；在**正常粘膜与肿瘤中均存在**，是 **CRC 特异**（对比 NSCLC/HCC）的群体，与 [[mait_cell_trav1_2_slc4a10_gzmk]] 相邻[r3]
- **STARTRAC 定位**: 两个驻留簇的跨部位克隆共享有限，与其组织驻留属性一致；IEL 型（C06）呈现更强的肿瘤/粘膜双区共享（见 [[startrac_lineage_indices]]）[r3]
- **Cross-cancer contrast**: **IEL 与 TH17 是 CRC 相对 NSCLC/HCC 的特异特征**；NSCLC 为 **TRM(ZNF683)-rich**，CRC/HCC 为 **TEX- 与 Treg-rich** —— 即「TRM 多」不是 pan-cancer 结论[r3]
- **CRC 的肿瘤限制状态对照**: 与 [[cd8_t_cxcl13_exhausted_effector]]（STARTRAC-migr 最低、tumour-exclusive）形成两极[r3]

## Distinguishing

- **vs [[cd8_t_cell]] (circulating naive / central memory)**: Trm carries `+ZNF683/+CXCR6/+ITGAE/+CD69` with `lo:TCF7`, `lo:IL7R`, `lo:GZMK`; naive/Tcm retain `TCF7`/`IL7R`/`CCR7` and lack the residency program[r1].
- **vs [[cd8_t_precursor_exhausted_texp]]**: Texp is `GZMK+ NR4A2+` with `+PDCD1/+CXCL13` and minimal exhaustion; Trm is `PDCD1`-negative/`CXCL13`-negative and defined by the residency program instead of the exhaustion-and-TCR-sharing definition[r1].
- **vs [[cd8_t_exhausted_layn]]**: the terminal Tex state is `PDCD1/CTLA4/HAVCR2/ENTPD1/LAYN`-high and `CXCL13+`; Trm shares some tissue-retention molecules (`ITGAE` is also reported on terminal Tex in other cohorts) but lacks the coinhibitory/exhaustion program — gate on the collective `+ZNF683/+CXCR6` and `-PDCD1/-LAYN/-ENTPD1` panel[r1].
- **vs [[cd8_t_mait_klrb1]]**: MAIT is `KLRB1+ CEBPD+ LTB+ IL7R+ TCF7^hi`, an MR1-restricted innate-like lineage; Trm is `ZNF683+ CXCR6+ ITGAE+` and `lo:IL7R` — both are TIME-Teff-enriched but separate on lineage markers[r1].
- **Residency ≠ a single marker**: `ZNF683` is the transcription-factor anchor, but `ITGAE`(CD103), `CXCR6`, `CD69`, `ITGA1` must be read jointly; `ITGAE` alone is also expressed by tumour-reactive exhausted CD8 states in other cohorts[r1].

<!-- merged from cd8_t_trm_znf683_cxcr6 -->
- **vs [[mait_cell_trav1_2_slc4a10_gzmk]]（SLC4A10+ MAIT）**: `CD8_C06-CD160` 的 IEL 变体本身即 `SLC4A10+` 且带 NK markers，与 MAIT 簇高度重叠 —— 二者在 CRC 中是邻接/部分重叠的群体，判别须以 `CD160` / NK-marker 组合与簇归属而非 `SLC4A10` 单基因[r3]。
- **vs [[cd8_t_cxcl13_exhausted_effector]]（TEX）**: TEX 为 `+PDCD1/+HAVCR2/+TOX` 且 tumour-exclusive；本页两个簇为 `CD69+ ITGAE+`、正常粘膜与肿瘤并存，缺少耗竭核心[r3]。
- **vs [[cd8_t_temra_cx3cr1]]（TEMRA）**: TEMRA 为血侧、STARTRAC-migr 最高、`-CD69/-ITGAE` 类驻留程序；本页簇为组织驻留[r3]。
- **vs [[cd8_t_trm_znf683]] (prior-atlas Trm page)**: the same nominal `ZNF683+` Trm concept; the Zheng 2021 contribution is the **CXCR6 split** and the assignment of the CXCR6+ half as the P2 exhaustion origin. The `ZNF683+ CXCR6-` counterpart is a separate memory population in this taxonomy, not an alias[r2].
- **vs `ZNF683+CXCR6-` Tm**: same TF, opposite relationship with exhaustion. `CXCR6-` Tm is a non-resident memory pool with no reported transition edge into terminal Tex; the discriminator is `+CXCR6`[r2].
- **vs [[cd8_t_gzmk_tex_transitional]]**: the two roads meet at terminal Tex but start from different compartments — GZMK+ Tex is the P1 bridge (`GZMK`-anchored, pTrans 0.32) and Trm is the P2 origin (pTrans 0.15). A GZMK+ Trm-like double-positive cell is more likely a P1 bridge cell[r2].
- **vs [[cd8_t_exhausted_layn]]**: terminal Tex is `TOX`/`TIGIT`/`CTLA4`/`TNFRSF9`/`ENTPD1+` with retained `IFNG`/`GZMB`; Trm lacks the `ENTPD1` terminal marker and is negatively correlated with it[r2].
- **vs [[cd8_t_isg15]]**: the ISG+ state is an IFN program overlay on a mixture of Tem/Trm and other states — a Trm cell can transiently be ISG+ too. An ISG15+ Trm is a Trm in an IFN-responsive state, not a separate identity[r2].
- **vs [[cd8_t_cell]] (naive/memory)**: naive and `IL7R+` Tm retain `TCF7`/`IL7R`/`CCR7`/`SELL` without `ZNF683`/`ITGAE`/`CXCR6`; the resident gate (`+ITGAE`, `+CD69`, `+CXCR6`, `-SELL`) is what separates Trm from circulating memory[r2].
- **vs a `KIR+TXK+` NK-like cell**: the NK-like metaclusters are `KIR`-anchored and form a separate cytotoxic arm; they carry `KLRD1`-class receptors whereas Trm is `KLRD1`-negative[r2].

## Annotation Pitfalls

- **`ZNF683` dropout and annotation transfer**: residency programs are lowly expressed per cell in droplet data; labels here were assigned with reference-based transfer (CellTypist 1.6.3), so a single `ZNF683-` cell should not be demoted — check the `+CXCR6/+ITGAE/+CD69` panel (see [[scrna_10x_5p]]).
- **Clustering-driven proportions, not abundance**: the TIME-subtype assignment is an **NMF (rank=5) decomposition of immune-subtype proportion vectors** over 222 patients with ≥500 immune cells; Trm enrichment in TIME-Teff is a composition statement and inherits the small-subtype-count noise of that decomposition (see [[time_subtype_classification_nmf5]]).
- **No protein-level validation for Trm in this study**: the FFPE IHC panel was `CD8 / PD-L1 / CD20 / CD68 / CCR8 / cytokeratin / α-SMA` and the 6-colour mIF panel was `CD21 / DC-LAMP / FOXP3 / CCR8` (+CD8) — neither resolves `ZNF683`, `CXCR6` or `ITGAE`, so the Trm call here is transcript-level only.
- **`CD69` is not residency-specific** in a tumour: activated tumour-infiltrating CD8+ T cells can express `CD69` without being tissue-resident; require the transcription-factor (`ZNF683`) plus chemokine-receptor (`CXCR6`) axis.
- **Site mixing**: resected NSCLC tumours include primary lung and lymph-node tissue in this clinical paradigm; the residency program reads differently in a lymph-node compartment than in lung parenchyma, and the study pools them as "tumour".
- **Excluded histologies/patients**: EGFR-mutant and ALK-rearranged LUAD were excluded, as were large-cell, mucinous and adeno-squamous tumours and non-surgical patients — the LUAD-vs-LUSC Trm comparison is therefore on a selected surgical population (and only LUAD was sequenced from Feb 2023 onward).
- **Treatment confound**: all sequenced tumours are post neoadjuvant anti-PD-1 + platinum chemotherapy (2–4 cycles, surgery 4–12 wk post-dose); chemotherapy-induced tissue remodelling can by itself alter `CXCR6`/`ITGAE`/`ZNF683` expression, and no treatment-naive comparator was sequenced in this cohort.
- **Doublet / QC filtering**: doublets were removed with Scrublet and samples failed QC (transport/COVID-era) were dropped — small resident compartments like Trm are preferentially lost under aggressive filtering.

<!-- merged from cd8_t_trm_znf683_cxcr6 -->
- **`ZNF683` (Hobit) dropout in tissue scRNA-seq**: `ZNF683` is a low-abundance TF; combined with enzymatic digestion losses of resident cells, a `ZNF683+` gate under-calls Trm. Use `CXCR6`/`ITGAE`/`CD69` jointly and expect the `CXCR6-` vs `CXCR6+` split to be the fragile boundary[r2].
- **The CXCR6 split is an atlas-level metacluster boundary, not a validated protein gate**: the `CXCR6+` vs `CXCR6-` distinction was made on integrated transcriptomes; no surface-protein validation is reported. On new data, re-derive the boundary rather than hard-gating `CXCR6`[r2].
- **`ITGAE`(CD103)+ Trm is not the whole Trm compartment**: resident memory in tumours is heterogeneous in CD103; `CXCR6` and `ZNF683` define the metacluster more robustly than `ITGAE` alone[r2].
- **Negative correlation with terminal Tex ≠ mutual exclusion**: the correlation is computed across per-tumour composition; within a single tumour both populations can be abundant. Do not read it as a per-cell fate decision[r2].
- **The HR 0.66 is a composition-type association, not a Trm-fraction hazard**: it attaches to the `Tex^lo Trm^hi` immune type (C3–C8), derived with age/gender/stage adjustment; it must not be re-stated as "Trm abundance predicts survival" at the individual-patient level, and the effect is unfavourable in STAD/LUSC/CRC[r2].
- **The ICB evidence is from an external melanoma dataset with two contrast tests**: the Fisher P=0.025 is a composition-type enrichment test on pre-treatment samples, not a survival or response-prediction model[r2].
- **Mixed `CD8.c10`/`CD4.c17` usage in immunotyping**: C3–C8 are defined by pairing the Trm axis with the CD4 TFH/Th1 axis; both are needed for the type call. Using the Trm axis alone misclassifies C1/C2 if CD8.c10 is moderately present[r2].
- **Path usage shows cancer-type preference**: the atlas reports cancer-type preference for P1 vs P2 usage, so "Trm is the exhaustion origin" is true pan-cancer but not equally in every tumour. Report the cancer type with any P2 claim[r2].
- **`TGFB1`/`IFNB1` niche inference is not spatial**: NicheNet ligand inference supports the shared Tex/TFH-Th1/Treg program, not a Trm-specific niche. No spatial validation of a Trm niche is given[r2].
- **Frequency 0.15 is the CD8+ denominator**: frequencies elsewhere in this atlas use different denominators (CD8+, CD4+, or all T cells); do not compare the 0.15 to CD4-side numbers[r2].
- **Tissue-compartment mixture**: the atlas pools tumour, adjacent normal and blood; a Trm call drawn from blood samples is likely a migrated/contaminating cell and must be compartment-annotated before frequency statistics[r2].
- **`CD69`+`ITGAE`+ 不是「肿瘤相关」的同义词（`[r3]`）**: CRC 的 `CD8_C05-CD6` 是 **正常粘膜限制**，只有 `CD8_C06-CD160` 在肿瘤与粘膜中并存；把 `CD69+ITGAE+` 一律当作肿瘤浸润会误计该队列的大部分驻留细胞[r3]。
- **IEL 与 MAIT 的重叠不是重复注释**: `CD8_C06-CD160` 同时携带 `SLC4A10` 与 NK markers，与 MAIT 簇的边界靠 `CD160` 与簇级整合而非单基因判定；`[r3]` 明确把它作为独立簇保留[r3]。
- **`ZNF683` 在 CRC 队列中不是分簇主轴**: `[r3]` 用 `CD69/ITGAE`(+`CD160`/`SLC4A10`) 定义驻留簇，`ZNF683` 作为 Trm 门控来自其它队列（`[r2]` 的 `CD8.c10-ZNF683-CXCR6`）；跨队列复用本页 id 时须注明使用的是哪一套门控[r3]。
- **plate-based 全长测序与 10x 不可直接比**: `[r3]` 为 plate-based 全长 scRNA-seq（1.25×10⁶ read pairs/cell 量级），转录本检出灵敏度与 10x UMI 计数不同；跨平台比较 `CD69/ITGAE` 阳性率须先做平台校正[r3]。
- **CRC 特异 ≠ 泛癌规律**: 「IEL/TH17 为 CRC 特异、NSCLC 为 TRM-rich」来自 `[r3]` 与 HCC/NSCLC 的三元比较，样本量小（12 CRC 患者）；不得外推为消化道-全身的普遍规律[r3]。
- **STARTRAC 的跨区室共享是相关性**: 克隆共享推断的是迁移/组织身份的相关性；驻留细胞在酶解 scRNA-seq 中本身易丢失，跨部位共享率同时被解离效率混杂[r3]。
- **本页合并了三套簇名**: `CD8.c10-ZNF683-CXCR6`（`[r2]`）与 `CD8_C05-CD6` / `CD8_C06-CD160`（`[r3]`）来自不同队列、不同门控体系，`aliases` 的合并仅为实体归并，不代表同一簇的等价复现[r3]。

## References

- [r1] Liu, Z., et al. (2025). A single-cell atlas reveals immune heterogeneity in anti-PD-1-treated non-small cell lung cancer. Cell. 10.1016/j.cell.2025.03.018 | year: 2025 | if: 45.5 | weight: 45
- [r2] Zheng, L., et al. (2021). Pan-cancer single-cell landscape of tumor-infiltrating T cells. Science. 10.1126/science.abe6474 | year: 2021 | if: 44.7 | weight: 42.2
- [r3] Zhang, L., et al. (2018). Lineage tracking reveals dynamic relationships of T cells in colorectal cancer. Nature. 10.1038/s41586-018-0694-x | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- Child state of [[cd8_t_cell]]; the **TIME-Teff** archetype member of the CD8 compartment — see [[time_subtype_classification_nmf5]] and the cohort frame [[nsclc_neoadjuvant_anti_pd1_atlas_liu2025]].
- Sits in the *non-exhausted* arm of the resected-tumour CD8 landscape, opposite the `CXCL13+` Tex continuum ([[cd8_t_precursor_exhausted_texp]] → [[cd8_t_exhausted_layn]]) which dominates [[time_subtype_classification_nmf5]] TIME-Treg patients.
- Companion CD8 states of the same atlas: [[cd8_t_mait_klrb1]] (MAIT, TIME-Teff), [[cd8_nk_like_fgfbp2_cytotoxic]] (PDCD1⁻ NK-like cytotoxic arm), [[cd8_t_isg15]] (IFN-stimulated state).
- Clonality/TCR methodology for the atlas: [[scrna_tcr_10x_5p_paired]]; the prognostic readout built on the Tex-relevant compartment is [[texp_fraction_prognostic_axis]].

<!-- merged from cd8_t_trm_znf683_cxcr6 -->
- Child cell type of [[cd8_t_cell]]; the **P2 exhaustion origin** and the Trm half of the immune-typing axis of [[pan_cancer_t_cell_atlas_zheng2021]].
- Companion states of the same atlas: [[cd8_t_exhausted_layn]], [[cd8_t_gzmk_tex_transitional]], [[cd8_t_oxphos_low_tex]], [[cd8_t_tcf7_stem_like_tex]], [[cd8_t_tc17_mait_tcr]], [[cd8_t_nme1_hyperproliferative]], [[cd8_t_isg15]], [[cd4_t_tfh_ifng_th1]].
- Related programs: [[cd8_exhaustion_two_path_trajectory]], [[t_cell_immunotype_c1_c8_tex_trm_axis]], [[potentially_tumor_reactive_t_cell_ptrt_definition]], [[exhaustion_shared_module_tf_igf_niche]].
- Overlapping prior-cohort page: [[cd8_t_trm_znf683]] — both retained; see Distinguishing.
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `cd8_t_trm_znf683_cxcr6` (`Tissue-Resident Memory CD8+ T Cell (Trm, ZNF683+/CXCR6+/ITGAE+)`) into `cd8_t_trm_znf683` with lossless `[rN]` preservation.
