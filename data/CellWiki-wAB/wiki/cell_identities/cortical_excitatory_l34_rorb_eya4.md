---
id: cortical_excitatory_l34_rorb_eya4
type: cell_identity
granularity: cell_type
title: Cortical Layer 3/4 Excitatory Neuron (RORB+ PCP4+ Ex3b; RORB+ NEFM-hi Ex3c; RORB+ PHACTR2+ EYA4+ Ex3d)
aliases: [Ex3b, Ex3c, Ex3d, ExL4, RORB+ L3/4 excitatory neuron, Layer 3/4 intratelencephalic-like excitatory neuron, EYA4+ Ex3d]
cl_id: CL:0002609
parent: cortical_excitatory_pseudolineage
confused_with: [cortical_excitatory_l5_hs3st5_pcp4, cortical_excitatory_l6_htr2c_tle4, cortical_interneuron_in1_reln_vip]
core_signature:
  rna:
    pos: [SLC17A7, GRM4, RORB, PCP4, PHACTR2, EYA4, NEFM]
    neg: [GAD1, HTR2C, HS3ST5]
---

# Cortical Layer 3/4 Excitatory Neuron

> 成人新皮层**浅-中层（L3/4）谷氨酸能**投射神经元：泛兴奋性门控 `SLC17A7+ GRM4+`，层内判别轴为 **`RORB`**，并以 `PCP4` / `NEFM` / `PHACTR2`-`EYA4` 分出 **Ex3b / Ex3c / Ex3d** 三亚型。`EYA4+ Ex3d` 为**视皮层（BA17）特异**、额叶缺失。

## Contexts

### Homo sapiens · Brain (adult, post-mortem archival; BA17 visual cortex + BA6/9/10 frontal cortex)
- **RNA** (`snDrop-seq` snRNA-seq, 36,166 nuclei / 32,869 scTHS-seq nuclei, 3 regions; 见 [[adult_human_brain_integrative_sn_atlas_lake2018]]): +SLC17A7[r1], +GRM4[r1], +RORB[r1], -GAD1[r1]
- **泛兴奋性程序**：`SLC17A7+`（VGLUT1）与 `GRM4+` 在**皮层兴奋性神经元与小脑颗粒细胞（Gran）之间共享**[r1] —— 跨区谷氨酸能身份通读，不作亚型判别
- **亚型轴（Ex3b/3c/3d）**[r1]：
  - **Ex3b** = `RORB+ PCP4+`[r1]
  - **Ex3c** = `RORB+ NEFM^hi`（神经丝高表达）[r1]
  - **Ex3d** = `RORB+ PHACTR2+ EYA4+`[r1]
- **Ex3d 的层-区特异性**：`EYA4+ Ex3d` 为**第 4 层、视皮层特异的亚型**，在额叶皮层**缺失**[r1]
- **原位验证**：RNAscope 多重荧光（`SLC17A7`/`EYA4` 双阳计数）+ Allen Human Brain Atlas 显色 ISH（`CBLN2`/`PCP4`），沿 pial→白质轨迹计数阳性细胞[r1]
- **Chromatin** (`scTHS-seq`): 层次二分中本页与 Ex2–4 合并为 ** epigenomic 组 `ExL4`**[r1]；TF-activity 类别 **ExL23 / ExL4 / ExL56** 中本页属 `ExL4`[r1]
- **跨模态映射**：snDrop-seq 亚型 → scTHS-seq 表观亚型由 paired gradient-boosting + hierarchical Fisher split 完成（见 [[snrna_scatac_gbm_crossmodality_mapping]]）；**scTHS-seq 单独使用时对 L4 vs L5/6 的分离劣于 snDrop-seq**，须以表达引导的 GBM 精修[r1]

## Distinguishing

