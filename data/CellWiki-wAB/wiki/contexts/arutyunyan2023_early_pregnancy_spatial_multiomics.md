---
id: arutyunyan2023_early_pregnancy_spatial_multiomics
type: context
title: First-Trimester Human Maternal–Fetal Interface Spatial Multiomics Atlas (Arutyunyan 2023)
species: Homo sapiens
tissue: Maternal–Fetal Interface (Placenta + Decidua + Myometrium)
uberon_id: null
aliases: [Arutyunyan 2023, early pregnancy spatial multiomics, maternal-fetal interface spatial multiomics, 5-13 PCW implantation site atlas, ME1-ME5 microenvironments]
conditions: [normal, first_trimester, 5-13_pcw]
---

# First-Trimester Human Maternal–Fetal Interface Spatial Multiomics Atlas (Arutyunyan 2023)

> 人类**妊娠早期母–胎界面**的首个**空间多组学**图谱（**18 例供体，5–13 受孕后周 / post-conception weeks, PCW**）：**snRNA-seq**（单核转录组普查）＋ **10x Multiome**（同核 paired RNA+ATAC）＋ **Visium 空间转录组**（含 **cell2location** 去卷积）＋ **多重 smFISH / IHC** 原位验证[r1]。
> 6–9 PCW 取**全层植入位点**（placental villi → cell column / trophoblast shell → decidua → myometrium），从而把「**绒毛→柱→蜕膜→肌层→螺旋动脉**」的完整侵袭轴一次覆盖；组织被切分为 **5 个解剖微环境（ME1–ME5）**，作为本页 `## Spatial Compartments` 的主干[r1]。
> 本页是该文的**空间分区 / 候选细胞先验池 / 群体变化**基准页；所有该文 `cell_identity` 与 `feature` 页均以此为上下文基准。

## Spatial Compartments

> 五个微环境（**ME1–ME5**）由解剖定位而非转录簇定义；同一细胞状态可跨微环境出现，因此 ME 标签**不是**细胞身份[r1]。

- **ME1 · Placental villi（胎盘绒毛）**
  - 祖细胞层：[[villous_cytotrophoblast_egfr_nrp2_met]]（`TP63+ CDH1+ BCAM+ LGR5+ L1TD1+`）[r1]
  - 合体路线：[[vct_fusing_syncytial_intermediate]]（`GREM2-hi`，融合中间态）→ [[syncytiotrophoblast]]（`CYP19A1+ MFSD2A+`）[r1]
  - 绒毛基质/免疫：胎盘成纤维细胞、Hofbauer 细胞（**胎儿**来源，SNP 拆分判定）[r1]
- **ME2 · Trophoblast shell / cell columns（滋养层壳 · 细胞柱）**
  - 柱内增殖态：[[vct_cell_column_cytotrophoblast]]（`NOTCH1+ ITGB6+ ITGA2+ LPCAT1+ CDH5+`）[r1]
  - 柱远端：[[extravillous_trophoblast_proliferative_evt1]]（EVT-1，`JAG1/HES4` Notch + `GATA6`）[r1]
  - 锚定绒毛尖端：[[extravillous_trophoblast_distal_evt2]]（EVT-2，侵袭分叉点）[r1]
- **ME3 · Decidual invasion front（蜕膜侵袭前沿）**
  - 间质侵袭：[[interstitial_evt_invasion_front]]（iEVT，`PLAC8+ SERPINE1/2+ ASCL2+ GATA3+ NFKBIZ+`）[r1]
  - 母体免疫：蜕膜 NK 细胞（`CSF1` 源）、蜕膜巨噬细胞分化态 **dM1**（`EREG+ IL1B+`）/ **dM2**（`FOLR2+ CD14-hi`）[r1]
  - 配体–受体轴：[[maternal_decidual_myeloid_trophoblast_crosstalk]] [r1]
- **ME4 · Decidual–myometrial border（蜕膜–肌层交界）**
  - 融合巨细胞：[[placental_bed_giant_cell_fused_myometrial]]（GC，`RAC1+ PRG2+ PAPPA+ AOC1+ EFNB1+ JAM2+`；多核）[r1]
  - 母体侧：内层肌层平滑肌 **μSMC**（`EPHB1+ EPHB4+`）[r1]
  - 迁移/融合轴：[[giant_cell_fusion_myometrial_migration_efnb1_ephb_axis]] [r1]
- **ME5 · Spiral arteries（螺旋动脉）**
  - 腔内/内皮置换态：[[endovascular_evt_spiral_artery]]（eEVT，`NCAM1+ GGT1+ MMP12+ FLT4+ HMGA2+`）[r1]
  - 血管周母体状态：[[decidual_perivascular_pv1_aoc3]]（`AOC3-hi MYH11-hi FNDC1-hi NTRK2-hi`）与 [[decidual_perivascular_pv1_steap4_ephb6]]（`STEAP4-hi EPHB6-hi LZTS1-hi`）；另有 `MMP11-hi` 的 **PV2**[r1]
  - 重塑交叉对话：[[spiral_artery_remodeling_crosstalk_axes]] [r1]

