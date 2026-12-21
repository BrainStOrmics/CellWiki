---
id: ventotormo2018_early_maternal_fetal_interface_atlas
type: context
title: Early Human Maternal–Fetal Interface Atlas (Vento-Tormo 2018) — Decidua, First-Trimester Placenta, Matched PBMC
species: Homo sapiens
tissue: Maternal–Fetal Interface (Decidua + Placenta)
uberon_id: null
aliases: [Vento-Tormo 2018, early maternal-fetal interface atlas, first-trimester decidua atlas, 6-14 gw decidua, dNK atlas]
conditions: [normal, first_trimester, 6-14_gw]
---

# Early Human Maternal–Fetal Interface Atlas (Vento-Tormo 2018)

> 人类**妊娠早期（6–14 孕周, gw）母–胎界面**单细胞图谱：~70,000 个细胞，来自 **11 例蜕膜**（成分含 decidua compacta / spongiosa / basalis）、**5 例妊娠早期胎盘**（绒毛, villous）与 **6 例匹配外周血 PBMC**（母体循环对照）；平台为 **10x Genomics Chromium 3′ scRNA-seq**（普查）＋ **Smart-seq2**（全长，用于稀有与免疫关键群体）[r1]。
> 本页是 2018 年该图谱的**空间分区 / 候选细胞先验池 / 群体变化**首选上下文页；所有该文的 `cell_identity` 页均以此为上下文基准。

## Spatial Compartments

- **Decidua basalis**（蜕膜基底层 · 母胎交界核心）
  - 侵入前沿：[[decidual_extravillous_trophoblast_hlag_pdl1]]（HLA-G-hi, PD-L1-hi IHC 确认于 basalis）[r1]
  - 免疫浸润：[[decidual_nk_cell_dnk1_kir_lilrb1]]（KIR2DL1+ dNK1 原位与 HLA-G+ EVT 物理接触）、[[decidual_nk_cell_dnk2_anxa1_xcl1]]、[[decidual_nk_cell_dnk3_cd160_klrb1_ccl5]] [r1]
- **Decidua compacta**（致密层）
  - [[decidual_stromal_ds2_ds3_dkk1_igfbp1_prl]]：dS2 / dS3 的主要定居层；dS3（`PRL+ CYP11A1-hi`）在 compacta 中比例高于 spongiosa，构成蜕膜化梯度读数[r1]
- **Decidua spongiosa**（海绵层 · 腺体丰富）
  - [[decidual_stromal_ds1_acta2_dkk1_spongiosa]]：位于**腺体之间**，`PRL− IGFBP1−`，与 dS2/dS3 的判别依赖解剖位置而非单一 marker[r1]
  - 腺体上皮（gland）为 **CD73 (NT5E)+** 来源，参与 [[dnk_cd39_cd73_adenosine_atp_axis]] [r1]
- **螺旋动脉平滑肌中膜（spiral artery media）**
  - [[perivascular_pv1_mcam_acta2]]（`MGP+ MCAM-hi`）与 [[perivascular_pv2_mmp11_acta2]]（`MGP+ MMP11-hi`），IHC/smFISH 定位于螺旋动脉中膜；二者为 `ANGPT1`/`VEGFA` 来源[r1]
- **Villous placenta（绒毛）**
  - 绒毛核心：[[villous_cytotrophoblast_egfr_nrp2_met]] → 分化末端 [[syncytiotrophoblast]]；[[placental_maternal_macrophage_m3_monocyte_derived]]（`CD14+ S100A9+ CD163+ CD68+ CSF1R+`）位于绒毛内并被报告并入合体[r1]
  - 配体来源空间轴：Hofbauer 细胞 → `HBEGF`、胎盘成纤维细胞亚群 → `PGF` 与 `HGF`，作用于 VCT 的 `EGFR`/`NRP2`/`MET`[r1]
- **Matched maternal PBMC**（6 例）
  - 母体循环对照，用于判定蜕膜免疫群的**组织驻留性**（如 dNK 的 `CD49a (ITGA1)` + `CD9` 共表达）[r1]

## Cell Roster

