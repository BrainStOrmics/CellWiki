---
id: hepatocyte_lsec_cozonation_scavenger_module
type: feature
feature_kind: program
title: Hepatocyte–LSEC Co-Zonation Axis (41% hepatocyte / 67% LSEC genes zonated; co-zonated scavenger-uptake module)
aliases: [LSEC co-zonation, hepatocyte zonation axis, co-zonated scavenger-uptake module, portocentral zonation program]
modalities: [rna]
key_cells: [hepatocyte, lssec_clec4g_lyve1]
---

# Hepatocyte–LSEC Co-Zonation Axis

> 肝小叶沿 **portal triad → periportal → midzonal → central** 轴的分带不是细微梯度，而是两种主要细胞**转录组身份的主要构成**：[[hepatocyte]] 有 **41%（1,384/3,395）** 表达基因显著 zonated（BH-ANOVA P<0.01），[[lssec_clec4g_lyve1]] 有 **67%（806/1,198）** genes zonated [r1]。二者在中央/中带共享一套**共分带（co-zonated）的 scavenger-receptor 配体结合/摄取程序** [r1]。
>
> **小鼠一侧的独立证实（种子发现）**：在 [[halpern2017_mouse_liver_zonation_spatial_reconstruction]] 中，smFISH 地标 + MARS-seq 的空间重建把肝细胞放到 **9 层门管–中央坐标轴** 上，报告 **7,277 个表达肝基因中 3,496 个（~50%）显著 zonated**（Kruskal–Wallis q<0.2）——约为此前估计的 **10 倍**，且**多为分级（graded）而非二元** [r2]。即：分带不是身份的边角修饰，而是肝转录组的**主体组织原则**。

## Composition / Mapping

- **矩阵**：`ZonationSOM` 二维自组织映射（SOM）对 zonation 打分，配合 **diffusion pseudotime** 沿门管–中央轴排序；zonated 定义为 BH-ANOVA P<0.01 [r1]。
- **Periportal 极（[[hepatocyte]]）**：`ALB`, `PCK1`, `CPS1` 达峰 [r1]
- **Midzonal → Central 极（[[hepatocyte]]）**：`CYP1A2`, `CYP2E1`；中央限定 `GLUL` [r1]
- **Central/midzonal 极（[[lssec_clec4g_lyve1]]）**：`FCN3`, `CLEC4G`（同群另记 `LYVE1`）[r1]
- **跨谱系耦合**：scavenger-receptor 的**配体结合与摄取**程序在**中带 LSEC 与中带 hepatocyte 之间共分带** [r1] —— 由共享 zonated 基因读出**推断**的功能协作（转录组层面的相关性证据，非直接功能实验）。
- **小鼠 9 层坐标（[[halpern2017_mouse_liver_zonation_spatial_reconstruction]]）** [r2]：
  - **层 1（pericentral）**：`Glul`, `Cyp2e1` 达峰 [r2]
  - **层 6 → 门管端（periportal）**：`Ass1`, `Asl`, `Alb`, `Cyp2f2` 达峰 [r2]
  - **中间层（mid-lobule）**：非单调类基因峰值 —— `Hamp`/`Hamp2`, `Igfbp2`, `Mup3`, `Cyp8b1` [r2]（见 [[liver_nonmonotonic_midlobule_zonation_program]]）
  - **pericentral 极 vs periportal 极**：前者富集外源物代谢、谷胱甘肽、胆酸合成、蛋白酶体；后者富集氧化磷酸化、补体/凝血级联、糖异生-尿素生成 [r2]（见 [[liver_pathway_level_zonation_kegg]]）
  - **zonation 的随机性控制**：`Ass1` 与 `Glul` 在单细胞中**互斥**，用作解离纯度对照，避免把双体读作「中间层」细胞 [r2]

## Cross-modal Behavior

- **仅 RNA（mCEL-Seq2）**：本轴的定量全部来自 plate-based 全转录本 scRNA-seq [r1]。
- **排序 / 连续性**：zonation 是**连续量**，不是离散簇；任何把 [[hepatocyte]] 硬切成「periportal 簇 / central 簇」的注释都会损失该轴信息 [r1]。
- **跨模态**：本文**无蛋白/空间层**验证（无 CITE-seq、无原位空间定量）；zonation 的蛋白与空间定位须由外部肝脏空间转录组/IHC 补充 [r1]。
- **小鼠补充（smFISH + MARS-seq 融合）**：[[halpern2017_mouse_liver_zonation_spatial_reconstruction]] 用 **6 个 smFISH 地标**（`Glul`/`Cyp2e1` pericentral；`Ass1`/`Asl`/`Alb`/`Cyp2f2` periportal）为每个 MARS-seq 细胞推断 **9 层坐标**，再以 **20 个额外 smFISH 基因**做预测–实测对照验证（见 [[smfish_single_molecule_rna_fish_landmarks]]、[[mfphosphor_landmark_positional_registration_scrnaseq_smfish]]）[r2]。
- **表达量跨度**：zonated 基因跨越 **>4 个数量级**，含低表达的 pericentral `Axin2` 与 periportal `Sox9` —— 阈值法（高表达才判 zonation）会系统漏掉低丰度调控基因 [r2]。
- **蛋白层**：仅对 `Cyp8b1` 做了 anti-Cyp8b1 IHC 验证（sc-23515, 1:50, FFPE, citrate pH 6），其余均为 RNA 层 [r2]。

