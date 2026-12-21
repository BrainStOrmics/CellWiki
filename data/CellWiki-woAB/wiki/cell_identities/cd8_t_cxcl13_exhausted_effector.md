---
id: cd8_t_cxcl13_exhausted_effector
type: cell_identity
granularity: cell_state
title: CXCL13+ Exhausted-Effector CD8+ T Cell (tumor-reactive; resolves to effector-memory on anti-PD-L1)
aliases:
- CD8-CXCL13
- CD8_T_CXCL13
- t_CD8-CXCL13
- CD8 CXCL13 exhausted-effector
- CXCL13+ exhausted-effector CD8
cl_id: CL:0002054
parent: cd8_t_cell
confused_with:
- cd8_t_exhausted_layn
- cd8_t_precursor_exhausted_texp
- cd8_t_tem_ifng
- cd4_t_cxcl13_th1_tfh_mixed
core_signature:
  rna:
    pos:
    - CXCL13
    - PDCD1
    - TIGIT
    - CTLA4
    - LAG3
    - HAVCR2
    - TOX
    - GZMK
    - ICOS
    neg:
    - CCR7
    - TCF7
    - CD4
  protein:
    pos:
    - CD8A
    - PD-1
  chromatin:
    motifs:
    - CREM
    - RBPJ
    - TBX21
    - EOMES
    - PRDM1
    open:
    - CXCL13_OCR
    - CTLA4_OCR
    - LAYN_OCR
---

# CXCL13+ Exhausted-Effector CD8+ T Cell (tumor-reactive; resolves to effector-memory on anti-PD-L1)

> 肿瘤浸润的 `CXCL13hi PDCD1 TIGIT CTLA4 LAG3 HAVCR2 TOX GZMK+ ICOS` CD8+ T 细胞：功能上是**耗竭-效应态（exhausted-effector）**而非经典 Tem——保留高 `CTLA4/LAYN/LAG3`，并在 PD-L1 阻断 + 紫杉醇治疗后向 effector-memory 程序**解耗竭**；血液中不检出。

## Contexts

### Homo sapiens · Breast (TNBC / baseline, anti-PD-L1 + paclitaxel)
- **RNA** (`10x 5' scRNA-seq + scTCR-seq`): +CXCL13[r1], +PDCD1[r1], +TIGIT[r1], +CTLA4[r1], +LAG3[r1], +HAVCR2[r1], +TOX[r1], +GZMK[r1], +ICOS[r1], -CD4[r1]
- **Compartment restriction**: **仅在肿瘤浸液（`t_` 前缀簇）中检出，血液（`b_`）中缺失** —— 是队列中少数严格肿瘤限制的 CD8 状态[r1]
- **Core co-expression**: `GZMK` 近乎 100% 阳性；约 60% 的细胞同时共表达 `LAG3/PDCD1/TIGIT/CTLA4/TOX`（即真正的「耗竭-效应」共表达核心）[r1]
- **Lineage / precursor**: RNA velocity 与 TCR clonotype sharing 均将 **CD8+ Tem** 指认为肿瘤内前体与近邻状态[r1]
- **Systemic migration index**: 应答者中**血 CD8+ Tem 与本簇的 TCR clonotype 共享显著升高**（migration index 升高）→ 提示 PD-L1 阻断下的全身性应答[r1]
- **Baseline response association (Pi)**: 基线丰度高 → 联合治疗（atezolizumab + paclitaxel）应答良好（见 [[pi_ti_response_index_axis]]）[r1]
- **In situ validation** (`multiplex IF`): 应答者 `CD8A+ PD-1+` 浸润显著升高（**p = 4.8e-06**）[r1]
- **Biomarker**: `CXCL13` 基因签名在队列中达到 **AUC 0.80**（T 细胞侧区分应答/不应答的最强单一签名）；同面板 `VCAM1`/`PDCD1` AUC 0.65，`NMB`/`FKBP5`/`TOX2` AUC 0.55[r1]
- **HLA program**: 高表达 HLA class I 与 class II 基因，提示受 IFN-γ 塑造的抗原呈递活跃表型[r1]

