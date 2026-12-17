---
id: opc_regional_patterning_human_fetal
type: cell_identity
granularity: cell_type
title: Fetal OPC Regional Identity Axis (PRRX1/FOXG1 forebrain; EN1/AGMO midbrain; HOXD3/ZNF703 hindbrain; retained in cycling OPCs)
aliases: [Fetal human OPC, Oligodendrocyte precursor cell (human fetal), OPC, PDGFRA+ OLIG1+ OPC, Regional OPC]
cl_id: CL:0002086
parent: oligodendrocyte
confused_with: [cop_committed_oligodendrocyte_precursor_human, glioblast, pre_opc_early_gliogenic, oligodendrocyte]
core_signature:
  rna:
    pos: [PDGFRA, OLIG1, OLIG2, SOX10, CSPG4]
    neg: [ENPP6, MAG, MOG, MBP]
---

# Fetal OPC Regional Identity Axis (Human)

> 人胎脑 OPC：`PDGFRA+ OLIG1+`，**8 簇 / 6,190 cells**。核心可注释性在于**前–后轴（AP）身份在分裂态即已固化**：前脑 `PRRX1/FOXG1`、中脑 `EN1/AGMO`、后脑 `HOXD3/ZNF703` —— 且**cycling OPC 簇同样保留该身份**，说明区域化在**mitotic 之前**就已建立。

## Contexts

### Homo sapiens · Brain (fetal, 5.5–14 p.c.w.)
- **RNA** (`10x Chromium 3' scRNA-seq`, 26 embryos / 1.67M cells): +PDGFRA[r1], +OLIG1[r1], +OLIG2[r1], +SOX10[r1], +CSPG4[r1], -ENPP6[r1], -MAG[r1], -MOG[r1], -MBP[r1]
- **规模**：**8 个 OPC 簇、6,190 cells**[r1] —— 在全 616 簇中占比小但区域结构清晰
- **前–后轴区域 TF（判别轴）**[r1]：
  - **前脑（forebrain）**：+PRRX1, +FOXG1
  - **中脑（midbrain，含 MHB）**：+EN1, +AGMO
  - **后脑（hindbrain）**：+HOXD3, +ZNF703
- **时序（caudal-to-rostral）**：OPC **后脑最先（~6 p.c.w.）**，中脑与前脑约 **8 p.c.w.** 加入[r1]（见 [[radial_glia_to_glioblast_switch_timing_cascade]]）
- **区域身份早于分裂后状态**：**cycling（细胞周期活跃）OPC 簇仍保留 forebrain/hindbrain 身份** —— 即 AP 身份在 post-mitotic 之前建立，不是分化后获得的次生标注[r1]
- **PRRX1 的附加关联**：`PRRX1` 与前脑 OPC 的**静息/低增殖-低迁移**表型相关（前脑 OPC 增殖与迁移程序读数较低）[r1]（见 [[regional_glial_identity_retention_human_fetal]]）
- **下游**：OPC → [[cop_committed_oligodendrocyte_precursor_human]]（`ENPP6+ MAG+`），区域身份在 COP 处**衰减**（非抹除）[r1]
- **跨物种 DEG 保守度（人 vs 小鼠少突谱系，67/211 = 32% 共享）**：保守 `PDGFRA`, `ENPP6`, `MAG`, `BMP4`；**人特异 `RIT2`**（OPC 侧）；**小鼠特异 `Cdo1`**（OPC 侧）与 `Cbln2`（COP 侧）[r1]
- **Spatial** (`EEL FISH` 440-gene, 3 sagittal sections; `10x Visium` 8 sections): 区域 OPC 分配与解剖域映射一致[r1]（见 [[eel_fish_spatial]]）

## Distinguishing