## Specificity & Pitfalls

- **不要当作 marker 组合**：本页是**程序/轴**，非单基因 marker；使用时应以 zonation score 或 `ALB/PCK1/CPS1` ↔ `CYP1A2/GLUL` / `FCN3/CLEC4G` 两端的**反向组合**判定位置，而非单基因 [r1]。
- **批次 ≠ zonation**：新鲜与冻存细胞共聚时 zonation 结构保留；但解离偏好（periportal/central 细胞脆弱度差异）可在比例上制造假梯度 [r1]。
- **富集分选打破比例**：LSEC 需富集分选才能回收，「hepatocyte:LSEC 比例」在本图谱中不可作组织学推断 [r1]。
- **跨谱系耦合为推断**：co-zonation 只说明两谱系共享一组 zonated 基因；「LSEC 与 hepatocyte 协同完成 scavenger 底物清除」是**基于共享配体结合/摄取的解读**，需功能实验确认 [r1]。
- **两个数据集不可合并计数**：人肝 mCEL-Seq2 的「hepatocyte 41% / LSEC 67%」按**细胞类型各自**统计表达基因 [r1]；小鼠的「50%（3,496/7,277）」是**泛肝表达基因**口径 [r2]。物种、平台与分母均不同，严禁把两个百分比相减或互证。
- **~2/3 未被已知信号解释**：小鼠 3,496 个 zonated 基因中 **2,314** 个无法用 Wnt / 缺氧 / Ras / 垂体激素四轴解释，提示存在未鉴定形态发生素或组合调控；不要把「已解释」的 1/3 当作机制全景 [r2]。
- **禁食态限定**：小鼠 zonation 曲线全部在**禁食**动物上测得；人侧供体为无慢性肝病的切除边缘（未控进食状态）[r1,r2]。
- **9 层是概率推断坐标**：层坐标由地标表达的概率似然得出，重建准确度在 **6 个地标处饱和**；地标 zonation 的**跨度**比层内细胞间变异更影响可靠性 [r2]。不得把它当组织学实测距离。

## References

- [r1] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., Pessaux, P., Baumert, T. F., & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. | year: 2019 | if: 50.5 | weight: 47
- [r2] Halpern, K. B., Shenhav, R., Matcovitch-Natan, O., Toth, B., Lemze, D., Golan, M., Massasa, E. E., Bayd, R., Landen, S., Moor, A. E., Brand, L., Itzkovitz, S., & Amit, I. (2017). Single-cell spatial reconstruction reveals global division of labour in the mammalian liver. Nature, 542(7641), 352-356. 10.1038/nature21065 | year: 2017 | if: 50.5 | weight: 46

## Notes

- 相关细胞页：[[hepatocyte]]、[[lssec_clec4g_lyve1]]；相关 context：[[aizarani2019_human_liver_atlas]]、[[halpern2017_mouse_liver_zonation_spatial_reconstruction]]。
- **HCC 扰动**：[[hepatocellular_carcinoma_cell_akr1b10_il32]] 丢失 periportal `CPS1` 与通用 hepatocyte 代谢签名，提示 zonation 结构在肿瘤中被整体抹平 [r1]。
- **小鼠侧同轴证据的边界**：Halpern 2017 重建的是**肝细胞**的 9 层坐标，非实质群（内皮、Kupffer）**未获层坐标**；因此小鼠侧的「hepatocyte–LSEC co-zonation」是**跨图谱推论**（人图谱的共分带程序 [r1] + 小鼠的 EC 来源 Wnt 场 [r2]），尚无同一样本内的双谱系共坐标实测。
- **上游驱动**：pericentral endothelial cells 分泌的 Wnt 形态素场定义了小叶的**反向极性轴**（APC-KO 上调基因中位层 = 1；下调基因中位层 = 6）[r2]，见 [[liver_pericentral_wnt_morphogen_field_ec_source]]、[[liver_zonation_gene_set_wnt_hypoxia_ras_pituitary]]。