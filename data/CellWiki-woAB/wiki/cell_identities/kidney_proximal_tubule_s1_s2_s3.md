---
id: kidney_proximal_tubule_s1_s2_s3
type: cell_identity
granularity: cell_type
title: Kidney Proximal Tubule Cell (S1/S2/S3; Slc17a3+ Slc51a+ Slc16a9+ Slc34a1+; CKD & plasma-metabolite GWAS)
aliases:
- Proximal tubule cell
- PCT
- Proximal convoluted tubule
- PST
- Proximal straight tubule
- Cluster 3 (Park 2018)
- S1
- S2
- S3
- Cluster 9 (Ransick 2019 female S3)
- Cluster 9m (Ransick 2019 male S3)
- kidney_proximal_tubule_pct_pst_chromatin_segments
- Proximal Tubule Segment-Restricted States — PCT (SLC5A2/SGLT2-hi, S1/S2) vs PST (SLC5A1/SGLT1-hi, S3) resolved by snATAC
- PT segment states
- PT_PCT
- PT_PST
- LRP2+ PT segment subtypes
cl_id: CL:0000236
parent: kidney_tubule_epithelial_cell
confused_with:
- kidney_dct_slc12a3_wnk
- kidney_loop_of_henle_slc12a1
- kidney_podocyte_nphs1_nphs2
- kidney_proximal_tubule_vcam1_kim1_injured
core_signature:
  rna:
    pos:
    - Slc17a3
    - Slc51a
    - Slc16a9
    - Slc34a1
    - LRP2
    - SLC5A2
    - SLC5A1
    neg:
    - Slc12a3
    - Slc12a1
    - Aqp2
    - Nphs2
  chromatin:
    open:
    - PCT_segment_DARs
    - PST_segment_DARs
---

# Kidney Proximal Tubule Cell (S1/S2/S3; Slc17a3+ Slc51a+ Slc16a9+ Slc34a1+)

> 小鼠肾皮质**主要小管群**（本文 cluster 3）：门控为四个**溶质转运体** —— `Slc17a3`（尿酸/有机阴离子）、`Slc51a`（胆汁酸）、`Slc16a9`（肉碱）、`Slc34a1`（钠-磷酸共转运）[r1]。本文对该簇进一步做了 S1/S2/S3 与 **PCT（曲部）vs PST（直部）**的亚聚类，且**疾病遗传信号密集落在这里**：CKD、血浆代谢物与肾结石的复杂性状信号均富集于近端小管，而非足细胞或集合管[r1]。

## Contexts

### Mus musculus · Kidney (healthy adult, normal — whole-kidney droplet scRNA-seq)
- **RNA** (`scRNA`, 10x droplet, whole kidney; 7 male mice, 43,745 post-QC cells): +Slc17a3[r1], +Slc51a[r1], +Slc16a9[r1], +Slc34a1[r1] —— 均为**溶质转运体**，对应近端小管的尿酸/阴离子、胆汁酸、肉碱与磷酸重吸收功能
- **Subclustering** (`S1/S2/S3`, PCT vs PST, fig. S7): 该簇按**节段位置**（proximal convoluted vs proximal straight）分出亚群，即近端小管内部存在轴向分带；PCT/PST 的划分沿**同一簇内的连续节段轴**，不是独立细胞类型[r1]
- **Lineage reporter** (`Cdh16Cre-mTmG`): 小管上皮谱系报告阳性（本文 fig. S10 的谱系几何），与 clusters 2–5 的小管簇同源（**后肾间充质来源**）—— 见 [[kidney_tubule_epithelial_cell]]、[[park2018_mouse_kidney_scrna_atlas]][r1]
- **Cross-species anchor** (`rat bulk segment RNA-seq`, fig. S8): 本文以**大鼠分段 bulk RNA-seq** 作外部对照，验证簇的**节段身份**（而非仅依赖小鼠单细胞标记）[r1]
- **Disease-gene specificity** (`Mendelian`, Fig. 2): 单基因**肾小管酸中毒**基因限于 [[kidney_intercalated_cell_atp6v1b1]]、单基因**血压**基因限于 [[kidney_dct_slc12a3_wnk]] 与 [[kidney_principal_cell_aqp2]]、单基因**蛋白尿**基因限于 [[kidney_podocyte_nphs1_nphs2]] —— 近端小管**不是**这些孟德尔性状的承载细胞[r1]
- **Complex traits** (`GWAS`, 直系同源基因集细胞类型富集): **CKD、血浆代谢物、肾结石/肾石病**的 GWAS 信号富集于近端小管[r1] —— 与单基因性状的「足细胞/集合管」归属形成对照
- **Metabolic/stress reading** (`mitochondrial gene content`, fig. S2–S3): 高线粒体基因含量的细胞与**溶质转运程序**相关（即能量需求高的节段），**不是**应激/损伤伪影；本文明确排除了「线粒体含量驱动聚类」的解释[r1] —— 近端小管是这一现象的主要承载区室