### Spatial Compartments — 技术层说明
- **Visium + cell2location**：Visium 斑点（spot）为**多细胞**读数，细胞类型比例由 **cell2location** 贝叶斯去卷积给出；ME 之间的**细胞比例差**是去卷积层结论，**不是**逐细胞定位[r1]。
- **smFISH/IHC**：对去卷积/轨迹推断出的关键状态做**原位正交验证**（如 `NCAM1` 在 eEVT、`EFNB1` 在 GC、`CSF1`/`CSF1R` 与 `CXCL16`/`CXCR6` 邻接）[r1]。
- **StOrder**：以 **PAGA** 图 + **空间高斯过程**把轨迹排布到空间坐标，用于把分化顺序读成「沿 ME 的空间推进」[r1]。

## Cell Roster

### normal (5–13 PCW, first trimester)
- **Trophoblast — villous（胎儿来源）**
  - [[villous_cytotrophoblast_egfr_nrp2_met]]（VCT / VCT-p；共同祖细胞，分叉为合体路线与侵袭路线）[r1]
  - [[vct_fusing_syncytial_intermediate]]（VCT-fusing；`GREM2-hi` + ERV 融合基因）[r1]
  - [[syncytiotrophoblast]]（SCT；核内捕获为主）[r1]
- **Trophoblast — invasive（胎儿来源）**
  - [[vct_cell_column_cytotrophoblast]]（VCT-CCC）[r1]
  - [[extravillous_trophoblast_proliferative_evt1]]（EVT-1）[r1]
  - [[extravillous_trophoblast_distal_evt2]]（EVT-2；**iEVT vs eEVT 的分子分叉点**）[r1]
  - [[interstitial_evt_invasion_front]]（iEVT）[r1]
  - [[placental_bed_giant_cell_fused_myometrial]]（GC）[r1]
  - [[endovascular_evt_spiral_artery]]（eEVT）[r1]
  - 本图谱另记一个**未获空间独立支撑**的推测态 `isEVT`（特化间质样 EVT），其与 iEVT 的差别仅来自转录/染色质层 → 见 [[evt_bifurcation_evt2_ievt_eevt_isevt_trajectory]] [r1]
- **Maternal — perivascular / mural（螺旋动脉壁）**
  - [[decidual_perivascular_pv1_aoc3]]、[[decidual_perivascular_pv1_steap4_ephb6]]（PV1 的两个状态；本库按 `cell_state` 挂 [[smooth_muscle_cell]]）[r1]
  - **PV2-MMP11**（`MMP11-hi`；与 PV1 共 `MYH11/MYH9/TAGLN` 骨架）[r1]
  - **μSMC**（内层肌层，`EPHB1+ EPHB4+`）[r1]
- **Maternal — decidual immune**
  - **dNK**：`CSF1` 高表达，为 EVT-2 `CSF1R` 的配体源；`PVR` 受体端为 `TIGIT`/`CD96`[r1]
  - **decidual macrophage dM1**（`EREG+ IL1B+`，`CXCL16+ CD14+` 亚群）与 **dM2**（`FOLR2+ CD14-hi`）[r1]
- **Placental (fetal) immune**：Hofbauer 细胞 / 胎盘巨噬细胞（SNP 拆分判为胎儿来源）[r1]

### Group-level deltas（跨 ME）
- **增殖→非增殖的切换**：细胞柱（ME2 近端）为 `MKI67+` 增殖态；`EVT-2` 起增殖基因**下调**，ME3 的 iEVT 与 ME5 的 eEVT 均为**非增殖**状态[r1]
- **Wnt 下行**：VCT 的 `WLS`/`TNIK`/`LGR5` 在 VCT-CCC 与 EVT-1 中降低；iEVT 的 `AXIN2` **低**（Wnt 抑制），与 ME3 的 `TGFB1/TGFBR1/2` 高表达并置[r1]
- **NOTCH 上行**：ME2（VCT-CCC → EVT-1）与 ME5（eEVT）的 `JAG1`/`NOTCH` 通路处于**活化**态；eEVT 同时呈 **TGFβ 低**的对照极性[r1]
- **干扰素态**：GC（ME4）出现 `IFNAR1/IFNAR2` + `IFI27-hi` 的 **I 型 IFN 程序**[r1]
- **配体–受体程序的空间梯度**：`CSF1`(dNK)→`CSF1R`(EVT-2)、`CXCL16`(dM1)→`CXCR6`(iEVT)、`EFNB1`(iEVT/GC)→`EPHB6`(PV1-STEAP4) / `EPHB1,EPHB4`(μSMC)、`PTPRS/NTN4`(iEVT)→`NTRK2/3`(PV1) 均按 ME 方向排列[r1]
- **缺失的信号**：GC 相对 iEVT **下调 `CXCR6`/`CSF1R`**，即母体髓系趋化轴在肌层端被关闭[r1]