- **vs [[cortical_excitatory_l5_hs3st5_pcp4]]**：L5 以 `HS3ST5` / `PCP4` 互斥轴划分（Ex5a `HS3ST5−PCP4+` vs Ex5b `HS3ST5+PCP4−`）[r1]。**`PCP4` 为共享陷阱**：Ex3b 与 Ex5a 均 `PCP4+`，须以 `RORB`（本页 `+`，L5 `−`）与 `HS3ST5` 区分[r1]。层次 GBM 二分正是为解决 L4 与 L5/6 的分离而设[r1]。
- **vs [[cortical_excitatory_l6_htr2c_tle4]]**：L6 以 `HTR2C`/`TLE4` 为轴（Ex6a `HTR2C+PCP4+TLE4+` vs Ex6b `HTR2C−TLE4+`）[r1]；本页 `-HTR2C`，且三型均不携带 `TLE4` 轴[r1]。
- **vs [[cortical_interneuron_in1_reln_vip]] / 其他抑制性亚型**：本页 `-GAD1`；`GAD1+` 为所有抑制性神经元与 Purkinje 的泛门控[r1]。
- **vs 小脑颗粒细胞**：共享 `SLC17A7+ GRM4+`，但 Gran 无 `RORB` 且位于小脑[r1]（见 [[cerebellar_granule_cell]]）。

## Annotation Pitfalls

- **`PCP4` 不可单独定层**：`PCP4` 同时出现在 Ex3b、Ex5a 与 Ex6a 三轴上[r1] —— `PCP4+` 必须与 `RORB` / `HS3ST5` / `HTR2C` 同读。
- **`EYA4` 是区特异的，不是泛 L4 门控**：`+EYA4` 只在**视皮层**读作 L4 亚型标志；额叶皮层无对应簇[r1]。把 `EYA4` 当作全皮层 L4 通用 marker 会把额叶样本误注释。
- **核数据比例不可作丰度结论**：snDrop-seq/scTHS-seq 对神经元相对胶质**过采样**（核数据系统性偏置），`Ast`/`End` 被稀释，故**细胞类型比例不可靠**[r1]（见 [[scths_seq]]）。
- **`NEFM^hi` 是深度敏感的**：神经丝基因长且核内检出受基因长度偏置影响（核数据系统性偏向上调**长基因**）[r1]，`Ex3c` 的 `NEFM-hi` 判定须按测序深度校正后再跨核比较。
- **scTHS-seq 单独不可定亚型**：表观模态对本页 Resolving 出的是**组级 `ExL4`**（=Ex2–4），不是 Ex3b/3c/3d 单体分辨率[r1]；仅凭染色质不得宣称亚型级注释。
- **表观-转录交叉验证的统计口径**：亚型二分由 GBM 预测差异可及位点 + Fisher 精确检验 + 置换/SFR 峰检出 + censored-Poisson 聚类 + 90/10 稳定性交叉验证组合给出，**AUC 为该方法学证据**，不是同源亚型的遗传学验证[r1]（见 [[snrna_scatac_gbm_crossmodality_mapping]]）。

## References

- [r1] BB, L., et al. (2018). Integrative single-cell analysis of transcriptional and epigenetic states in the human adult brain. Nature Biotechnology. 10.1038/nbt.4038 | year: 2018 | if: 33.1 | weight: 29.1

## Notes

- 主 context 页：[[adult_human_brain_integrative_sn_atlas_lake2018]]；`parent = cortical_excitatory_pseudolineage`（谱系层级借用）。
- **本体借用**：`cl_id = CL:0002609`（cortical projection neuron）仅作本体层级锚定，不表示与其它来源的皮层投射神经元亚型分子等价。
- **命名约定**：原论文簇名为 `Ex3b`/`Ex3c`/`Ex3d`（转录组）与 `ExL4`（表观组），已收入 `aliases`；本页 `id` 用跨篇通用 marker 组合而非单篇簇编号。
- **粒度**：本页把三亚型合为一页（同一层区、同一 `RORB` 轴）——当三亚型各自获得独立文献支撑时，应以 `parent = cortical_excitatory_l34_rorb_eya4` 拆 `cell_state` 子页，而非新建平行页。
- 待补：L3 vs L4 的精确层界（Cux2/Satb2 类层标记未在 [r1] 报告中）；`RORB+` 亚型与 [[cortical_excitatory_pseudolineage]] 胚胎时序级联（`Emx1 → Eomes → Tbr1 → Satb2`）的对应关系。