### Mus musculus · Kidney (healthy adult, anatomy-guided scRNA-seq with sex stratification)
- **RNA** (`scRNA`, 10x Chromium, anatomy-guided dissection; 2 male + 2 female C57BL/6J, 31,265 post-QC cells): PT resolved into S1 (+Spp2, +Slc5a2), S1-S2 (+Slc34a1), S2 (+Slc34a1), S3 (+Aqp1, +Slc22a7)[r2]
- **Segment markers** (`RNAscope` validated): S1 defined by `Spp2`/`Slc5a2`; S1-S2 and S2 by `Slc34a1`; S3 by `Aqp1`/`Slc22a7`[r2]
- **Sex dimorphism S2**: Male-restricted +Cyp2e1; Female-restricted +Cyp4a14; broader sex-biased programs include `Slc22a6`, `Slc22a8`, `Fmo5`, `Agt`, `Hsd17b2`[r2]
- **Sex dimorphism S3 (highest disparity in kidney)**: Female S3 (Cluster 9) enriched for +Slc7a12, +Prlr, +Dio1, +Ttr, +Akr1c18, +Gm4450, +Spp1, +Rdh16, +Lrp2, +Cubn; higher `Ar`/`Ghr`, lower `Esr1` vs male. Male S3 (Cluster 9m) defined by +Cyp7b1[r2] → see [[kidney_pt_sexual_dimorphism_metabolic_transport]]
- **Male S3 underrepresentation**: Male S3 cells severely underrepresented (~10% of expected frequency) due to ischemia/stress-induced death during dissociation[r2] → see [[kidney_male_s3_ischemia_stress_vulnerability]]
- **Dissociation protocol**: Psychrophilic-protease modified protocol reduced but did not eliminate stress signatures; male S3 vulnerability is intrinsic[r2] → see [[psychrophilic_protease_dissociation_protocol]]

<!-- merged from kidney_proximal_tubule_pct_pst_chromatin_segments -->
### Homo sapiens · Kidney (healthy adult cortex)
- **Chromatin** (`snATAC`, 10x v1; 27,034 核, 214,890 peaks; Harmony 整合 + Signac): PT 区室（`LRP2+`）在**可及性层**进一步分为 **PCT** 与 **PST** 两个亚群，以节段特异 **DARs** 支撑[r3]
- **RNA** (`snRNA`, 10x 5′ v2 + pre-mRNA GTF; 19,985 核): 成熟的 S1/S2 vs S3 判别基因仍被检出 —— PCT: `SLC5A2`(SGLT2)-hi[r3]；PST: `SLC5A1`(SGLT1)-hi[r3]；泛 PT: `LRP2`[r3]
- **Modality gap** (`snRNA` vs `snATAC`): 仅在 snRNA 聚类中 **PCT 与 PST 不被分开**；两者的分离来自 snATAC 的染色质差异，**不是**表达层差异 —— 这是本页最重要的读法[r3]
- **Label transfer** (`Seurat`, snRNA → snATAC, 97% 置信阈值): PT 大群标签可稳定转移；节段级细分依靠 snATAC 自身聚类（见 [[paired_snrna_snatac_label_transfer_harmony_kidney]]）[r3]
- **Gene activity** (`Gene Activity Matrix`, gene body + 2 kb upstream TSS): 节段 DARs 可为相应节段基因活性加分，但因该矩阵是粗略代理，**不可**替代表达量做定量比较[r3]
- **Sample scope**: 仅**皮质**（5 例健康供体 50–62 岁）；PST 的**髓质段**（外髓）未被采样[r3]

## Distinguishing