### normal (6–14 gw, first trimester)
- **Trophoblast lineage（胎儿来源）**
  - [[villous_cytotrophoblast_egfr_nrp2_met]]（胎盘绒毛，增殖性祖细胞；分叉为 SCT vs EVT）[r1]
  - [[syncytiotrophoblast]]（绒毛轨迹末端，营养/气体交换合体）[r1]
  - [[decidual_extravillous_trophoblast_hlag_pdl1]]（侵入轨迹末端，蜕膜定植）[r1]
- **Decidual immune — NK (~70% of first-trimester decidual immune cells)**
  - [[decidual_nk_cell_dnk1_kir_lilrb1]]（`ENTPD1(CD39)+ CYP26A1+ B4GALNT1+ LILRB1+`；最高 KIR 谱）[r1]
  - [[decidual_nk_cell_dnk2_anxa1_xcl1]]（`ANXA1+ ITGB2+`，`XCL1-hi`）[r1]
  - [[decidual_nk_cell_dnk3_cd160_klrb1_ccl5]]（`CD160+ KLRB1+ ITGAE+ ITGB2+ IL7R−`，`XCL1/CCL5-hi`）[r1]
  - 三群共有：`+ITGA1(CD49a)`、`+CD9`（组织驻留）；均无实质 `VEGFA`/`IFNG` 表达[r1]
- **Decidual immune — T / myeloid / DC**
  - 蜕膜 CD8 T（TCR 重建显示**克隆扩增**，但 `PDCD1(PD-1)` 共表达提示局部活化受抑）[r1]
  - 蜕膜巨噬细胞（含 **IL10+** 亚群）；其受体 `IL10R` 见于 EVT、内皮、基质与髓系[r1]
  - **cDC1 相对 cDC2 比例扩增**；两群均为 `XCL1→XCR1` 轴受体端[r1]
- **Decidual stroma / perivascular**
  - [[decidual_stromal_ds1_acta2_dkk1_spongiosa]]（`ACTA2+ TAGLN+ DKK1+ PRL− IGFBP1−`）[r1]
  - [[decidual_stromal_ds2_ds3_dkk1_igfbp1_prl]]（`DKK1+ IGFBP1+ IGFBP2+ IGFBP6+`；dS3 `PRL+ CYP11A1-hi`）[r1]
  - [[perivascular_pv1_mcam_acta2]]、[[perivascular_pv2_mmp11_acta2]] [r1]
- **Placental myeloid**
  - [[placental_maternal_macrophage_m3_monocyte_derived]]（`CD14+ S100A9+ CD163+ CD68+ CSF1R+`）[r1]

### Group-level deltas
- **Decidual stromal gradient**：dS3（`PRL+ CYP11A1-hi`）**compacta > spongiosa**；dS1 富集于 spongiosa 的**腺体间**位置 —— 分层差异是解剖层依赖的，跨全蜕膜平均会抹掉该梯度[r1]
- **dNK 内部受体不对称**：HLA-E 受体 `KLRC1 (NKG2A)` / `KLRC2 (NKG2C)` / `KLRC3 (NKG2E)` 表达于 dNK1 与 dNK2，**不见于 dNK3**；`LILRB1` 为 dNK1 独有[r1]
- **Checkpoint 输出端**：dS2/dS3 高表达 `LGALS9`（→ dNK 上的 `HAVCR2/TIM3`）与 `CLEC2D`（→ dNK 上的 `KLRB1`）[r1]
- **临床关联**：**LILRB1+ dNK 比例降低**与低出生体重及子痫前期相关，支持「首次妊娠对 dNK1 进行 priming 是正常胎盘形成所必需」的模型（关联性证据，非因果）[r1]

## Annotation Pitfalls

