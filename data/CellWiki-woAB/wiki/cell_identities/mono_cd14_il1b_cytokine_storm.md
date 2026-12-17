---
id: mono_cd14_il1b_cytokine_storm
type: cell_identity
granularity: cell_state
title: CD14+ CCL3hi IL1B+ Hyper-Inflammatory Monocyte
aliases: [Mono_c1-CD14-CCL3, Mono_c1, CD14-CCL3 monocyte, CCL3hi IL1B+ monocyte, cytokine-storm monocyte]
cl_id: CL:0000576
parent: monocyte
confused_with: [mono_cd14_vcan, mono_cd14_hladpb1, macrophage]
core_signature:
  rna:
    pos: [CCL3, TNF, IL1RN, IL1B, CXCL8, CXCL2, CCL4, HBEGF]
    neg: [C1QA, CD3E]
  protein:
    pos: [CD14, CCR5]
    neg: [CD3]
---

# CD14+ CCL3hi IL1B+ Hyper-Inflammatory Monocyte

> 重症 COVID-19 外周血/气道中的高炎症单核细胞状态；核心门控：`CD14+ CCL3hi TNF+ IL1B+ IL1RNhi CXCL8+`，是作者认定的**主导性细胞因子风暴候选**。

## Contexts

### Homo sapiens · PBMC (COVID-19 / severe progression)
- **RNA** (`scRNA`): hi:CCL3[r1], hi:TNF[r1], hi:IL1RN[r1], +IL1B[r1], +CXCL8[r1], +CXCL2[r1], +CCL4[r1], +HBEGF[r1], +IL18[r1], -C1QA[r1], -CD3E[r1]
- **Module score** (`Seurat AddModuleScore`): prog:cytokine_score+[r1], prog:inflammatory_score+[r1] — 双阳性，单尾 Mann-Whitney 各亚群 vs 其余，**两项均 p < 0.0001**（见 [[covid_cytokine_storm_scores]]）
- **Δ abundance**: 重度进展期最高；按 `>0.5` 标度化富集比分层，患者中 Mono_c1-only 34.2%、Mono+Mega 双高 15.8%，两组细胞因子/炎症评分显著更高[r1]
- **Age association**: 进展期该簇比例与 `CXCL8` 表达均随年龄升高（p < 0.0005；p < 0.008）[r1]

### Homo sapiens · BALF (COVID-19 / severe)
- **RNA** (`scRNA`): *inherits PBMC (COVID-19 / severe progression)* + hi:CCL20[r1], +CXCL2[r1], +CXCL3[r1], +CCR5[r1], hi:IL1B[r1]
- **Module score**: 肺部 5 个双阳性亚型之一（双 score 均 p < 0.0001）[r1]
- **Interaction**: 作为 `IL1B` 供体，与 `IL1R2+` 巨噬细胞/单核细胞（BALF `Macro_c2`）配对；BALF 内 CCL7/CCL13–CCR5 相互作用评分最高（45.0 / 37–42）[r1]

### Homo sapiens · PBMC (COVID-19 / convalescence)
- **Δ abundance**: 恢复期重度患者中为中等（medium）富集，明显低于进展期峰值[r1]

## Distinguishing

- **vs [[mono_cd14_vcan]]**：同属 CD14+ 单核细胞，但 `Mono_c3-VCAN` 以 `hi:VCAN` 为定义特征且主要富集于恢复期重度；本状态以 `CCL3/TNF/IL1RN` 高表达 + 双炎症评分阳性为判据[r1]。
- **vs [[mono_cd14_hladpb1]]**：后者以 `hi:HLA-DPB1`（MHC-II 抗原呈递）为定义特征、在年长恢复期患者中比例更高；本状态以 CXCL8/IL1B 效应细胞因子程序为主[r1]。
- **vs [[macrophage]]**：肺泡巨噬/单核来源巨噬为 `+C1QA/B/C`、`+MARCO`、`+IL1R2`（受体侧）；本状态为配体侧 `IL1B/CCL3/CXCL8` 供体且 `-C1QA`[r1]。
- **配体–受体极性提示**：本状态同时表达 `IL1R2`（5.0–8.0 自分泌型 IL1R2 评分），不可仅凭 `+IL1R2` 判为巨噬细胞[r1]。

## Annotation Pitfalls

- **簇名不等于唯一 marker**：`CCL3` 亦为 `Macro_c2-CCL3L1` 与部分 T/NK 簇的高表达基因，注释须联合 `CD14` + `FCN1` 系谱门控，而非单用 `CCL3`[r1]。
- **新鲜 vs 冷冻 PBMC 基线差异**：该数据集冷冻对照的簇基线比例高于新鲜样本（~8.2 vs ~5.8），跨处理批次比较该簇比例须同批内比较（Fig S3D–G）[r1]。
- **采样天数校正后不显著**：簇频率与采样天数的相关性在校正技术协变量后大多不显著，仅 `B_c05-MZB1-XBP1` 名义显著[r1]。

## References

- [r1] Ren, X., Wen, W., Fan, X., Hou, W., Su, B., Cai, P., ... & Cao, Z. (2021). COVID-19 immune features revealed by a large-scale single-cell transcriptome atlas. Cell, 184(7), 1895-1913. 10.1016/j.cell.2021.01.053 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **血浆蛋白验证**：19 对配对患者血浆中 `IL1B`、`TNF`、`IL-6`、`CCL3` 在重度组升高，与 scRNA-seq 方向一致（TNF 约 60→90 pg/mL，p = 3.67×10⁻⁵）[r1]。
- **系统性炎症贡献**：`S100A8/S100A9` 在重症进展期几乎所有 BALF/PBMC 簇中升高，作者归因于 [[megakaryocyte]] 与该单核细胞状态为主[r1]。
- **跨区室枢纽**：`CCL3 / IL1B / CXCL16 / IL1R2 / CCR5 / CCL3L1` 为肺–血细胞因子串扰的跨区室枢纽基因[r1]。
- **IL1RN 由肺入血**：`IL1RN` 在肺内高表达后进入循环，使本状态成为循环游离 IL1RN 的主要来源之一[r1]。
- 本页 `granularity` 记为 `cell_state`：同一 `CL:0000576` 在健康外周血无此状态，属疾病诱导状态（按 contexts 与 Δ abundance 定义）。