### Homo sapiens · Breast (TNBC / 4 weeks on-treatment, anti-PD-L1 + paclitaxel)
- **RNA** (`pre → post`, 联合应答者):
  - **Up**: +IFNG[r1], +GZMK[r1], +GZMA[r1], +CD44[r1]；TF `TBX21/BHLHE40/BCL6`（low→medium）、`TOX/TOX2/PRDM1/HOPX/ID3/NR4A2-3/HIF1A`（medium→high）；共刺激 `CD28/ICOS/TNFRSF9`；HLA-I/II 与整合素 `ITGB1/ITGA4/ITGA1/ITGAL/ITGAE/ITGB7/ITGAV`；趋化 `CCL3/CCL5/CCL18/CCL20` 与受体 `CXCR4/CCR2/CXCR6/CCR5/CCR1`[r1]
  - **Down**: `HAVCR2`、`LAYN`、`TIGIT`、`LAG3`（high→medium）；`TNFRSF18/IGFLR1/TNFRSF4`（high→low）[r1]
  - **Still low**: `TCF7`、`ID2`、`NR4A1` —— 这三者标记的是**另一条** Tem-post-high 程序，本簇不采纳[r1]
  - **Score shift**: 耗竭评分 **0.70 → 0.55**（`p < 2.2e-16`）；效应记忆评分 **1.00 → 1.35**（`p < 2.2e-16`）[r1]
  - **Pathways**: T cell-mediated cytotoxicity、抗原加工/呈递、IFN-γ signaling 富集[r1]
- **Chromatin** (`scATAC-seq`, 配对 pre/post): pre 期在 `PDCD1/LAG3/CTLA4` 位点已可及；整体染色质与 **CD8+ Tem** 最相似（`IFNG/GZMK/PDCD1` 处共享 OCR），但拥有 **`CXCL13`、`CTLA4`、`LAYN` 位点的独特 OCR** —— 这是与 Tem 分立的关键表观证据[r1]
- **Chromatin dynamics**: post 期 OCR 获得位点 `CD44/CXCR4/KLRG1/XCL2/CST7/ICOS/CD28`；丢失位点 `CREM/MYO7A`[r1]
- **TFBM (footprinting)**: pre 富集 **CREM / RBPJ**；post 富集 **TBX21 / EOMES / PRDM1**（另 post 还见 TBX18/ZNF384/ETV1/MEF2C/RUNX3/GABPA/SPI1/GATA2/GATA6；pre 见 EGR1/2/3、TCF4、KLF6/9、CTCF、EBF1、TFAP2C/B）[r1]
- **Clonal dynamics** (`scTCR-seq`): 本簇与 CD4-CXCL13、Treg 一同呈**克隆扩增**；TCR tracing 显示**既有克隆（pre-existing）与治疗后新浸润克隆同时贡献**（见 [[epigenetic_effector_resolution_tcr_tracing]]）[r1]
- **Treatment contrast**: 紫杉醇**单药**应答者中本簇**下降**；联合治疗后**上升**且高于单药组 → 正向 Ti[r1]

### Homo sapiens · Breast (TNBC / niche, TLS-like aggregate)
- **Spatial / niche** (`CellChat / NicheNet` 预测): 预测的 TLS 样聚集体伙伴为 [[ilc3_il7r_lti_like]]（LTi）、[[b_cell_bfoc_germinal_center_like]]（Bfoc）、[[cdc1_cross_presenting_tnbc]]、[[cd4_t_cxcl13_th1_tfh_mixed]] 与 [[macro_cxcl9_mmp9_proinflammatory]][r1]
- **Proposed circuit**: B 细胞 → CD4-CXCL13 priming → cDC1 → CD8-CXCL13 priming；`CXCL13–CXCR5` 为关键配受体对（见 [[cxcl13_t_bcell_tam_tls_circuit]]）[r1]