## Annotation Pitfalls

- **ME 标签 ≠ 细胞身份**：ME1–ME5 是**解剖微环境**，一个 ME 内含多种细胞；把「ME3」当作 iEVT 的同义词、或用 ME 编号当细胞类型聚类标签（如 `m08_`/`s02_` 式编号）都会污染下游注释[r1]
- **PCW ≠ 孕周（gw）**：本图谱按 **受孕后周（5–13 PCW）** 记；与 Vento-Tormo 2018 的 **6–14 gw（末次月经起算）** 存在约 2 周的记账差，**跨图谱比对样本时相必须先换算**（见 [[ventotormo2018_early_maternal_fetal_interface_atlas]]）[r1]
- **核内捕获 vs 胞浆捕获**：本图谱的 snRNA-seq 通路对**胞浆/短寿命转录本**检出偏低，SCT 的 `CGB`/`CSH1` 与 EVT 的 `HLA-G` 属高风险区；`snRNA-seq`/`multiome` 中的阴性**不得**直接当排除门控（见 [[snrna_seq]]、[[multiome_10x]]）[r1]
- **SCT 只在核内被捕获**：合体是多核共胞质，单核注释读的是**核**内容；不要把「SCT 簇的 `CGB` 表达量」读成单个合体细胞的转录输出[r1]
- **多核 GC 的单核读数**：GC 是融合多核体，snRNA-seq 得到的是**单个核**而非单个细胞；`IFNAR1/2`、`EFNB1` 等是核内转录本层结论，蛋白/形态层由 smFISH/多核形态佐证[r1]
- **去卷积层 ≠ 定位层**：`cell2location` 给出的是 spot 级比例估计；「某状态位于 ME4」需要 smFISH/IHC 的原位证据，不可只引去卷积分数[r1]
- **latent factor 的技术因子**：MEFISTO（MOFA2）联合 RNA+ATAC 得到的因子中，作者**显式把 F5 判为技术性因子并排除**；不得把 F5 当生物学程序引用（见 [[foxm1_notch1_axis_vct_to_cell_column_transition]]）[r1]
- **配体–受体是预测**：全部 `CellPhoneDB v4` 条目为**计算预测**；本图谱以 smFISH 验证了其中少数（`CSF1–CSF1R`、`CXCL16–CXCR6`、`NCAM1`、`EFNB1`），**其余仍属预测**（见 [[cellphonedb_ligand_receptor_interaction]]）[r1]
- **体外模型缺两个终末态**：原代滋养层类器官（PTO）与滋养层干细胞（TSC）**不能**生成 GC 与 eEVT，「体外未见」不得读作「体内不存在」——见 [[organoid_tsc_model_benchmark_limits_gc_eevt_absent]] [r1]
- **母–胎遗传来源**：iEVT/eEVT/GC 均为**胎儿**来源，dNK/巨噬细胞/PV/μSMC 为**母体**来源；跨这一边界直接做 LR 配对时必须显式标注来源方向[r1]

## References

- [r1] Arutyunyan, A., Roberts, K., Troulé, K., Wong, F. C. K., Prigmore, E., Hoo, R., ... & Vento-Tormo, R. (2023). Spatial multiomics map of trophoblast development in early pregnancy. Nature, 616(7955), 143-151. 10.1038/s41586-023-05869-0 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **样本构成**：18 例供体；6–9 PCW 的**全层植入位点**用于覆盖完整侵袭轴；另含 5–13 PCW 区间的样本用于时相覆盖[r1]。
- **模态分工**：snRNA-seq（细胞状态普查）｜10x Multiome（同核 RNA+ATAC，用于**染色质层**支撑状态转变）｜Visium（空间）｜smFISH/IHC（原位正交）｜MEFISTO（跨模态因子分解）｜StOrder（PAGA + 空间高斯过程）｜cell2location（去卷积）[r1]
- **本页不做的事**：不抄写单细胞 marker 表（门控归各 `cell_identity` 页）；不把 `CellPhoneDB v4` 打分读作功能证据；不把 ME 编号当细胞身份。
- **特征页索引**：[[foxm1_notch1_axis_vct_to_cell_column_transition]]、[[evt_bifurcation_evt2_ievt_eevt_isevt_trajectory]]、[[spiral_artery_remodeling_crosstalk_axes]]、[[maternal_decidual_myeloid_trophoblast_crosstalk]]、[[giant_cell_fusion_myometrial_migration_efnb1_ephb_axis]]、[[organoid_tsc_model_benchmark_limits_gc_eevt_absent]]、[[evt_hlag_hla_nonclassical_immune_evasion_profile]]。
- **上游图谱对照**：[[ventotormo2018_early_maternal_fetal_interface_atlas]]（2018，单细胞无空间；本页为其**空间多组学**续作）。两者对同一生物学对象的**命名体系不同**（2018: `dEVT`；本图谱: `iEVT`/`eEVT`/`GC`），跨引时须写明体系。