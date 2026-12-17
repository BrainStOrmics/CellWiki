---
id: pulmonary_ionocyte_cftr_dominance_axis
type: feature
feature_kind: program
title: Pulmonary Ionocyte CFTR Dominance Axis (54.4% of airway Cftr transcripts; Foxi1 -> Ascl3 -> Cftr cascade)
aliases: [Ionocyte CFTR axis, CFTR dominance axis, Foxi1-Ascl3-Cftr cascade, Pulmonary ionocyte CFTR program]
modalities: [rna, protein, spatial]
key_cells: [ionocyte_pulmonary, airway_ciliated_cell_cdhr3_foxj1, basal_cell_proximal_airway]
---

# Pulmonary Ionocyte CFTR Dominance Axis

> 本页是一个**程序级 feature**：定量证据链说明**肺 ionocyte 是气道 `CFTR` 的主要转录来源**，并给出其上游遗传层级 `Foxi1 → Ascl3 → Cftr` [r1]。核心数字：ionocyte 占气道上皮 ~0.4%（0.39–0.42%），却承担 **54.4% 的全部可检出 `Cftr` 转录本**；ciliated 细胞仅 1.5%[r1]。

## Composition / Mapping

### 定量层级（3′ droplet，7,193 `EpCAM+` 细胞）
- **转录本占比**: ionocyte **54.4%** 的全部 `Cftr` 转录本 vs [[airway_ciliated_cell_cdhr3_foxj1]] **1.5%**[r1]
- **qRT-PCR 富集**: 相对 ciliated（`Foxj1-GFP` 分选，n=3）**191.6 倍**；相对整体 `EpCAM+`（n=6）**158.1 倍**[r1]
- **统计**: `Cftr` 在 ionocyte 的 cell-type-enriched 检验 FDR=0.00103（3′ droplet）/ 0.000361（Pulse-Seq）[r1]

### 遗传层级 `Foxi1 → Ascl3 → Cftr`
- **`Foxi1` 为 master TF**: ionocyte 身份的第一层级决定因子[r1]
- **Foxi1-KO**: `Ascl3` **−96.3%**、`Cftr` **−87.6%**[r1]
- **Ascl3-KO**: 中度下调（`Cftr` −0.82、`Foxi1` −0.75、`Ascl3` −10.28 ΔΔCT）；`Trp63`/`Scgb1a1`/`Foxj1` 不变 → 其他上皮谱系不受扰[r1]
- **同层级共表达**: `Atp6v1c2` / `Atp6v0d2`（V-ATPase 亚基）、`Cochlin`（分泌型抗菌）与 `Cftr` 同属该程序[r1]

### 跨物种对应
- **人支气管**: `FOXI1+ ASCL3+ CFTR+` 细胞占气道上皮 **0.5–1.5%**（enrichment FDR<1e-10）；RNA FISH 共定位（3 例人支气管）；78,217 细胞人支气管 scRNA-seq（n=1）复现 → 人侧同样以 ionocyte 为 CFTR 主源 → 见 [[human_lung_cell_atlas_travaglini2020]]、[[ionocyte_pulmonary]][r1]
- **雪貂**: 基底细胞 ALI 中 `dCas9-VP64/p65` 的 `Foxi1-TA` 诱导 `Cftr`（−1.39 ΔΔCT）、`Foxi1`（−5.37）、`Ascl3`、`Atp6v0d2`、`Atp6v1e1`，并产生 **CFTR 抑制剂敏感 ΔIsc**（n=6 vs mock n=5）[r1]

## Cross-modal Behavior

