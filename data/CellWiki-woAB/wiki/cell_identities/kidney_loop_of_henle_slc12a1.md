---
id: kidney_loop_of_henle_slc12a1
type: cell_identity
granularity: cell_type
title: Ascending Loop of Henle Cell (Slc12a1+ Na/K/2Cl cotransporter; Bartter type 1)
aliases: [Loop of Henle cell, Thick ascending limb cell, TAL, Ascending limb of loop of Henle, DLH cluster (Park 2018 stromal/vascular subcluster 1), Slc12a1+ kidney tubule cell, Thin ascending limb (tAL), Cluster 15 (Ransick 2019 tAL), Cluster 13 (Ransick 2019 cortical short-loop tDL)]
cl_id: CL:0002306
parent: kidney_tubule_epithelial_cell
confused_with: [kidney_dct_slc12a3_wnk, kidney_proximal_tubule_s1_s2_s3, kidney_collecting_duct_cell]
core_signature:
  rna:   { pos: [Slc12a1, Umod, Cldn16], neg: [Slc12a3, Aqp2, Slc17a3] }
---

# Ascending Loop of Henle Cell (Slc12a1+)

> 髓袢升支（thick ascending limb）上皮：`Slc12a1`（NKCC2, Na-K-2Cl 共转运体）为其判别基因[r1]。该转运体是**巴特综合征 1 型（Bartter type 1）**的致病基因，故本细胞类型是「孟德尔失盐性低钾碱中毒」的细胞靶点。属**后肾间充质来源**肾单位上皮（[[kidney_tubule_epithelial_cell]]，簇 2–5）。

## Contexts

### Mus musculus · Kidney (adult, healthy male)
- **RNA** (`scRNA`, droplet 10x, whole-kidney; 43,745 post-QC cells / 7 male mice): +Slc12a1[r1]（NB: 本页唯一由本文直接给出的判别基因）; 泛上皮 +Cdh16[r1], +Krt8[r1]；排除 -Pecam1[r1], -Ptprc[r1]
- **Segment cross-check** (大鼠微解剖分段 bulk RNA-seq 相关, fig. S8): 本簇与**髓袢升支**解剖分段 bulk 谱相关，支持分段指派[r1]
- **Lineage validation** (`Cdh16Cre-mTmG` reporter, fig. S10): 与簇 2–5 一同落在肾小管上皮报告区间内[r1]
- **Lineage geometry**: 与 PT、DCT 同属后肾间充质来源簇（2–5），与输尿管芽来源的集合管簇（6–8）**平行分支**而不嵌套[r1]
- **Subcluster note（descending limb）**: 本文把**髓袢降支（DLH）**作为一个簇放在**基质/血管亚聚类（subcluster 1）**内，与内皮/壁细胞同亚簇；因髓袢细段与血管在组织解离时紧密缠绕，属**亚聚类归属差异**而非独立谱系，判读时不得据此认为 DLH 是内皮/基质类型[r1]
- **Mitochondrial note** (fig. S2–S3): 本谱系为高耗能转运节段，高线粒体基因比例与**溶质转运程序**耦合，不应判为应激/低质量[r1]

### Mus musculus · Kidney (healthy adult, anatomy-guided scRNA-seq with temporal lineage tracing)
- **RNA** (`scRNA`, 10x Chromium, anatomy-guided; 2M+2F C57BL/6J, 31,265 cells): LoH bifurcated into **juxtamedullary** (early-formed, Wnt4-CRE E15.5 tdT+) and **cortical** (late-formed, Wnt4 P2/Gdf15-CRE tdT+) architectures with zero overlap[r2] → see [[kidney_loh_juxtamedullary_vs_cortical_temporal_specification]]
- **Juxtamedullary long loop states**: Outer stripe S3 (+Aqp1, +Slc7a13) → Inner stripe tDL (+Aqp1, +Fst, Cluster 17) → Medullary transition (Cluster 12: +Aqp1/+Slc39a8-high → Cluster 6: +Aqp1/+Slc39a8-low → Clusters 4/14: -Aqp1/+Sptssb) → Thin ascending limb tAL (+Clcnka, +Sptssb, +Crlf1, Cluster 15)[r2]
- **Cortical short loop states**: Short-loop tDL (-Aqp1, -Fst, +Gdf15, +Corin, Cluster 13; enriched TFs: +Id1, +Id3, +Foxc1, +E2f2; signaling: +Jag1, +Spry1, +Fstl1) → Inner stripe transition (+Slc14a2)[r2]
- **Corin disease link**: `Corin` restricted to late-forming cortical LoH (Cluster 13); human GWAS variants linked to hypertension/preeclampsia[r2] → see [[kidney_corin_cortical_loh_hypertension_link]]
- **Lineage validation**: Juxtamedullary loops labeled by Wnt4-CRE-ERTM at E15.5; cortical loops by Wnt4-CRE at P2 or Gdf15-CRE-ERTM; confirmed by RNAscope[r2] → see [[genetic_lineage_tracing_cre_reporter_kidney]]

## Distinguishing