- **母–胎遗传学拆分是前置条件**：本图谱以**配对母体/胎儿基因组 DNA 的 SNP** 比对拆分每个细胞的遗传来源。母体白细胞侵入胎盘、胎儿滋养层侵入蜕膜，因此**不拆 SNP 即注释必错**。凡引用本数据集的胎盘髓系/蜕膜滋养层归属，必须携带该拆分声明[r1]
- **`VEGFA`/`IFNG` 的体外–体内冲突**：本数据 in vivo 显示 dNK **无可实质检出的 `VEGFA`/`IFNG`**，与数十年 IL-2/IL-15 体外培养 dNK 的细胞因子结论相左。**禁止**以培养条件下调/上调的细胞因子程序反向注释本图谱的 dNK（见 [[dnk_cd39_cd73_adenosine_atp_axis]]）[r1]
- **KIR 定量需等位特异参考**：KIR 位点高度同源且超多态，Smart-seq2 全长读长须以 **KIRid**（供体特异 KIR 等位参考）映射，标准比对会跨位点错配 → 见 [[cellphonedb_ligand_receptor_interaction]] 之外的 KIR 专项限制；**禁止**用通用基因级计数直接读 dNK1 的 KIR 谱[r1]
- **配体–受体结论是计算预测**：`CSF1→CSF1R`、`XCL1→XCR1`、`CCL5→CCR1`、`TIGIT–PVR` 等均由 [[cellphonedb_ligand_receptor_interaction]] 的 **label-shuffled 置换检验**给出，属**统计学显著性**而非功能性结合；须以 IHC/smFISH/流式正交验证（本图谱已在 6 例蜕膜做流式、在 parietis/basalis 连续切片做多重 smFISH）[r1]
- **蜕膜层不可混算**：compacta / spongiosa / basalis 取材不同，比例差异（尤其 dS3、dS1）应按时序解剖层分层报告[r1]
- **Smart-seq2 与 10x 通道不可互替**：KIR 谱、`PCDH` 类高同源家族与 LILRB1 等依赖全长；`CD49a`/`CD39`/`CD103`/`KIR2DL1` 的分群确认走流式，而非 droplet 计数[r1]
- **EVT 的 HLA 表型必须整体读**：`HLA-A`/`HLA-B` 缺失 + MHC-II 缺失 + 保留 `HLA-G`/`HLA-E`/多态 `HLA-C` 是一个**整体门控组合**，单独以 `HLA-G+` 或单独以 `HLA-A−` 判 EVT 都会误纳（见 [[evt_hlag_hla_nonclassical_immune_evasion_profile]]）[r1]
- **Hofbauer 细胞与 M3 的命名歧义**：本图谱把胎盘 CD14+/S100A9+/CD163+ 簇记为 **M3**，同时在 VCT 分化叙事中以 **Hofbauer 细胞** 作为 `HBEGF` 来源。二者的**遗传来源（母 vs 胎）归属在文中不一致**，本库暂按上下文页所载「母体单核来源」记账，**已登记冲突**（见 `contradictions.md`），引用时须显式说明所用遗传学归属[r1]

## References

- [r1] Vento-Tormo, R., Efremova, M., Botting, R. A., Turco, M. Y., Vento-Tormo, M., Meyer, K. B., ... & Teichmann, S. A. (2018). Single-cell reconstruction of the early maternal–fetal interface in humans. Nature, 563(7731), 347-353. 10.1038/s41586-018-0698-6 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **样本构成**：11 例蜕膜（6–14 gw，含 compacta / spongiosa / basalis）+ 5 例妊娠早期胎盘（绒毛）+ 6 例匹配 PBMC；~70,000 细胞[r1]。
- **双平台**：10x Chromium 3′（普查）＋ Smart-seq2（全长；用于稀有群体、KIR 映射与配受体打分的高置信输入端）[r1]。
- **正交验证手段**：IHC、**多重 smFISH（parietis/basalis 连续切片）**、流式（6 例蜕膜）、**Giemsa 形态**（dNK 胞质颗粒计数：dNK1 颗粒最多；granule 含量 `KIR+ > KIR−`）[r1]。
- **方法学工具**：[[cellphonedb_ligand_receptor_interaction]]（配体–受体推断）＋ KIRid（供体特异 KIR 等位参考）＋ SNP 母胎去混[r1]。
- **本页不做的事**：不抄写单细胞 marker 表（marker 门控归各自 `cell_identity` 页）；不把 CellPhoneDB 打分读作功能证据。
- **下游特征页**：[[evt_hlag_hla_nonclassical_immune_evasion_profile]]、[[dnk_cd39_cd73_adenosine_atp_axis]]。