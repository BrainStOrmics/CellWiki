---
id: cop_committed_oligodendrocyte_precursor_human
type: cell_identity
granularity: cell_type
title: Committed Oligodendrocyte Precursor (COP; ENPP6+ MAG+; hindbrain-predominant, from 6 p.c.w.; lineage-arrested 5.5–14 p.c.w.)
aliases: [COP, Committed oligodendrocyte precursor, Committed oligodendrocyte progenitor, Human fetal COP, ENPP6+ MAG+ COP]
cl_id: CL:0002453
parent: oligodendrocyte
confused_with: [opc_regional_patterning_human_fetal, oligodendrocyte, pre_opc_early_gliogenic]
core_signature:
  rna:
    pos: [ENPP6, MAG, BMPER, PDGFRA, SOX10]
    neg: [MOG, MBP, MOBP]
---

# Committed Oligodendrocyte Precursor (Human Fetal, COP)

> 人类胎脑少突胶质谱系的 **committed 下游态**：`ENPP6+ MAG+` 但 **`MOG/MBP/MOBP` 阴性**。在 5.5–14 p.c.w. 窗口内**可见 COP 累积却无成熟髓鞘化少突胶质细胞**——即世系在 COP 处**停滞（lineage-arrested）**。

## Contexts

### Homo sapiens · Brain (fetal, 5.5–14 p.c.w.)
- **RNA** (`10x Chromium 3' scRNA-seq`, 26 embryos / 1.67M cells): +ENPP6[r1], +MAG[r1], +BMPER[r1], +PDGFRA[r1], +SOX10[r1], -MOG[r1], -MBP[r1], -MOBP[r1]
- **出现时间与区域偏向**：自 **6 p.c.w.** 起出现，**后脑（hindbrain）为主**；与 OPC 的 hindbrain-first 出现（~6 p.c.w.）同步，中脑/前脑侧随后才加入 口径[r1]
- **世系停滞（关键观察）**：5.5–14 p.c.w. 全窗口内 **未观察到成熟少突胶质细胞**（无 `MOG/MBP/MOBP`-hi、有髓鞘化表型的簇）；COP 在此窗口**停滞**于 committed 前体阶段，而非继续推进到 NFOL/MOL[r1]
- **上游入口**：COP 在图谱中是 **OPC（`PDGFRA+ OLIG1+`，8 簇 / 6,190 cells）→ COP** 的连续状态；COP 保留 `PDGFRA` 但上调 `ENPP6/MAG`[r1]（见 [[opc_regional_patterning_human_fetal]]）
- **区域身份保留**：COP 亦检出前–后轴（AP）TF 残留（`FOXG1`/`EN1`/`HOXD3` 类），但强度弱于 OPC；区域身份在 committed 之后**衰减而非消失**[r1]
- **人类特异标记 `BMPER`**：`BMPER` 为 **人 COP 富集、小鼠侧对应为 `Cbln2`** 的物种差异基因[r1]；`BMPER` 是 BMP 拮抗剂，作者据此推测其可能**调控（延缓/限制）COP → 成熟少突的分化速率**——属机制假说，未做功能验证[r1]
- **跨物种共享基因（人 vs 小鼠少突谱系，67/211 = 32% DEG 共享）**：`PDGFRA`, `ENPP6`, `MAG`, `BMP4` 为保守项[r1]
- **Spatial** (`EEL FISH` 440-gene, 3 sagittal sections): COP/oligodendrocyte 簇被映射至后脑白质前体域[r1]（见 [[eel_fish_spatial]]）

### Homo sapiens · Brain (fetal, 13–14 p.c.w., coverage-incomplete)
- **时间覆盖缺口**：13–14 p.c.w. 采样不完整；且 14 p.c.w. 仅 1 例丘脑标本[r1] —— 「窗口内无成熟少突」不可外推到 >14 p.c.w.
- 见 [[braun2023_first_trimester_human_brain_atlas]]

## Distinguishing

