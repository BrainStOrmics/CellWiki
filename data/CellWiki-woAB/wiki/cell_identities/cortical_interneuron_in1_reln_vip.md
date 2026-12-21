---
id: cortical_interneuron_in1_reln_vip
type: cell_identity
granularity: cell_type
title: Cortical Interneuron Subtypes In1 (RELN+CCK+CNR1+ In1a; VIP+CALB2+TAC3+ In1d)
aliases: [In1a, In1d, InA, RELN+ CCK+ CNR1+ interneuron, VIP+ CALB2+ TAC3+ interneuron, Layer-1 RELN interneuron, Upper-layer VIP interneuron]
cl_id: CL:0000118
parent: forebrain_gabaergic_lineage
confused_with: [cortical_interneuron_pvalb_ca8, cortical_interneuron_sst_calb1, cortical_excitatory_l34_rorb_eya4]
core_signature:
  rna:
    pos: [GAD1, RELN, CCK, CNR1, VIP, CALB2, TAC3]
    neg: [PVALB, SST, SLC17A7]
---

# Cortical Interneuron Subtypes In1

> 成人新皮层 **`GAD1+` 抑制性中间神经元**的 In1 组：以 **`RELN`/`CCK`/`CNR1`**（In1a，第 1 层）与 **`VIP`/`CALB2`/`TAC3`**（In1d，浅层）两条互斥轴构成。表观遗传上归入 **InA（MGE 来源）组**，但 InA 内部细分**深度受限、不稳定**。

## Contexts

### Homo sapiens · Brain (adult, post-mortem archival; BA17 visual cortex + BA6/9/10 frontal cortex)
- **RNA** (`snDrop-seq` snRNA-seq, 35,289 resolved nuclei; 见 [[adult_human_brain_integrative_sn_atlas_lake2018]]): +GAD1[r1], -SLC17A7[r1]
- **抑制性泛门控**：`GAD1+` 覆盖全部抑制性 13 亚型与 Purkinje[r1]（见 [[purkinje_cell]]）
- **亚型轴**[r1]：
  - **In1a** = `RELN+ CCK+ CNR1+`，**第 1 层（layer 1）**定位[r1]
  - **In1d** = `VIP+ CALB2+ TAC3+`，**浅层（upper layers）**定位[r1]
  - **开发来源分组**：本页属 **InA（medial ganglionic eminence-derived）** 表观遗传组[r1]
- **Chromatin** (`scTHS-seq`): 发育来源分组 **InA vs InB** 被**表观模态解析**[r1]；其中 **In1,2,3,4 vs In6,7,8 的二分为高 AUC 的稳定拆分**[r1]
- **分辨率边界（关键 caveat）**：**InA 内部（In4 vs In1,2,3）的细分不稳定**[r1] —— 本页的 In1a/In1d 二分由**转录组**给出，染色质侧不独立支撑
- **跨模态映射**：转录组簇 → 表观亚型经 paired gradient-boosting（DEG→DAS）+ hierarchical Fisher split；**scTHS-seq 单独对亚型的解析劣于 snDrop-seq**（见 [[snrna_scatac_gbm_crossmodality_mapping]]）[r1]

## Distinguishing

- **vs [[cortical_interneuron_pvalb_ca8]]**：PVALB 组以 `PVALB` + 亚型限制基因 **`CA8` / `TAC1`** 为轴（In6a `CA8+` 环绕第 4 层 vs In6b `TAC1+` 外周）[r1]；本页 `-PVALB`。In6 富集的染色质状态正是 In1-4 vs In6-8 稳定拆分的判别依据[r1]。
- **vs [[cortical_interneuron_sst_calb1]]**：SST 组为 `SST+` 且以 **`CALB1`** 分层（In7 `CALB1+` 浅层 vs In8 `CALB1−` 深层）[r1]；本页 `-SST`。
- **钙结合蛋白陷阱**：本页 In1d 为 **`CALB2`（calretinin）**，SST 组为 **`CALB1`（calbindin）** —— 亲缘配对基因，极性不可互换[r1]（见 [[cortical_interneuron_sst_calb1]]）。
- **vs [[cortical_excitatory_l34_rorb_eya4]]**：兴奋性谱系 `-GAD1`、`+SLC17A7/+GRM4`；本页 `+GAD1`、`-SLC17A7`[r1]。

## Annotation Pitfalls

- **`GAD1+` 不等于本页**：`GAD1` 是抑制性神经元与 Purkinje 的泛门控，**13 个抑制性亚型共享**[r1] —— 必须联合 canonical 亚型 marker（`VIP`/`RELN`/`PVALB`/`SST`）**及亚型限制基因**（`THSD7B`/`CA8`/`GLCE`）才能落到具体簇[r1]。
- **InA/InB 细分深度受限**：InA 内（In4 vs In1,2,3）的染色质拆分**不稳定**，作者明确该层级的进一步细分**无法由可及性单独稳定解析**[r1]。不得据 scTHS-seq 单独宣称 In1a vs In1d 的表观等价性差异。
- **发育来源分组的证据等级**：InA/InB（MGE vs LGE/CGE）是**表观遗传聚类分组**，不是谱系追踪或遗传学证据[r1]。
- **核数据比例不可作丰度结论**：核模态对神经元过采样、`Ast`/`End` 稀释，**细胞类型比例不可靠**[r1]（见 [[scths_seq]]）。
- **浅覆盖 + 低表达 marker**：snDrop-seq 中位 **~928 UMI / 719 基因每核**；`VIP`/`TAC3` 类短寿命/低丰度转录本在核内 dropout 高[r1] —— **核内阴性不可作排除**，须簇级聚合判读。
- **原位验证只覆盖部分亚型**：[r1] 的多重荧光 RNAscope 验证点为 `SLC17A7`/`EYA4`/`GAD1`/`SORCS3`，**未对 In1a/In1d 的 marker 组合做专门原位验证**[r1]。

## References

- [r1] BB, L., et al. (2018). Integrative single-cell analysis of transcriptional and epigenetic states in the human adult brain. Nature Biotechnology. 10.1038/nbt.4038 | year: 2018 | if: 33.1 | weight: 29.1

## Notes

- 主 context 页：[[adult_human_brain_integrative_sn_atlas_lake2018]]；`parent = forebrain_gabaergic_lineage`（谱系层级借用；见 [[forebrain_gabaergic_lineage]]）。
- **本体借用**：`cl_id = CL:0000118`（GABAergic neuron）仅作本体层级锚定。
- **命名约定**：原论文簇名 `In1a`/`In1d`（及发育来源组名 `InA`）收入 `aliases`；`id` 用 marker 轴（`RELN`/`VIP`）。
- **粒度**：In1a 与 In1d 合页 —— 二者同属 In1 组但 marker 轴互斥（`RELN/CCK/CNR1` vs `VIP/CALB2/TAC3`）、层位不同；若各自获独立文献支撑，以 `parent = cortical_interneuron_in1_reln_vip` 拆 `cell_state` 子页。
- 待补：In1b/In1c（本页未录入的 In1 组内其它亚型）的 marker 组合；`THSD7B`/`GLCE` 等亚型限制基因的归属；MGE/LGE/CGE 来源的遗传学验证。