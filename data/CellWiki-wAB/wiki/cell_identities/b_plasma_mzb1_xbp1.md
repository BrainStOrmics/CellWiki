---
id: b_plasma_mzb1_xbp1
type: cell_identity
granularity: cell_state
title: MZB1+ XBP1+ Plasma B Cell
aliases: [B_c05-MZB1-XBP1, B_c05, MZB1-XBP1 plasma cell, Plasma B cell]
cl_id: CL:0000786
parent: plasma_cell
confused_with: [b_plasmablast_mki67, b_memory_cd27_aim2, plasma_cell]
core_signature:
  rna:
    pos: [MZB1, XBP1, POU2AF1, PRDM1, IRF4, IGHA1, IGHG1, JCHAIN]
    neg: [MKI67, MS4A1]
  protein:
    pos: [CD138, CD38]
    neg: [CD20]
---

# MZB1+ XBP1+ Plasma B Cell

> COVID-19 外周血中显著扩增的终末分化抗体分泌细胞；核心门控 `MZB1+ XBP1+ POU2AF1+ PRDM1+ IRF4+`。在重症患者中可占 PBMC 的 **15%**（其他患者 **<3%**）。

## Contexts

### Homo sapiens · PBMC (COVID-19 / severe)
- **RNA** (`scRNA`): +MZB1[r1], +XBP1[r1], +POU2AF1[r1], +PRDM1[r1], +IRF4[r1], -MKI67[r1], -MS4A1[r1]
- **免疫球蛋白同型构成**: `IGHA1` 40%、`IGHG1` 28%、`IGHA2` 14%、`IGHG2` 12%、`IGHM` 5%（IgA 为主，提示黏膜型体液应答）[r1]
- **Δ abundance**: 重症患者可占 PBMC 高达 15%，其余患者 <3%；B 细胞整体在 COVID-19 中比例升高[r1]
- **Covariate robustness**: 该簇对**新鲜 vs 冷冻处理**和**采样天数**均稳健（校正后采样天数相关性不显著；本簇仅为名义 R = −0.28, p = 0.0011，未通过 ANOVA）[r1]

### Homo sapiens · PBMC (COVID-19 / convalescence)
- **Δ abundance**: *inherits PBMC (COVID-19 / severe)*；B 细胞区室整体比例上升，本簇为主要扩增群体[r1]
- **Trajectory** (`RNA velocity`): 由 [[b_memory_cd27_aim2]]（`B_c03-CD27-AIM2`）向其过渡，RNA velocity 支持该方向[r1]
- **Trajectory** (`STARTRAC` 状态转换): 在克隆 >5 细胞的克隆中与 [[b_memory_cd27_aim2]] 及 [[b_plasmablast_mki67]] 存在克隆连续性[r1]

### Homo sapiens · BALF (COVID-19 / severe)
- **RNA** (`scRNA`): *inherits PBMC (COVID-19 / severe)* | 部分细胞可检出 SARS-CoV-2 病毒 RNA（见 [[covid_viral_rna_cell_detection]]）[r1]
- **Viral score correlation**: 病毒 RNA 载量与 `BSG` 相关 R = 0.279；与 ISG `IFIT1` 相关 R = 0.45[r1]

## Distinguishing

- **vs [[b_plasmablast_mki67]]**：plasmablast 为 `hi:MKI67` 增殖态；本状态 `-MKI67`、已终末分化。两者共享多数 BCR 克隆型[r1]。
- **vs [[b_memory_cd27_aim2]]**：后者保留记忆 B 表型（`+CD27`, `+CD80`, `+AIM2`）并缺终端分泌程序；本状态为 `+MZB1/+XBP1/+PRDM1/+IRF4` 且 `MS4A1` 下调[r1]。
- **vs 线基底 [[plasma_cell]]**：以 `hi:XBP1/hi:POU2AF1/hi:IRF4` + `IGHA1` 主型 + 重症 PBMC 富集区分；本页为该线基底的 COVID-19 状态实例[r1]。
- **IgA 优势的注释含义**：不以 `IGHG1` 单一判读血浆细胞；同型构成在 COVID-19 中为 IgA 主导[r1]。

## Annotation Pitfalls

- **环境 RNA 污染**：强 Ig 转录（`IGKC`, `IGHG1`, `JCHAIN`）易造成 [[ambient_rna_contamination]]，非 B 簇可虚高检出 Ig 转录；注释需簇级（非单基因）判读[r1]。
- **14 天采样窗口极端值**：该簇达到 15% PBMC 的极端样本为 14 天样本；比例解读需按采样日分层[r1]。
- **病毒 RNA+ 血浆细胞不等于感染**：BALF 中病毒 RNA+ 细胞为≤6%（N 基因上限）检出率，平台依赖（10x 5′ vs 3′），阴性不代表未感染[r1]。
- **Ig 表位/抗体对应缺失**：本研究未做 CITE-seq 蛋白验证，CD138/CD38 仅作为通用参考，非本文证据（见 Notes）。

## References

- [r1] Ren, X., Wen, W., Fan, X., Hou, W., Su, B., Cai, P., ... & Cao, Z. (2021). COVID-19 immune features revealed by a large-scale single-cell transcriptome atlas. Cell, 184(7), 1895-1913. 10.1016/j.cell.2021.01.053 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **BCR  repertoire 背景**：患者间 BCR 克隆型共享极有限（仅 4 个克隆型见于 2 名患者）；仅 1 个非克隆 BCR 匹配 1,505 抗体 SARS-CoV-2 参考集 → 对 BCR 体细胞演化选择压力弱[r1]。
- **VDJ 使用偏倚**：与健康对照相比存在偏倚，随机森林分类器 AUC 最高 0.85；top-20 判别性 VDJ 组合含 **14 个已验证中和抗体**，且偏向 `IGHV3`（尤 `IGHV3-53`，>40 抗体）与 `IGHV1`[r1]。
- **配体输出**：作为 IL 信号受体/配体网络节点参与肺–血串扰（跨区室枢纽 `CCL3/IL1B/CXCL16/IL1R2/CCR5/CCL3L1` 之外的体液臂）[r1]。
- 本页 `granularity` 记为 `cell_state`：`CL:0000786` 线基底派生的 COVID-19 重症富集状态，`parent: plasma_cell`。