- **RNA（3′ droplet / 全长板法）**: 转录本占比法给出 54.4% vs 1.5% 的分配；`Cftr` 检出依赖深度，稀有群（0.42%）中易 dropout[r1]
- **RNA（qRT-PCR，定向分选）**: 191.6 倍（vs ciliated）/ 158.1 倍（vs bulk `EpCAM+`）—— 是转录本占比之外的正交读数[r1]
- **Spatial（RNA FISH / IF）**: 人支气管 `FOXI1`/`CFTR` 共定位；小鼠 `ATP6v0d2` 免疫反应性**仅**见于 ionocyte；`Foxi1-GFP` 报告基因阳性的 sparse 细胞带侧向胞质突起[r1]
- **Physiology（μOCT + Ussing）**: Foxi1-KO 呈**代偿性**表型——黏液黏度↑、反射强度↑、CBF↑（机械负载代偿）、以及升高的 **forskolin + CFTRinh-172 敏感 ΔIeq**；ASL 深度与 pH 未变[r1]
- **CRISPR activation（雪貂）**: `Foxi1-TA` 足以激活整条程序并产出功能电流 —— 程序因果性证据[r1]

## Specificity & Pitfalls

- **ΔIeq 可能低估真实电流**：`CFTRinh-172` 敏感 ΔIeq 在不完全稳态平台上测定，可能**低估**真实抑制剂敏感电流（作者自陈）——本轴的效应量不可按绝对电流校准[r1]。
- **`Cftr` 阴性不能否定 ionocyte**：ionocyte 的定身份 marker 是 `Foxi1`/`Ascl3`/`Atp6v0d2`，非 `Cftr`；`Cftr` 在低深度 scRNA 中 dropout 常见[r1]。
- **低丰度 `CFTR` 的其他来源**：人侧亦见**散在的低水平 CFTR 于 basal / secretory 细胞**；「ionocyte 为**主**源」不等于「唯一源」[r1]。
- **罕见度导致的整簇丢失**：ionocyte 占 ~0.4%，在一份 WT 重复中缺失；「未回收」不得读作「不存在」（见 [[montoro2018_mouse_tracheal_airway_epithelium_atlas]]）[r1]。
- **真实 CF 患者中的模式未定**：本轴的 scRNA 证据来自稳态小鼠与人支气管（n=1），**CF 患者中的单细胞 `CFTR` 分布尚未测定**[r1]。
- **`Foxi1-KO` 的代偿悖论**：Foxi1-KO 出现升高的 CFTRinh-172 敏感电流（与 `Cftr`-mutant 小鼠类似），提示残余/其他来源电流的代偿；不得把该电流读回 ionocyte 的 `Cftr` 转录贡献[r1]。
- **基因治疗语境**：作者推测 ionocyte 为**长寿命细胞靶点（long-lived cellular target）**用于 CF 基因治疗 —— 属**假说**而非本文验证结论[r1]。

## References

- [r1] Montoro, D. T., Haber, A. L., Biton, M., Vinarsky, V., Lin, B., Birket, S. E., Yuan, F., Chen, S., Leung, H. M., Villoria, J., Rogel, N., Burgin, G., Tsankov, A. M., Waghray, A., Slyper, M., Waldman, J., Nguyen, L., Dionne, D., Rozenblatt-Rosen, O., ... & Rajagopal, J. (2018). A revised airway epithelial hierarchy includes CFTR-expressing ionocytes. Nature, 560(7718), 319-324. 10.1038/s41586-018-0393-7 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **上游页面**: [[ionocyte_pulmonary]]（细胞身份）、[[montoro2018_mouse_tracheal_airway_epithelium_atlas]]（context）；下游干扰轴见 [[airway_ciliated_cell_cdhr3_foxj1]]（仅 1.5% 转录本，本轴对照）。
- **另建有独立 feature 页的离子转运侧程序**：`Atp6v0d2/Atp6v1c2` 属 V-ATPase 亚基组合，本文仅作为 ionocyte 共表达 marker 记录，未做功能扰动[r1]。
- **`FOXI1-TA` 的跨研究复现**：作者引用外源工作（Plasschaert 等）显示 `FOXI1` 过表达可提高 ionocyte 基因表达；本文的增量是**雪貂 ALI 的 dCas9-VP64/p65 版本 + 电流读数**[r1]。