- **vs [[cop_committed_oligodendrocyte_precursor_human]]**：COP 上调 `ENPP6+ MAG+`、区域身份衰减、增殖活性低；OPC 为 `PDGFRA+ OLIG1+`、`-ENPP6/-MAG`、**区域 TF 强保留**且含 cycling 簇[r1]。二者是同一谱系的前后态。
- **vs [[glioblast]]**：glioblast 仍为双能胶质前体（`TNC+ EGFR+ AQP4+ STAT3+` + `OLIG1/2`）；OPC 已承诺少突、`PDGFRA+` 且 `TNC/EGFR` 不再构成门控[r1]。
- **vs [[pre_opc_early_gliogenic]]（小鼠 E12–E13）**：Pre-OPC 以 `Egfr+ Dll1/3/4+ Crlf1+` 判别、物种与窗口均不同；不可互套[r1]。
- **vs [[oligodendrocyte]]（MOL）**：MOL 为 `+MOG/+MBP/+PLP1`；本窗口内**无成熟少突**出现[r1]（见 [[cop_lineage_arrest_myelination_absence_human_fetal]]）。
- **vs 区域 radial glia**：radial glia 的区域身份**强保留**；OPC 保留但**衰减**（区域 TF 读数低于 RG）；两者的区域轴层级不同，禁止直接对齐[r1]。

## Annotation Pitfalls

- **`PDGFRA+` 既可是 OPC 也可是 COP**：本窗口 COP 仍留 `PDGFRA`，须以 `ENPP6/MAG` 上清为界，否则会把 COP 计入 OPC 池[r1]。
- **区域 TF 是「保留」不是「完整」**：OPC 侧 AP TF 信号弱于 radial glia；低信号须读作**衰减**，不得据此判「无区域来源」或「区域身份已抹除」[r1]。
- **不要把 `PRRX1` 当 generic OPC marker**：`PRRX1` 为**前脑** OPC 的语义，且与静息/低增殖相关；跨脑区通用化会造出伪亚型[r1]。
- **cycling OPC 挑簇须带区域语境**：因 cycling 簇保留区域身份，**仅以细胞周期基因定义的 OPC 簇不含区域信息**；按细胞周期注释 OPC 时须同时报区域 TF[r1]。
- **物种差异基因不得互套**：`RIT2`（人 OPC）与 `Cdo1`（小鼠 OPC）为人/鼠各自特异；32% 的 DEG 共享率（67/211）意味着**约 2/3 的差异基因不可跨物种搬运**[r1]。
- **「无成熟少突」的窗口边界**：13–14 p.c.w. 采样不完备、14 p.c.w. 仅 1 例丘脑标本[r1] —— 阴性结论不外推。
- **簇数≠独立类型**：8 个 OPC 簇主要沿**区域 + 细胞周期**两轴切分，不构成 8 个独立 `cell_type`[r1]。
- **解剖来源偏置**：粗解剖会跨越神经解剖边界（作者自陈 caveat），区域 OPC 标签可能含相邻域混合[r1]。

## References

- [r1] Braun, E., Schmitz-Abe, K., Hanchard, R., Cha, E. H., Lee, E., Kang, H., ... & Walsh, C. A. (2023). Comprehensive cell atlas of the first-trimester developing human brain. Science, 382(6667), eadf1226. 10.1126/science.adf1226 | year: 2023 | if: 44.7 | weight: 41.7

## Notes

- 主 context 页：[[braun2023_first_trimester_human_brain_atlas]]；区域保留 feature：[[regional_glial_identity_retention_human_fetal]]。
- **本体借用**：`cl_id = CL:0002086`（glioblast / oligodendrocyte precursor lineage anchor）仅作本体层级锚定；`parent = oligodendrocyte` 表示谱系归属。
- **与小鼠图谱的接口**：[[oligodendrocyte]]（Zeisel 2018, P12–30 小鼠）报告 `OPC` 为**全脑通用单一类型**且区域身份在承诺后丢失；本页人胎儿 OPC 报告**区域身份保留于 cycling 态**。两个陈述**并行保留**，见 `contradictions.md` 条目「OPC 区域身份的物种/时期张力」。
- **点位假说（未验证）**：作者指出部位特异的儿童高级别胶质瘤突变（H3.1 K27M 丘脑/脑桥；H3.3 G34V/R 皮层/纹状体）可能映射到区域胶质程序 —— 属假说，非因果证据。
- 待补：OPC 的蛋白层验证（PDGFRA/Olig1）、区域分类器的单细胞重算、`PRRX1` 与静息/增殖关系的功能实验。