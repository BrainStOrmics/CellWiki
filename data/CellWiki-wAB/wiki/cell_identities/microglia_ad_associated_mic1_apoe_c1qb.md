---
id: microglia_ad_associated_mic1_apoe_c1qb
type: cell_identity
granularity: cell_state
title: AD-Associated Microglia Subpopulation Mic1 (CD74+ HLA-DRB1+ C1QB+ CD14+ APOE+; female-enriched)
aliases: [Mic1, AD-associated microglia Mic1, Mic-1, MHC-II-high human AD microglia]
cl_id: CL:0000129
parent: microglia
confused_with: [microglia, macrophage, dendritic_cell, astrocyte_ad_reactive_ast1_clu_glul]
core_signature:
  rna:
    pos: [CD74, HLA-DRB1, C1QB, CD14, APOE]
---

# AD-Associated Microglia Subpopulation Mic1

> 阿尔茨海默病（AD）**背外侧前额叶（BA10）** 核转录组中的 **AD 富集小胶质状态**：`CD74+ HLA-DRB1+ C1QB+ CD14+ APOE+`，**MHC-II 高**，女性富集。它与小鼠 **DAM** 及**人衰老小胶质**部分重叠但**与两者皆不同** —— 携带小鼠 DAM 参考里没有的人侧 AD 基因（`C1QB` / `CD14` / `APOE`）。同一 `APOE` 在**小胶质上调**却在**星形胶质下调**，是 bulk 组织无法恢复反向变化的经典反例。

## Contexts

### Homo sapiens · Prefrontal cortex (AD / snRNA-seq, post-mortem BA10)
- **RNA** (`10x Chromium 3' v2 snRNA-seq`, ROSMAP; 48 例，24 有病理 / 24 无病理，男女各半，年龄匹配 ~86–87 岁；见 [[mathys2019_ad_pfc_snrna_rosmap]]): +CD74[r1], +HLA-DRB1[r1], +C1QB[r1], +CD14[r1], +APOE[r1]
- **分群位置**：`Mic1` 是本文 **4 个 Mic 亚群**之一；Mic 大类以 `CSF1R`、`CD74` 界定；全图谱 40 个亚群（13 Ex / 12 In / 4 Ast / 5 Oli / 3 Opc / **4 Mic** + End + Per）[r1]
- **病理关联**：**AD 组富集**，属 AD-associated subpopulations 之列（同组：[[cortical_excitatory_neuron_ad_rich_ex4_lingo1]]、[[oligodendrocyte_ad_stress_oli0_cryab_qdpr]]、[[astrocyte_ad_reactive_ast1_clu_glul]]、`In0`、[[oligodendrocyte_progenitor_ad_opc1_mathys]]）[r1]
- **DEG 方向性**：Mic 大类的差异表达**以上调为主**，与神经元侧的净抑制相反（Ex ~75%、In ~95% 的 DEG 为抑制）—— 即「**神经元下调 / 胶质上调**」双向轴[r1]
- **性别偏倚**：**女性富集**（女性核在 AD 富集亚群 Ex4 / Ast1 / Oli0 / **Mic1** 中过表达）；镜像为**无病理亚群男性富集**（Ex6 / In2 / Ast0 / Oli1）[r1]。见 [[ad_sex_dimorphic_transcriptional_response]]
- **跨物种定位（本文的核心 caveat）**：`Mic1` 与**小鼠 disease-associated microglia（DAM）** 以及**人衰老小胶质**均有重叠，但**与两者都不等同** —— 它包含 `C1QB`、`CD14`、`APOE` 这类**人侧 AD 基因**，仅以小鼠 DAM 作参考会漏掉它们[r1]
- **`APOE` 的反向冲突（canonical 例）**：`APOE` 在**小胶质中上调**、在**星形胶质中下调** —— 这一对反向变化在 bulk 组织中不可恢复，也是「单细胞扰动大多为细胞类型私有」论断的直接证据[r1]。对照页：[[astrocyte_ad_reactive_ast1_clu_glul]]
- **SOM 模块归属**：Mic 中与病理**正相关**的基因-性状模块 **M7** 富集免疫/炎症与 **Aβ 清除**基因，并与 AD 风险位点 **`APOE` / `TREM2` / `MEF2C` / `PICALM` / `HLA-DRB1` / `HLA-DRB5`** 重叠；另有 `M6` 亦重叠 AD 风险因子；神经元侧 `M3` 与认知相关基因重叠但**与病理负相关**[r1]。见 [[ad_gene_trait_module_m7_microglia_m3_neuronal]]
- **阴性对照**：**PMI 与死亡年龄**基因集与 AD 病理模块**正交** —— 支持 M7/Mic1 轴追踪的是疾病而非死后间隔/年龄[r1]
- **统计功效注记**：低丰度胶质类型核数少 → DEG 数被系统性压低；且 bulk 去卷积中**小胶质代表性不足**（bulk 被 Ex 与 Oli 主导）[r1]
- **未做蛋白/原位验证**：本页的验证链为分选 `NeuN+` 核 RT-qPCR、ROSMAP bulk（n=484）、RNAscope；**IHC 验证对象是 `CRYAB`/`QDPR`**（白质少突胶质侧），**并未覆盖 Mic1 的 `CD74`/`HLA-DRB1`/`C1QB`/`CD14`/`APOE`**[r1]

## Distinguishing