- **vs [[kidney_dct_slc12a3_wnk]]**: DCT 由 `Slc12a3`（噻嗪敏感 Na-Cl 共转运体）+ `Wnk4`/`Wnk1`/`Klhl3` 定义；本页 `-Slc12a3`[r1]。不得用 `Slc12a1`/`Slc12a3` 判读近端小管。
- **vs [[kidney_loop_of_henle_slc12a1]]**: 髓袢升支以 `Slc12a1`（Na/K/2Cl）定义，与本页 `-Slc12a1` 互斥[r1]。
- **vs [[kidney_collecting_duct_cell]] 系（PC/IC/CD-Trans）**: 集合管为**输尿管芽来源**（clusters 6–8），本页为**后肾间充质来源**（clusters 2–5）；本页 `-Aqp2`、`-Atp6v1b1`[r1]。不得以「都是肾小管上皮」为由合并。
- **vs [[kidney_podocyte_nphs1_nphs2]]**: 足细胞为肾小球脏层上皮（`Nphs1`/`Nphs2`/`Cdkn1c`/`Bcam`）；本页不表达[r1]。注意 `Slc34a1` 在本文中作为本簇判别标记使用。
- **四个 marker 的分工陷阱**: `Slc17a3`/`Slc51a`/`Slc16a9`/`Slc34a1` 的极性都与**转运底物**绑定（尿酸/胆汁酸/肉碱/磷酸）—— 在低深度数据里任一 marker 单阳不足以定簇，本文以四者**共富集**定义 cluster 3[r1]。
- **S3 sex dimorphism as distinguishing axis**: Male S3 (`Cyp7b1+`) vs Female S3 (`Slc7a12+`/`Prlr+`/`Dio1+`) represent the highest sexual disparity among all nephron segments; sex must be recorded when annotating S3[r2].

<!-- merged from kidney_proximal_tubule_pct_pst_chromatin_segments -->
- **vs [[kidney_proximal_tubule_vcam1_kim1_injured]]**: PCT/PST 是**解剖节段**轴（由染色质 DARs 定义）；PT_VCAM1 是**损伤/去分化**轴（`VCAM1+ HAVCR1+`，`HNF4A` low，`RELA` motif 高）[r3]。两者**正交**：本页两个亚群都保留成熟转运程序，PT_VCAM1 则丢失 `SLC5A12`/`SLC4A4`。引用时不得把「PST」当「损伤态」。
- **vs [[kidney_proximal_tubule_s1_s2_s3]]**: 上级页源自小鼠全肾 scRNA-seq，其 S1/S2/S3 与 PCT/PST 为**同一簇内的亚聚类（subclustering）**、未作为独立细胞类型发布；本页在人源 snATAC 中以**独立节段簇**形式出现，故单独立页。跨物种对齐尚未做[r3]。
- **vs [[kidney_loop_of_henle_slc12a1]] / [[kidney_dct_slc12a3_wnk]]**: 均为 `SLC12A1`/`SLC12A3` 阳性节段；本页 `-SLC12A1`/`-SLC12A3`/`-AQP2`。PT 泛标记 `LRP2`(megalin) 可作节段外排除。
- **`SLC5A2` vs `SLC5A1` 配对陷阱**: 二者是**同一功能（Na-葡萄糖共转运）的两个旁系同源基因**、极性相反地对应 PCT(S1/S2) 与 PST(S3)；单凭任一基因的 drop-out 不能断言节段身份，需以 snATAC 的节段 DARs 或双基因相对比值判读[r3]。

## References

- [r1] Park, J., Shrestha, R., Qiu, C., Kato, J. A., Xu, L., Lake, B., Huang, H., Mak, M., Knecht, A. L., Polak, L., Debnath, J., Gross, B., & Susztak, K. (2018). Single-cell transcriptomics of the mouse kidney reveals potential cellular targets of kidney disease. Science, 360(6390), 758-763. 10.1126/science.aar2131 | year: 2018 | if: 44.7 | weight: 40.7
- [r2] Ransick, A., Lindström, N. O., Chen, J., Zhu, Q., Guo, L., Alvarado, G. F., Kim, J., White, Z. S., O'Dea, K., Wilmot, B., Kesselman, C., McMahon, J. A., & McMahon, A. P. (2019). Single-Cell Profiling Reveals Sex, Lineage, and Regional Diversity in the Mouse Kidney. Developmental Cell, 51(3), 399-413.e7. 10.1016/j.devcel.2019.10.005 | year: 2019 | if: 10.7 | weight: 7.2
- [r3] Muto, Y., Wilson, P. C., Wu, H., Waikar, S. S., & Humphreys, B. D. (2021). Single cell transcriptional and chromatin accessibility profiling redefine cellular heterogeneity in the adult human kidney. Nature Communications, 12(1), 2190. 10.1038/s41467-021-22368-w | year: 2021 | if: 14.7 | weight: 12.2