- **vs [[kidney_dct_slc12a3_wnk]]**: 同属后肾间充质来源，但判别轴清晰互斥 —— 髓袢升支 `Slc12a1`+ / `Slc12a3`−；DCT `Slc12a3`+（噻嗪敏感 Na-Cl 共转运体）/ `Slc12a1`−[r1]。本文用以分离这两簇的正是 `Slc12a1` 与 `Slc12a3` 的单基因门控。
- **vs [[kidney_proximal_tubule_s1_s2_s3]]**: PT（簇 3）以 `Slc17a3`/`Slc51a`/`Slc16a9`/`Slc34a1` 判别，`-Slc12a1`[r1]。
- **vs [[kidney_collecting_duct_cell]]**: 集合管为输尿管芽来源，`Aqp2`+/`Atp6v1b1`+，`-Slc12a1`；两者在全肾层次聚类中分列两支[r1]。
- **DLH 亚聚类陷阱（本文内部）**: 髓袢降支簇被归入**基质/血管亚聚类 1**，与本页（升支）的归簇不同；同一「髓袢」语义下两段来源不同簇位——引用时必须说明是**降支**还是**升支**，不得用 `Slc12a1` 同时代表两段[r1]。
- **疾病基因读法**: `Slc12a1` 的孟德尔表型（Bartter 1 型）归属**本页**；同文的孟德尔血压基因集落在 DCT（`Wnk4`/`Wnk1`/`Klhl3`/`Slc12a3`）与 PC（`Nr3c2`/`Scnn1b`/`Scnn1g`/`Hsd11b2`），本页不得挪用 → 见 [[monogenic_kidney_disease_celltype_specificity]]。
- **Juxtamedullary vs cortical LoH are non-overlapping**: [r2] proves via temporal lineage tracing that these are developmentally distinct populations; cortical short-loop tDL (`Gdf15+`/`Corin+`) must not be confused with juxtamedullary long-loop tDL (`Fst+`/`Aqp1+`). Both are `-Slc12a1` (descending/thin ascending), but only TAL expresses `Slc12a1`.
- **tAL marker expansion**: [r2] adds `Sptssb` and `Crlf1` to the thin ascending limb signature alongside `Clcnka`; these markers distinguish tAL from the adjacent descending-to-ascending transition zone (Clusters 4/14, `Sptssb+`/`Clcnka-`).

## References

- [r1] Park, J., Shrestha, R., Qiu, C., Kato, J. A., Xu, L., Lake, B. B., ... & Susztak, K. (2018). Single-cell transcriptomics of the mouse kidney reveals potential cellular targets of kidney disease. Science, 360(6390), 758-763. 10.1126/science.aar2131 | year: 2018 | if: 44.7 | weight: 40.7
- [r2] Ransick, A., Lindström, N. O., Chen, J., Zhu, Q., Guo, L., Alvarado, G. F., Kim, J., White, Z. S., O'Dea, K., Wilmot, B., Kesselman, C., McMahon, J. A., & McMahon, A. P. (2019). Single-Cell Profiling Reveals Sex, Lineage, and Regional Diversity in the Mouse Kidney. Developmental Cell, 51(3), 399-413.e7. 10.1016/j.devcel.2019.10.005 | year: 2019 | if: 10.7 | weight: 7.2

## Notes

- **命名去除论文前缀**：Park 2018 的簇编号与「DLH cluster」标签已收入 `aliases`；跨论文通用名取「ascending loop of Henle / thick ascending limb cell」，本体术语借用 `CL:0002306`。
- **粒度选择**：`granularity: cell_type` + `parent: kidney_tubule_epithelial_cell`；本文**未**把 TAL 进一步分为髓质型/皮质型亚态（不同于部分后续图谱），故未建 `cell_state` 子页。
- **`core_signature` 忠实度**：本文只给出 `Slc12a1` 一个判别基因[r1]，`Umod`/`Cldn16` 等为**领域通用 augment**（未出现在本文正文），故不作为本文证据引用；凡引用须另立文献。
- **未覆盖内容**：本文无 DLH 的细胞类型页（DLH 仅出现在基质/血管亚聚类 1 的描述中），亦未对人源平行验证；跨物种搬运 `SLC12A1` 门控时须回到人肾图谱核对。
- **不要与 CKD 关联混写**：本文的复杂性状富集（CKD / 血浆代谢物 / 肾结石 → 近端小管）出自 PT，**不是**本页；见 [[kidney_proximal_tubule_s1_s2_s3]]。
- **Ransick 2019 resolves LoH heterogeneity**: [r1] treated LoH as a single cluster; [r2] reveals extensive substructure (juxtamedullary vs cortical, multiple transitional states) via temporal lineage tracing. The `Slc12a1` marker remains valid for TAL but does not capture the full LoH diversity now documented.
- **Granularity note**: Given [r2]'s resolution of distinct juxtamedullary/cortical architectures and multiple transitional states, future updates may warrant splitting into `cell_state` subpages under this `cell_type` parent. Currently retained as single page since both studies agree on `Slc12a1` as the defining TAL marker.