- **vs [[microglia]]（稳态小胶质）**：稳态小胶质以 `P2RY12` / `TMEM119` / `CX3CR1` / `AIF1` / `CSF1R` / `TREM2` 与 `SALL1`/`SPI1` 调控子为锚；`Mic1` 的判别轴是 **MHC-II 高（`CD74`/`HLA-DRB1`）+ `C1QB` + `CD14` + `APOE`**。注意 `P2RY12`/`TMEM119` 在疾病相关小胶质中**下调**，故「`-P2RY12`」不能读作非小胶质[r1]。
- **vs 小鼠 DAM**：`Mic1` 与 DAM 有重叠但**不等同**，且含人侧独有 AD 基因（`C1QB`/`CD14`/`APOE`）—— **不得**用小鼠 DAM 参考模板替换本页[r1]
- **vs 人衰老小胶质**：同样部分重叠但不同；`Mic1` 是**AD 病理轴**上的富集态，不能只以「衰老」解释[r1]
- **vs [[macrophage]]（边界相关/浸润巨噬）**：`CD14` 也是单核/巨噬标志，因此 **`CD14+` 单独不构成 Mic1 判据**；须与 `CD74`/`HLA-DRB1`/`C1QB`/`APOE` 组合并按**脑实质小胶质**身份（`CSF1R+` 背景）判读[r1]
- **vs [[dendritic_cell]]**：`CD74`/`HLA-DRB1` 为 MHC-II 通用标志，**不是** DC 专属；小胶质 MHC-II 高 ≠ DC[r1]
- **vs [[astrocyte_ad_reactive_ast1_clu_glul]]**：两者同为 AD 富集、女性富集，但 `APOE` 极性**相反**（Mic1 上调 / Ast1 下调）—— 这是本文最重要的**细胞类型私有**判据[r1]
- **vs 其它 3 个 Mic 亚群（`Mic0`/`Mic2`/`Mic3`，本文未单立页）**：本文仅把 `Mic1` 标为 AD 富集 + MHC-II 高；`CD74` 同时是 **Mic 大类**门控，**不具亚群判别力**[r1]

## Annotation Pitfalls

- **人鼠 DAM 参考不可互换**：小鼠 DAM 缺失 `C1QB`/`CD14`/`APOE` 这类人侧 AD 基因，用 DAM-only 模板注释人 `Mic1` 会系统性丢基因并误判亚群边界[r1]
- **`CD74` 是 Mic 大类门控，不是 Mic1 专属**：Mic 大类即以 `CSF1R` + `CD74` 界定（本文）；把 `CD74+` 直接读作 `Mic1` 会把 4 个 Mic 亚群全并进来[r1]
- **bulk 组织不可复核本页**：① bulk 被 Ex/Oli 主导、**小胶质代表性不足**；② bulk **无法恢复反向变化**（`APOE` 小胶质↑ / 星形胶质↓）。任何用 bulk 做的 Mic1 去卷积/丰度结论均为**未获支持**[r1]
- **状态 vs 丰度不可辨识（本文自陈）**：snRNA-seq **不能区分「新细胞状态」与「差异亚群丰度 / 易损性」** —— `Mic1` 是 AD 中**新出现的状态**还是**选择性扩张/存活的既存亚群**无法判定[r1]。见 [[cell_state_vs_subtype_abundance_confound]]
- **单核阴性不作排除**：核捕获 dropout 使单核层面 `-CD74`/`-HLA-DRB1` 不构成排除证据；须簇级判读。且胶质核数少、DEG 功效低[r1]
- **因果未定**：作者的 caveats 明确不判定方向（神经保护 vs 致病；响应 vs 驱动）[r1] —— `APOE` 在此为上调**不等于**其为致病驱动。
- **无蛋白层验证**：本页全部 marker 为**核转录本**层面；`CD74`/`HLA-DRB1` 的蛋白共染在本文**未做**[r1]

## References

- [r1] Mathys, H., Davila-Velderrain, J., Peng, Z., Gao, F., Mohammadi, S., Young, J. Z., ... & Tsai, L.-H. (2019). Single-cell transcriptomic analysis of Alzheimer's disease. Nature, 570(7761), 332-337. 10.1038/s41586-019-1195-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **主 context 页**：[[mathys2019_ad_pfc_snrna_rosmap]]；`parent = microglia`（谱系/大类锚点）。
- **本体借用**：`cl_id = CL:0000129` 仅作层级锚定；粒度取 `cell_state`（AD 富集的 MHC-II-high 小胶质状态），非独立 `cell_type`。
- **命名**：`id` 用「AD + 亚群名 + 核心 marker」组织；原论文聚类标签 `Mic1` 已收入 `aliases`。
- **同批相关页**：[[ad_gene_trait_module_m7_microglia_m3_neuronal]]（M7 = 小胶质病理正相关的免疫/Aβ 清除模块，与 `APOE`/`TREM2`/`HLA-DRB1`/`HLA-DRB5`/`MEF2C`/`PICALM` 重叠）、[[ad_sex_dimorphic_transcriptional_response]]、[[cell_state_vs_subtype_abundance_confound]]、[[astrocyte_ad_reactive_ast1_clu_glul]]（`APOE` 反向对照）。
- **跨物种映射警示（要点化）**：`Mic1` ⊃ 部分 DAM ∧ 部分 aged microglia，但 **`Mic1` ≠ DAM ≠ aged**；任何把人脑小胶质状态直接命名成 DAM 的注释都应回到本页核对。
- 待补：`Mic1` 的 `P2RY12`/`TMEM119` 在本文中的相对水平；`CD74`/`HLA-DRB1` 蛋白层（IHC/流式）验证；4 个 Mic 亚群在 AD vs 对照样本中的逐样本组成学比例。