### Homo sapiens · Colorectum (CRC / treatment-naive; tumour, normal mucosa, blood)
- **RNA** (`plate-based full-length scRNA-seq + paired TCRαβ`, 10,805 post-QC T cells, 12 patients: 4 MSI-H / 8 MSS): +PDCD1[r2], +HAVCR2[r2], +TBX21[r2], +EOMES[r2], +PRDM1[r2], +BATF[r2], +RBPJ[r2], +TOX[r2], +BHLHE40[r2]；并保留高效应转录本 +IFNG[r2], +GZMB[r2], +GZMH[r2], +PRF1[r2]
- **Cluster label**: 本文的 CD8 TEX 簇（8 个 CD8 簇之一）；原始簇名收入 `aliases`[r2]
- **Compartment restriction**: 按 **STARTRAC-dist / STARTRAC-migr** 判为 **tumour-exclusive** —— 与 blood/normal mucosa 的克隆共享极低，是 8 个 CD8 簇中最严格肿瘤限制的状态（见 [[startrac_lineage_indices]]）[r2]
- **Fate bifurcation**: `Monocle2` + `STARTRAC-tran` 把肿瘤内 **CD8 TEM** 置于分叉点，一支向 **TEMRA**（血/正常粘膜倾向、迁移性最强），另一支即本簇（**TEX**，肿瘤限制、功能失调）。**TEM→TEMRA 与 TEM→TEX 的 TCR clonotype 互斥**，提示 TCR 内在的命运决定而非同一克隆的可塑性（见 [[cd8_tem_fate_bifurcation_tcr_mutual_exclusivity]]）[r2]
- **Proliferation**: 本簇携带**最高的 `MKI67` 高增殖比例**；**79.26%** 的高增殖细胞为克隆性，但 **46 个高增殖克隆型中有 40 个与低增殖细胞共享** → **增殖不是稳定状态标志**，不可用 `MKI67` 划分 TEX 亚态[r2]
- **Transcript vs function decoupling**: 细胞内保留高 `IFNG/GZMB/GZMH/PRF1` 转录本，但文献报告其**离体（ex-vivo）细胞因子释放低下** —— 转录水平不足以推断效应功能（见 Annotation Pitfalls）[r2]
- **IGFLR1**: 本簇为 **IGFLR1** 上调的三个群体之一（另两个为 CXCL13+BHLHE40+ Th1-like CD4 与肿瘤 Treg）；在慢性刺激 CD8 模型（TCS）中 IGFL3 与 TCR 诱导的 `HAVCR2` 有协同（见 [[igflr1_igfl3_costimulatory_axis]]）[r2]
- **Cross-cancer contrast**: 与 HCC 共享 **TEX-rich** 肿瘤表型；**NSCLC 则为 TRM(ZNF683)-rich**，即 TEX 优势并非泛癌普适（见 [[cd8_t_trm_znf683]]）[r2]

## Distinguishing

