---
id: cortical_excitatory_l5_hs3st5_pcp4
type: cell_identity
granularity: cell_type
title: Cortical Layer 5 Excitatory Neuron (HS3ST5−PCP4+ Ex5a vs HS3ST5+PCP4− Ex5b)
aliases: [Ex5a, Ex5b, ExL56, Layer 5 pyramidal-like excitatory neuron, L5 HS3ST5/PCP4 excitatory neuron]
cl_id: CL:0002609
parent: cortical_excitatory_pseudolineage
confused_with: [cortical_excitatory_l34_rorb_eya4, cortical_excitatory_l6_htr2c_tle4, cerebellar_granule_cell]
core_signature:
  rna:
    pos: [SLC17A7, GRM4, HS3ST5, PCP4]
    neg: [GAD1, RORB, HTR2C, TLE4]
---

# Cortical Layer 5 Excitatory Neuron

> 成人新皮层**第 5 层谷氨酸能**投射神经元；泛兴奋性门控 `SLC17A7+ GRM4+`，层内唯一判别轴为 **`HS3ST5` ↔ `PCP4` 互斥**：Ex5a = `HS3ST5− PCP4+`，Ex5b = `HS3ST5+ PCP4−`。

## Contexts

### Homo sapiens · Brain (adult, post-mortem archival; BA17 visual cortex + BA6/9/10 frontal cortex)
- **RNA** (`snDrop-seq` snRNA-seq, 35,289 resolved nuclei / 32,869 scTHS-seq nuclei; 见 [[adult_human_brain_integrative_sn_atlas_lake2018]]): +SLC17A7[r1], +GRM4[r1], -GAD1[r1], -RORB[r1]
- **泛兴奋性程序**：`SLC17A7+ GRM4+` 为**皮层兴奋性神经元与小脑颗粒细胞共享**的身份程序[r1]
- **层的判别轴（两亚型）**[r1]：
  - **Ex5a** = `HS3ST5− PCP4+`[r1]
  - **Ex5b** = `HS3ST5+ PCP4−`[r1]
  - `HS3ST5`（heparan sulfate 3-O-sulfotransferase）为**本层特异的亚型判别基因**，不属于泛兴奋性门控[r1]
- **Chromatin** (`scTHS-seq`): 层次表观分组 **`ExL56`（=Ex5–8）**[r1]；TF-activity 类别 **ExL23 / ExL4 / ExL56** 中，本页与 L6 一并归入 `ExL56`[r1]
- **跨模态映射**：转录组→表观亚型由 paired gradient-boosting（DEG→DAS 预测）+ hierarchical Fisher split 给出；**scTHS-seq 单独对 L4 vs L5/6 的分离劣于 snDrop-seq**，须表达引导的精修（见 [[snrna_scatac_gbm_crossmodality_mapping]]）[r1]
- **分辨率边界**：`ExL56` 组内 Ex5/Ex6 的表观细分**未达稳定**——本页在染色质模态上主要以「L5/6 组」形式存在[r1]

## Distinguishing

- **vs [[cortical_excitatory_l34_rorb_eya4]]**：L3/4 为 `RORB+`（Ex3b `+PCP4`, Ex3c `+NEFM^hi`, Ex3d `+PHACTR2+EYA4`）[r1]。**`PCP4` 是共享陷阱**：Ex3b 与 Ex5a 同为 `PCP4+`，靠 `RORB`（L3/4 `+`, 本页 `−`）与 `HS3ST5` 区分[r1]。
- **vs [[cortical_excitatory_l6_htr2c_tle4]]**：L6 为 `HTR2C`/`TLE4` 轴（Ex6a `HTR2C+PCP4+TLE4+`, Ex6b `HTR2C−TLE4+`）[r1]；本页 `-HTR2C`, `-TLE4`。**`PCP4` 再次共享**（Ex5a vs Ex6a）[r1]。
- **vs [[cerebellar_granule_cell]]**：共享 `SLC17A7+ GRM4+` 的谷氨酸能程序，但 Gran 位于小脑、无皮层分层轴[r1]。
- **vs 抑制性亚型**：本页 `-GAD1`；`GAD1` 是抑制性神经元/Purkinje 的泛门控[r1]。

## Annotation Pitfalls

- **`HS3ST5`/`PCP4` 是互斥对，不是两级门控**：Ex5a 与 Ex5b 的差别恰是这两个基因的**互反极性**[r1]；把 `PCP4+` 当作 L5 的通用 marker 会把 Ex5b（`PCP4−`）漏掉，把 `HS3ST5+` 当作泛 L5 marker 会漏掉 Ex5a。
- **`PCP4` 横跨三层**：`PCP4` 在 Ex3b、Ex5a、Ex6a 三处阳性[r1] —— **不得单独用 `PCP4` 定层**，必须配 `RORB` / `HS3ST5` / `HTR2C`-`TLE4` 同读。
- **核数据比例不可作丰度结论**：核模态对神经元过采样、`Ast`/`End` 被稀释，**细胞类型比例不可靠**[r1]。
- **scTHS-seq 单独分辨率不足**：表观模态仅稳定给出 `ExL56` 组级（=Ex5–8），不做 Ex5a/Ex5b 的亚型级判读；组内细分被作者列为**不可稳定解析**[r1]。
- **浅覆盖**：snDrop-seq 中位深度约 **928 UMI / 719 基因每核**，`HS3ST5` 类低表达糖基转移酶易 dropout[r1] —— **核内阴性不得直接判为亚型阴性**，需按簇级聚合判读。
- **跨模态 AUC 不等于同源验证**：亚型二分由 GBM + Fisher 精确检验 + 置换峰检出 + 90/10 稳定性交叉验证给出，属**分类一致性**证据[r1]（见 [[snrna_scatac_gbm_crossmodality_mapping]]）。

## References

- [r1] BB, L., et al. (2018). Integrative single-cell analysis of transcriptional and epigenetic states in the human adult brain. Nature Biotechnology. 10.1038/nbt.4038 | year: 2018 | if: 33.1 | weight: 29.1

## Notes

- 主 context 页：[[adult_human_brain_integrative_sn_atlas_lake2018]]；`parent = cortical_excitatory_pseudolineage`（谱系层级借用）。
- **本体借用**：`cl_id = CL:0002609`（cortical projection neuron）仅作本体层级锚定。
- **命名约定**：原论文簇名 `Ex5a`/`Ex5b` 与表观组名 `ExL56` 收入 `aliases`；`id` 用跨篇通用 marker 轴（`HS3ST5`/`PCP4`）。
- **粒度**：两亚型合页（同层、同一互斥 marker 轴）；若各自获独立文献支撑，以 `parent = cortical_excitatory_l5_hs3st5_pcp4` 拆 `cell_state` 子页。
- 待补：L5 的两大投射类（intratelencephalic vs pyramidal-tract/ corticofugal，`Fezf2`/`BCL11B` 类）在 [r1] 中未作划分；本页仅按 `HS3ST5`/`PCP4` 轴建页，不得据常识补写 `FEZF2` 门控。