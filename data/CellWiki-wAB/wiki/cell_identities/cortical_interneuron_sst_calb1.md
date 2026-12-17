---
id: cortical_interneuron_sst_calb1
type: cell_identity
granularity: cell_type
title: Cortical SST+ Interneuron (CALB1+ upper-layer In7 vs CALB1− lower-layer In8)
aliases: [In7, In8, SST+ CALB1+ interneuron, SST+ CALB1− interneuron, Calbindin+ SST interneuron]
cl_id: CL:0000118
parent: forebrain_gabaergic_lineage
confused_with: [cortical_interneuron_pvalb_ca8, cortical_interneuron_in1_reln_vip, cortical_excitatory_l34_rorb_eya4]
core_signature:
  rna:
    pos: [GAD1, SST, CALB1]
    neg: [PVALB, VIP, RELN, SLC17A7]
---

# Cortical SST+ Interneuron

> 成人新皮层 `GAD1+` 抑制性中间神经元的 **SST 组**；判别轴为 **`CALB1`（calbindin）**：In7 = `SST+ CALB1+`（**上层**），In8 = `SST+ CALB1−`（**下层**）——即 `CALB1` 标记**层位受限**的 SST 中间神经元。

## Contexts

### Homo sapiens · Brain (adult, post-mortem archival; BA17 visual cortex + BA6/9/10 frontal cortex)
- **RNA** (`snDrop-seq` snRNA-seq, 35,289 resolved nuclei; 见 [[adult_human_brain_integrative_sn_atlas_lake2018]]): +GAD1[r1], +SST[r1], -SLC17A7[r1]
- **亚型轴**[r1]：
  - **In7** = `SST+ CALB1+`，**上层（upper layer）**[r1]
  - **In8** = `SST+ CALB1−`，**下层（lower layer）**[r1]
  - **判别逻辑**：`CALB1` 的极性是本组内的层位判别，不是泛抑制性门控[r1]
- **Chromatin** (`scTHS-seq`): 本组跟踪 **InB 邻接的染色质状态**（发育来源分组 InB 侧）[r1]；**In1-4 vs In6-8** 为高 AUC 的稳定二分（本页属 In6-8 侧）[r1]
- **分辨率边界**：In6-8 组内细分在染色质侧**不稳定**；In7 vs In8 的二分由**转录组**给出[r1]
- **跨模态映射**：转录组簇 → 表观亚型经 paired gradient-boosting（DEG→DAS 预测）+ hierarchical Fisher split（见 [[snrna_scatac_gbm_crossmodality_mapping]]）[r1]

## Distinguishing

- **vs [[cortical_interneuron_pvalb_ca8]]**：PVALB 组为 `PVALB+`，以 `CA8`（In6a，第 4 层附近）vs `TAC1`（In6b，外周）二分[r1]；本页 `-PVALB`、`+SST`。
- **vs [[cortical_interneuron_in1_reln_vip]]**：In1 组以 `RELN/CCK/CNR1`（In1a）或 `VIP/CALB2/TAC3`（In1d）为轴[r1]；本页 `-VIP`, `-RELN`；且 In1 属 **InA** 侧，本页属 **InB** 侧[r1]。
- **钙结合蛋白亲缘陷阱（关键）**：本页为 **`CALB1`（calbindin）**；In1d 为 **`CALB2`（calretinin）**[r1]。`CALB1`/`CALB2` 是两个不同基因，极性不可互换（见 [[cortical_interneuron_in1_reln_vip]]）。
- **vs [[cortical_excitatory_l34_rorb_eya4]]**：本页 `-GAD1` 的反面 —— 兴奋性谱系 `+SLC17A7/+GRM4/-GAD1`；本页 `+GAD1/-SLC17A7`[r1]。

## Annotation Pitfalls

- **`SST` 不足以定亚型**：In7 与 In8 同为 `SST+`[r1] —— 必须看 `CALB1`；把 `SST+` 直接算作单一群会抹掉层位轴。
- **`CALB1` 的阴性判读风险**：In8 = `CALB1−`，但核覆盖浅（snDrop-seq 中位 ~**928 UMI / 719 基因每核**），`CALB1` 类中等丰度转录本可能 dropout[r1] —— 单核阴性不可作排除，须簇级/跨样本聚合判读。
- **`CALB1` 不是泛抑制性 marker**：它是**层位受限的 SST 亚型判别**；`CALB1` 在其他细胞类型（如 Purkinje `Calb1+`）亦阳性（见 [[purkinje_cell]]）—— 跨脑区比较时不得把 `CALB1+` 读作 SST 身份。
- **`GAD1+` 泛门控**：`GAD1` 为 13 个抑制性亚型 + Purkinje 共享[r1]。
- **InA/InB 细分稳定性限制**：只有 In1-4 vs In6-8 高 AUC 稳定；组内细分（含 In7 vs In8）在可及性层面**不稳定**[r1] —— 不得以 scTHS-seq 单独宣称两亚型的表观分离。
- **发育来源分组非谱系追踪**：InA/InB（MGE vs LGE/CGE）为表观聚类分组[r1]。
- **核数据比例不可作丰度结论**：核模态对神经元过采样、`Ast`/`End` 稀释，**细胞类型比例不可靠**[r1]（见 [[scths_seq]]）。
- **原位验证未覆盖本组 marker**：[r1] 的 RNAscope 验证点为 `SLC17A7`/`EYA4`/`GAD1`/`SORCS3`，**未对 `SST`/`CALB1` 组合做专门原位验证**[r1]。

## References

- [r1] BB, L., et al. (2018). Integrative single-cell analysis of transcriptional and epigenetic states in the human adult brain. Nature Biotechnology. 10.1038/nbt.4038 | year: 2018 | if: 33.1 | weight: 29.1

## Notes

- 主 context 页：[[adult_human_brain_integrative_sn_atlas_lake2018]]；`parent = forebrain_gabaergic_lineage`（谱系层级借用；见 [[forebrain_gabaergic_lineage]]）。
- **本体借用**：`cl_id = CL:0000118`（GABAergic neuron）仅作本体层级锚定。
- **命名约定**：原论文簇名 `In7`/`In8` 收入 `aliases`；`id` 用 canonical marker + 亚型限制基因（`SST`/`CALB1`）。
- **粒度**：In7 与 In8 合页（同一 `SST` 轴、`CALB1` 二分）；若各自获独立文献支撑，以 `parent = cortical_interneuron_sst_calb1` 拆 `cell_state` 子页。
- 待补：SST 组内经典形态亚类（Martinotti `CHODL+` 等）在 [r1] 未划分；`CALB1+`/`CALB1−` 的层位归属缺原位定量支撑。