- **vs [[cd8_t_temra_cx3cr1]]（TEMRA）**: 二者同出肿瘤内 CD8 TEM 这一分叉点，但 **TCR 克隆型互斥**（TEM→TEMRA 与 TEM→TEX 不共享克隆）；TEMRA 为 `S1PR1/S1PR5/ITGB7+ PRF1/GZMB/GZMH+` 且 **`-PDCD1/-HAVCR2`**、STARTRAC-migr 最高；本簇 `+PDCD1/+HAVCR2` 且 tumour-exclusive[r2]。
- **vs [[cd8_t_trm_znf683]]（TRM）**: CRC 中邻接的两个类群是 **CD8_C05-CD6（lamina-propria TRM，CD69+ ITGAE+）** 与 **CD8_C06-CD160（IEL，CD69+ ITGAE+ NK-marker+ SLC4A10+）**；二者为组织驻留、正常粘膜与肿瘤并存，缺少本簇的 `PDCD1/HAVCR2/TOX` 耗竭核心[r2]。
- **vs [[cd8_t_exhausted_layn]]（终末耗竭）**: 本簇同样 `CXCL13+/PDCD1+/LAYN+`，但它是**可解耗竭的 effect 极**——治疗后耗竭评分由 0.70 降至 0.55 且效应记忆评分上升，而 CRC/NSCLC 队列中的 `Tex-LAYN` 被描述为**不可逆终点**（velocity 推断，[r1] of that page）。二者不可互换：本簇的疗效方向是**正向**（高基线预测应答），`cd8_t_exhausted_layn` 的 Ti 为**负**。差异可能来自治疗背景（PD-L1 阻断 + 紫杉醇）与组织（乳腺 vs 结直肠/肺）[r1]。
- **vs [[cd8_t_tem_ifng]]（Tem）**: 染色质整体最相似，但本簇保留高 `CTLA4/PDCD1/LAYN/LAG3` 且存在 `CXCL13/CTLA4/LAYN` 独特 OCR；Tem 则 `TCF7/NR4A1/ID2` 相对可检出、`CTLA4/LAYN` 低[r1]。
- **vs [[cd8_t_precursor_exhausted_texp]]**: Texp 以 `GZMK` 高、抑制性分子低为特征，本簇为 `PDCD1/CTLA4/HAVCR2/LAYN`-high 的效应-耗竭共表达；本簇为其下游效应极（非前体）[r1]。
- **vs [[cd4_t_cxcl13_th1_tfh_mixed]]**: 两者共享 `CXCL13/PDCD1/TIGIT/ICOS` 程序且同为肿瘤限制、克隆扩增；以 `+CD8A/+CD8B` 与 `+CD4/-CD8A/-CD8B` 分开[r1]。
- **vs [[cd4_treg]]**: Treg 亦 `CTLA4/TIGIT/ICOS`-hi 且克隆扩增，但 `+FOXP3/+IL2RA` 且 `-CD8A`[r1]。
- **「exhausted-effector」而非「Tem」**: 判据是①治疗后耗竭/效应记忆评分的**反向迁移**（0.70→0.55 与 1.00→1.35），②scATAC 的 `CXCL13/CTLA4/LAYN` 独特峰[r1]。

## Annotation Pitfalls