- **vs [[opc_regional_patterning_human_fetal]]**：OPC 为 `PDGFRA+ OLIG1+`、**保留强 AP 区域身份**（`PRRX1/FOXG1` 前脑、`EN1/AGMO` 中脑、`HOXD3/ZNF703` 后脑），且多数处于增殖/cycling；COP 则上调 `ENPP6+ MAG+`、区域身份衰减、分裂活性低[r1]。两者非并列分支而是**同一谱系的前后态**[r1]。
- **vs [[oligodendrocyte]]（MOL）**：MOL 为 `+MOG/+TRF/+MOBP/+PLP1` 成熟髓鞘化表型；本页 **`-MOG/-MBP/-MOBP`** —— 5.5–14 p.c.w. 窗口内**没有任何簇**跨过这条线[r1]。
- **vs [[pre_opc_early_gliogenic]]**：Pre-OPC 是**小鼠**胚胎 E12–E13 的最早胶质态（`Egfr+ Dll1/3/4+ Crlf1+ Olig1/2+`），位于 COP 之**上游**；本页为**人**胎儿 committed 下游态。两者的物种、发育窗口与 marker 面板均不可互套[r1]。
- **vs [[glioblast]]**：glioblast 是未 committed 的双能胶质前体（`TNC+ EGFR+ OLIG1/2+ AQP4+ STAT3+`）；本页为已承诺少突且 `ENPP6/MAG+`[r1]。

## Annotation Pitfalls

- **`ENPP6+ MAG+` 不是成熟少突**：`MAG` 常被默认读作髓鞘 marker，但在本窗口 `MAG` 已在 COP 上表达而 `MOG/MBP/MOBP` 尚阴 —— 用 `MAG+` 判「成熟」会把 COP 系统性误注为 MOL[r1]。
- **「无成熟少突」是窗口结论，不是全期结论**：`MOG/MBP+` 簇缺失限于 **5.5–14 p.c.w.** 且受 13–14 p.c.w. 覆盖不全、单例 14 p.c.w. 丘脑样本限制[r1]；不得写成「人胎脑无髓鞘化」。
- **COP 的非髓鞘化功能假说不能当结论**：作者仅**提出可能**有非髓鞘化的 COP 功能（如代谢/轴突互作），未提供功能实验[r1]；引用须标注为假说。
- **物种差异不可互套**：`BMPER`（人 COP）↔ `Cbln2`（小鼠）为成对物种特异差异；`Cdo1` 为小鼠 OPC 侧特异[r1]。不得把 `BMPER` 当作小鼠 COP marker，也不得用小鼠 `Cbln2` 注释人 COP。
- **`PDGFRA` 阳性不等于 OPC**：本窗口 COP 亦保留 `PDGFRA`；仅凭 `PDGFRA+` 会把 COP 归入 OPC 池。必须以 `ENPP6/MAG` 是否上清为界[r1]。
- **分布偏置（hindbrain-first）**：COP 的 hindbrain-predominant 是**时间波**的结果（后脑最先进入 gliogenesis），不是后脑特有类型；跨脑区比较须按 p.c.w. 分层[r1]（见 [[radial_glia_to_glioblast_switch_timing_cascade]]）。
- **世系停滞的机制未知**：停滞可能来自内在时序（`BMPER`-BMP 轴）、环境信号（缺乏轴突/靶场）或采样窗口；本文未做因果区分[r1]。
- **谱系重建 ≠ 谱系追踪**：OPC→COP→(NFOL/MOL) 关系来自转录邻近/伪谱系，非遗传谱系追踪或 RNA velocity 因果证据[r1]。

## References

- [r1] Braun, E., Schmitz-Abe, K., Hanchard, R., Cha, E. H., Lee, E., Kang, H., ... & Walsh, C. A. (2023). Comprehensive cell atlas of the first-trimester developing human brain. Science, 382(6667), eadf1226. 10.1126/science.adf1226 | year: 2023 | if: 44.7 | weight: 41.7

## Notes

- 主 context 页：[[braun2023_first_trimester_human_brain_atlas]]；谱系 feature：[[cop_lineage_arrest_myelination_absence_human_fetal]]。
- **本体借用**：`cl_id = CL:0002453`（committed oligodendrocyte precursor）作本体层级锚定；`parent = oligodendrocyte` 为谱系层级借用（上游为 OPC），不表示分子等价。
- **粒度**：本页定为 `cell_type`（跨 p.c.w. 与脑区可稳定回收的 committed 态），而非单一时间窗的 `cell_state`。
- **与小鼠图谱的接口**：[[oligodendrocyte]] 的 Zeisel 2018 小鼠四段（OPC→COP→NFOL→MOL）中 COP 为全脑通用单型；本页人胎儿 COP 则在**后脑偏向 + 世系停滞**两点上与之张力明显 —— 两端陈述各自保留，见 `contradictions.md` 条目。
- 待补：COP 的蛋白层验证（ENPP6/MAG）、`BMPER` 功能实验（BMP 拮抗对分化速率）、>14 p.c.w. 窗口的 MOL 出现时点。