## Notes

- **粒度为 `cell_type`**：本文的 S1/S2/S3 与 PCT/PST 是**同一簇内的节段亚群**（subclustering，fig. S7），未作为独立细胞类型发布 —— 故本页不拆子页；若后续文献给出可复现的 S1/S2/S3 判别面板，再以 `parent: kidney_proximal_tubule_s1_s2_s3` 建 `cell_state`。
- **本页为何重要（疾病归属）**：本文的核心方法论是把**健康图谱**当作「疾病基因作用细胞」的坐标系。近端小管是**复杂性状**（CKD、血浆代谢物、肾结石）信号的归属细胞，而**单基因**肾小管酸中毒/血压/蛋白尿则分别归到 IC、DCT/PC、足细胞[r1]。汇总见 [[monogenic_kidney_disease_celltype_specificity]]。
- **线粒体读法警示**：本文用两段再分析（fig. S2–S3）反驳了「高线粒体 = 受损/应激细胞」的常见读法，指出其与**溶质转运**程序相关；本簇是能量需求高的节段，凡以线粒体比例作 QC 剔除时**不得**直接等同于「去除损伤细胞」[r1]。
- **忠实度声明**：`core_signature` 只收录本文明确给出的四个判别基因；`neg` 项来自本图集的簇间分离。
- **技术 caveat**：7 只雄性小鼠、单一稳态时间点，无雌性/年龄/品系对照；全肾悬液对**体大脆弱**的近端小管细胞存在捕获偏置[r1]。
- **Ransick 2019 adds sex dimension**: [r2] includes both sexes and reveals S3 as the most sexually dimorphic segment; male S3 underrepresentation is a biological vulnerability (ischemia/stress-induced death), not merely technical artifact. Segment markers (`Spp2`, `Slc5a2`, `Slc34a1`, `Aqp1`, `Slc22a7`) are orthogonal to [r1]'s solute transporter panel and provide finer axial resolution.
- **Cross-study concordance**: Both [r1] and [r2] place PT in the nephron (metanephric mesenchyme) lineage; [r2] adds psychrophilic-protease dissociation and RNAscope validation but confirms [r1]'s core transporter signature.

<!-- merged from kidney_proximal_tubule_pct_pst_chromatin_segments -->
- **粒度选择**：`granularity: cell_type` + `parent: kidney_proximal_tubule_s1_s2_s3` —— 节段被作者作为独立簇发布（非「簇内亚聚类」），故不标 `cell_state`；`cl_id: CL:0002306` 为**本体层级借用**（不表示存在 PCT/PST 专属 CL 术语）。
- **`core_signature` 忠实度**：`LRP2`/`SLC5A2`/`SLC5A1` 三项均在正文有 [r3] 支撑；`chromatin.open` 项以「节段 DARs」概括，因原论文未在本文引用中给出可复现的具体 peak 坐标清单 —— 引用 DAR 数值前须回原文核对。
- **「可分辨」≠「表达相同」**：作者并未主张 PCT/PST 在 RNA 上完全不可分，而是 **snRNA 聚类未将其分为独立亚群**；采用 `SLC5A1`/`SLC5A2` 时须注意核内 pre-mRNA 捕获与 drop-out。
- **采样限制**：仅皮质 ⇒ PST 的**外髓/髓质 S3** 段不在本图谱内；「PST 无髓质标记」不能由此推出。稀有节段的开峰（peak calling）在低细胞数下功效受限（作者自陈）[r3]。
- **相关页**：[[muto2021_adult_human_kidney_snrna_snatac]]（图谱 context）· [[paired_snrna_snatac_label_transfer_harmony_kidney]]（标签转移/整合工作流）· [[cicero_ccan_gex_decoupling_genehancer_overlap]]（可及性与表达解耦）
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `kidney_proximal_tubule_pct_pst_chromatin_segments` (`Proximal Tubule Segment-Restricted States — PCT (SLC5A2/SGLT2-hi, S1/S2) vs PST (SLC5A1/SGLT1-hi, S3) resolved by snATAC`) into `kidney_proximal_tubule_s1_s2_s3` with lossless `[rN]` preservation.
