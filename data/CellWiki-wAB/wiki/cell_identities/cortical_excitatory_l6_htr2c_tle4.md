---
id: cortical_excitatory_l6_htr2c_tle4
type: cell_identity
granularity: cell_type
title: Cortical Layer 6 Excitatory Neuron (HTR2C+PCP4+TLE4+ Ex6a vs HTR2C−TLE4+ Ex6b)
aliases: [Ex6a, Ex6b, ExL56, Layer 6 corticothalamic-like excitatory neuron, L6 TLE4 excitatory neuron]
cl_id: CL:0002609
parent: cortical_excitatory_pseudolineage
confused_with: [cortical_excitatory_l5_hs3st5_pcp4, cortical_excitatory_l34_rorb_eya4, cerebellar_granule_cell]
core_signature:
  rna:
    pos: [SLC17A7, GRM4, HTR2C, PCP4, TLE4]
    neg: [GAD1, RORB, HS3ST5]
---

# Cortical Layer 6 Excitatory Neuron

> 成人新皮层**第 6 层谷氨酸能**（corticothalamic-like）投射神经元；泛兴奋性门控 `SLC17A7+ GRM4+`，层内判别轴为 **`HTR2C` ↔ `TLE4`**：Ex6a = `HTR2C+ PCP4+ TLE4+`，Ex6b = `HTR2C− TLE4+`（`TLE4` 为两型共有的 L6 轴）。

## Contexts

### Homo sapiens · Brain (adult, post-mortem archival; BA17 visual cortex + BA6/9/10 frontal cortex)
- **RNA** (`snDrop-seq` snRNA-seq, 35,289 resolved nuclei / 32,869 scTHS-seq nuclei; 见 [[adult_human_brain_integrative_sn_atlas_lake2018]]): +SLC17A7[r1], +GRM4[r1], -GAD1[r1], -RORB[r1], -HS3ST5[r1]
- **泛兴奋性程序**：`SLC17A7+ GRM4+` 为皮层兴奋性神经元与**小脑颗粒细胞共享**的身份程序[r1]
- **层的判别轴（两亚型）**[r1]：
  - **Ex6a** = `HTR2C+ PCP4+ TLE4+`[r1]
  - **Ex6b** = `HTR2C− TLE4+`[r1]
  - **`TLE4`** 为 L6 共有的转录共抑制因子轴，**`HTR2C` / `PCP4`** 提供 Ex6a vs Ex6b 的二分[r1]
- **Chromatin** (`scTHS-seq`): 表观分组 **`ExL56`（=Ex5–8）**[r1]；TF-activity 类别 **ExL23 / ExL4 / ExL56** 中，本页与 L5 合并为 `ExL56`[r1]
- **跨模态映射**：转录组→表观亚型由 paired gradient-boosting（DEG→DAS 预测）+ hierarchical Fisher split 给出；**scTHS-seq 单独对 L4 vs L5/6 的分离劣于 snDrop-seq**（见 [[snrna_scatac_gbm_crossmodality_mapping]]）[r1]
- **分辨率边界**：`ExL56` 组内 Ex5 vs Ex6 的表观细分**不可稳定解析**[r1] —— 本页在染色质模态上是**组级**存在

## Distinguishing

- **vs [[cortical_excitatory_l5_hs3st5_pcp4]]**：L5 以 `HS3ST5`/`PCP4` 互斥轴划分（Ex5a `HS3ST5−PCP4+`, Ex5b `HS3ST5+PCP4−`）[r1]；本页 `-HS3ST5`，且 `TLE4+`。**`PCP4` 之陷阱**：Ex5a 与 Ex6a 同为 `PCP4+`，须靠 `HTR2C`（本页 Ex6a `+`）与 `TLE4` 区分[r1]。
- **vs [[cortical_excitatory_l34_rorb_eya4]]**：L3/4 为 `RORB+` 轴（Ex3b/3c/3d）[r1]；本页 `-RORB`。**`PCP4` 第三次共享**（Ex3b / Ex5a / Ex6a）[r1]。
- **vs [[cerebellar_granule_cell]]**：共享 `SLC17A7+ GRM4+`，但 Gran 为小脑群体、无皮层分层轴[r1]。
- **vs 抑制性亚型**：`-GAD1`；`GAD1` 是抑制性神经元/Purkinje 泛门控[r1]。

## Annotation Pitfalls

- **`TLE4` 是层门控而非亚型门控**：两亚型均 `TLE4+`[r1] —— 用 `TLE4+` 判为「L6」是对的，用它判 Ex6a/Ex6b 是错的；亚型二分必须看 `HTR2C`（配合 `PCP4`）。
- **`PCP4` 横跨三层**：Ex3b、Ex5a、Ex6a 均 `PCP4+`[r1]；单用 `PCP4` 定层会三者互串。
- **`HTR2C` 为阴性判据的边界**：Ex6b 的 `HTR2C−` 在浅核覆盖下可能为 dropout（中位 ~**928 UMI / 719 基因每核**）[r1] —— 核内单细胞阴性不可作排除，须簇级聚合判读。
- **核数据比例不可作丰度结论**：核模态对神经元过采样、`Ast`/`End` 稀释，**细胞类型比例不可靠**[r1]。
- **scTHS-seq 单独分辨率不足**：表观模态仅稳定给出 `ExL56`（=Ex5–8）组级，Ex5/Ex6 的染色质细分被列为**不可稳定解析**[r1]。
- **跨模态 AUC 不等于同源验证**：亚型二分由 GBM + Fisher 精确检验 + 置换峰检出 + 90/10 稳定性交叉验证给出（见 [[snrna_scatac_gbm_crossmodality_mapping]]）[r1]。
- **corticothalamic-like 是功能定位措辞而非本文实测**：`TLE4` L6 群被描述为 corticothalamic-like 投射类，本文未做投射追踪或电生理验证[r1]。

## References

- [r1] BB, L., et al. (2018). Integrative single-cell analysis of transcriptional and epigenetic states in the human adult brain. Nature Biotechnology. 10.1038/nbt.4038 | year: 2018 | if: 33.1 | weight: 29.1

## Notes

- 主 context 页：[[adult_human_brain_integrative_sn_atlas_lake2018]]；`parent = cortical_excitatory_pseudolineage`（谱系层级借用）。
- **本体借用**：`cl_id = CL:0002609`（cortical projection neuron）仅作本体层级锚定。
- **命名约定**：原论文簇名 `Ex6a`/`Ex6b` 与表观组名 `ExL56` 收入 `aliases`；`id` 用 marker 轴（`HTR2C`/`TLE4`）。
- **粒度**：两亚型合页；若各自获独立文献支撑，以 `parent = cortical_excitatory_l6_htr2c_tle4` 拆 `cell_state` 子页。
- 待补：L6 的两大投射类（corticothalamic `TLE4+` vs corticocortical `RORB+`/claustrum-projecting）在 [r1] 中的边界；`FOXP2`-类 L6 标志未在 [r1] 报告。