- **`CXCL13` dropout**: 10x 5′ 中 `CXCL13` 为低丰度转录本，单细胞阴性 call 不足以降级本簇；应以 `+PDCD1/+TIGIT/+CTLA4/+LAG3/+GZMK` 的共表达面板为主，必要时用 MetaCell 式聚合[r1]。
- **`CD4` / `CD8A` 双缺失**: 5′ scRNA 中两者均有 dropout；CD4/CD8 分派须以 `-CD4` 与 `+CD8A/+CD8B` 双向确认[r1]。
- **scATAC 深度**: 30,758 免疫细胞 / 19,615 T 细胞的 scATAC 覆盖**仅 5 个样本**（含配对 pre/post），OCR 与 TFBM 结论的样本量远小于 scRNA 部分，属探索性表观证据[r1]。
- **`CD8A+PD-1+` IF 不等于本簇**: 同一抗体组合也计入其他 PD-1+ CD8 状态；p=4.8e-06 是**应答者富集**而非本簇特异性定量[r1]。
- **AUC 0.80 为基因签名而非单基因**: `CXCL13` 签名（含相关联基因）的判别力不能直接等同于单基因 `CXCL13` 的 AUC；报告须注明签名的基因集[r1]。
- **TCR tracing 的克隆性 ≠ 抗原特异性**: 克隆扩增与 TCR clonotype 共享是肿瘤反应性的**代理指标**，论文未做体外抗原特异性验证[r1]。
- **时间点与响应定义**: 仅一个 4 周 on-treatment 时间点；疗效于 8 周判定；类固醇预处理为混杂因素[r1]。
- **紫杉醇主导效应无法完全剥离**: 所有应答者均接受紫杉醇底药，「联合 vs 单药」差异解释须同时考虑两药[r1]。
- **与 `cd8_t_exhausted_layn` 的标签冲突**: `CD8-CXCL13` / `CD8-Tex-CXCL13` 一类簇名在多个队列中复用于不同极性结论的状态；不得仅用簇名锚定身份，须连同本页 `[r1]` 的治疗背景与极性一起读[r1]。
- **`MKI67` 不能划分 TEX 亚态（`[r2]` 直接证据）**: CRC 队列中 46 个 `MKI67` 高增殖克隆型里有 40 个与低增殖细胞共享克隆 —— 高/低增殖 TEX 在转录组上不可分，别把「增殖 TEX」当成独立亚型[r2]。
- **`CXCL13` 不是 Zhang 2018 的 TEX 定义基因**: 该队列 TEX 的定义轴是 `PDCD1/HAVCR2` + `TBX21/EOMES/PRDM1/BATF/RBPJ/TOX/BHLHE40`；本页 `CXCL13`-锚定来自乳腺癌队列[r1]，跨队列复用簇名时须注明锚定基因的来源队列[r2]。
- **全长板式 scRNA-seq 的定量不可与 10x 直接比较**: `[r2]` 为 plate-based 全长测序（~1.25×10⁶ uniquely mapped read pairs/cell），转录本检出灵敏度高于 10x 3′/5′；跨队列比较 `IFNG/GZMB` 等低丰度效应本或 `CXCL13` 的检出率前须先做平台校正[r2]。
- **TCR 共享推断是相关性而非直接谱系追踪**: `STARTRAC-tran` 的「状态转变」由共享克隆型推算，论文作者自陈为 correlative、非真实 lineage tracing；本文亦未做体外抗原特异性或功能验证[r2]。
- **ex-vivo 功能数据与转录本不一致**: 保留的 `IFNG/GZMB/GZMH/PRF1` 高表达与报告的低离体细胞因子释放并存，本页不得以转录本单独主张「仍有完整效应功能」，反之亦不得据离体缺陷断言转录本为假[r2]。
- **分簇稳健性 ≠ 状态边界稳健性**: 20 个簇经多种聚类算法、降采样与不同 signature 基因集复现，但 TEX 与 TEM 之间的边界高度依赖整合与聚类参数，跨队列比较须回到 marker 而非簇号[r2]。

## References

- [r1] Zhang, Y., et al. (2021). Single-cell analyses reveal key immune cell subsets associated with response to PD-L1 blockade in triple-negative breast cancer. Cancer Cell. 10.1016/j.ccell.2021.09.010 | year: 2021 | if: 48.8 | weight: 46.3
- [r2] Zhang, L., et al. (2018). Lineage tracking reveals dynamic relationships of T cells in colorectal cancer. Nature. 10.1038/s41586-018-0694-x | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- 谱系挂接：[[cd8_t_cell]]；队列语境 [[tnbc_pd_l1_paclitaxel_zhang2021]]（`[r1]`）、[[crc_t_cell_lineage_tracking_zhang2018]]（`[r2]`）。
- `[r2]` 侧关联页：[[startrac_lineage_indices]]（dist/migr/tran 的判定口径）、[[cd8_tem_fate_bifurcation_tcr_mutual_exclusivity]]（TEM→TEMRA vs TEM→TEX 互斥分叉）、[[igflr1_igfl3_costimulatory_axis]]（IGFLR1 在三群体中共上调）、[[cd8_t_trm_znf683]]（NSCLC 的 TRM-rich 对照）。
- 关联程序/特征页：[[epigenetic_effector_resolution_tcr_tracing]]（耗竭→效应记忆解耗竭 + clonal revival）、[[cxcl13_t_bcell_tam_tls_circuit]]（TLS 样环路）、[[pi_ti_response_index_axis]]（Pi/Ti 框架）、[[paired_scrna_scatac_sc_tcr_tnbc]]（配对多组学方法学）。
- 与 [[cd8_t_exhausted_layn]] 的极性冲突（正向 vs 负向疗效关联）已登记于 `contradictions.md`，两说并存，须连同治疗背景与组织类型一并阅读。