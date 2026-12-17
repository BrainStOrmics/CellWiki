---
id: cortical_interneuron_pvalb_ca8
type: cell_identity
granularity: cell_type
title: Cortical PVALB+ Interneuron (CA8+ In6a layer-4-associated vs TAC1+ In6b peripheral)
aliases: [In6a, In6b, PVALB+ CA8+ interneuron, PVALB+ TAC1+ interneuron, Layer-4-associated basket/chandelier-like interneuron]
cl_id: CL:0000118
parent: forebrain_gabaergic_lineage
confused_with: [cortical_interneuron_sst_calb1, cortical_interneuron_in1_reln_vip, cortical_excitatory_l34_rorb_eya4]
core_signature:
  rna:
    pos: [GAD1, PVALB, CA8, TAC1]
    neg: [SST, VIP, RELN, SLC17A7]
---

# Cortical PVALB+ Interneuron

> 成人新皮层 `GAD1+` 抑制性中间神经元的 **PVALB 组**（basket / chandelier-like）；判别轴为 **`CA8` ↔ `TAC1`**：In6a = `PVALB+ CA8+`（富集于**第 4 层**附近），In6b = `PVALB+ TAC1+`（**外周**分布）。

## Contexts

### Homo sapiens · Brain (adult, post-mortem archival; BA17 visual cortex + BA6/9/10 frontal cortex)
- **RNA** (`snDrop-seq` snRNA-seq, 35,289 resolved nuclei; 见 [[adult_human_brain_integrative_sn_atlas_lake2018]]): +GAD1[r1], +PVALB[r1], -SLC17A7[r1]
- **亚型轴**[r1]：
  - **In6a** = `PVALB+ CA8+`，**富集于第 4 层附近（layer-4-associated）**[r1]
  - **In6b** = `PVALB+ TAC1+`，**外周（peripheral）**分布[r1]
  - **判别点**：`CA8` 在**第 4 层附近的富集**是本组的核心层-亚型判别轴[r1]
- **Chromatin** (`scTHS-seq`): **In6 富集的染色质状态**验证了 **In1-4 vs In6-8 的二分**（高 AUC 稳定拆分）[r1]；发育来源分组 **InB 邻接**（LGE/CGE-derived）[r1]
- **分辨率边界**：In6-8 组内的进一步细分在染色质侧**不稳定**；In6a vs In6b 的二分由**转录组**给出[r1]
- **跨模态映射**：转录组簇 → 表观亚型经 paired gradient-boosting + hierarchical Fisher split（见 [[snrna_scatac_gbm_crossmodality_mapping]]）[r1]
- **原位验证**：[r1] 的 validation assay 覆盖 `GAD1`（与 `SORCS3` 多重荧光 RNAscope 组合）[r1]，但**未对 `CA8`/`TAC1` 组合做专门原位验证**

## Distinguishing

- **vs [[cortical_interneuron_sst_calb1]]**：SST 组为 `SST+`，以 `CALB1` 分层（In7 `CALB1+` 浅层 vs In8 `CALB1−` 深层）[r1]；本页 `-SST`、`+PVALB`。
- **vs [[cortical_interneuron_in1_reln_vip]]**：In1 组以 `RELN/CCK/CNR1`（In1a）或 `VIP/CALB2/TAC3`（In1d）为轴[r1]；本页 `-VIP`, `-RELN`，且属 InA/InB 对立组中的 **InB 侧**[r1]。
- **vs [[cortical_excitatory_l34_rorb_eya4]]**：**`CA8` 与 L4 的邻接是空间关系，不是身份关系** —— L3/4 兴奋性神经元为 `-GAD1`, `+SLC17A7/+RORB`[r1]；In6a 的 `CA8+` 富集在 L4 附近不构成与兴奋性 L4 的混淆依据。
- **亚型限制基因的第三类证据**：`CA8`、`THSD7B`、`GLCE` 属**亚型限制基因**，与 canonical 的 `VIP`/`RELN`/`PVALB`/`SST` 并用才能定簇[r1]。

## Annotation Pitfalls

- **`PVALB` 不足以定 In6a/In6b**：两亚型都 `PVALB+`[r1] —— 亚型二分必须看 `CA8` vs `TAC1`；把 `PVALB+` 直接当「In6a」会丢失 In6b。
- **`CA8` 的层关联 ≠ 兴奋性 L4 身份**：`CA8+` 是**抑制性簇在第 4 层附近的富集**，与 `RORB+` 兴奋性 L4 是两个不同细胞类[r1]；不要把「near layer 4」误读为「属于 L4 兴奋性群」。
- **`GAD1+` 泛门控**：`GAD1` 为 13 个抑制性亚型 + Purkinje 共享[r1]；单用 `GAD1` 无法落簇。
- **InA/InB 细分的稳定性限制**：只有 **In1-4 vs In6-8** 是高 AUC 稳定拆分；组内（含 In6a vs In6b、以及 In4 vs In1,2,3）在可及性层面**不稳定**[r1]。不得以 scTHS-seq 单独宣称 In6a/In6b 的表观亚型分离。
- **发育来源分组非谱系追踪**：InA/InB（MGE vs LGE/CGE）为表观聚类分组，非遗传学或谱系追踪证据[r1]。
- **核数据比例不可作丰度结论**：核模态对神经元过采样、`Ast`/`End` 稀释，**比例不可靠**[r1]。
- **浅覆盖下的 `CA8`/`TAC1` 判读**：snDrop-seq 中位 ~**928 UMI / 719 基因每核**[r1] —— 低丰度转录本核内 dropout 高，单核阴性不可作排除，须簇级聚合与跨样本聚合判读。

## References

- [r1] BB, L., et al. (2018). Integrative single-cell analysis of transcriptional and epigenetic states in the human adult brain. Nature Biotechnology. 10.1038/nbt.4038 | year: 2018 | if: 33.1 | weight: 29.1

## Notes

- 主 context 页：[[adult_human_brain_integrative_sn_atlas_lake2018]]；`parent = forebrain_gabaergic_lineage`（谱系层级借用；见 [[forebrain_gabaergic_lineage]]）。
- **本体借用**：`cl_id = CL:0000118`（GABAergic neuron）仅作本体层级锚定。
- **命名约定**：原论文簇名 `In6a`/`In6b` 收入 `aliases`；`id` 用 marker 轴（`PVALB`/`CA8`）。
- **basket/chandelier-like 为功能形态学定位措辞**：[r1] 未做形态学或电生理验证（无 chandelier cartridge 类形态学证据），此为转录组归属的命名惯例，非本文实测。
- **粒度**：In6a 与 In6b 合页（同一 `PVALB` 轴、以 `CA8`/`TAC1` 二分）；若各自获独立文献支撑，以 `parent = cortical_interneuron_pvalb_ca8` 拆 `cell_state` 子页。
- 待补：In6a 的 layer-4 富集是否有原位空间（RNAscope/ISH）定量支撑；`THSD7B`/`GLCE` 亚型限制基因在本组的归属；与 In2/In3/In4 等「In1-4 组」亚型的对照细节。