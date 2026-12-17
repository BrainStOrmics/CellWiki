---
id: fetal_liver_hsc_mpp_central_node
type: cell_identity
granularity: cell_state
title: Fetal Liver HSC/MPP Central Node (CLEC9A+ HLA-DRA+ MLLT3-high)
aliases: [HSC/MPP, FL HSC/MPP, Central HSC/MPP node, HSC MPP central node, fetal liver HSC, LT-HSC-like FDG base, lymphoid-primed ST-HSC-like, erythroid-biased HSC/MPP, myeloid-biased HSC/MPP]
cl_id: CL:0000034
parent: null
confused_with: [memp_megakaryocyte_erythroid_mast_progenitor, fetal_neutrophil_myeloid_progenitor, fetal_b_lineage_continuum_preprob_to_b]
core_signature:
  rna:
    pos: [CLEC9A, HLA-DRA, MLLT3, CD34, SPINK2, HLF]
    neg: [MPO, ELANE, MS4A1, HBB]
  protein:
    pos: [CD34]
    neg: [CD38, CD45RA]
---

# Fetal Liver HSC/MPP Central Node (CLEC9A+ HLA-DRA+ MLLT3-high)

> 人类胎儿肝造血中枢节点：FACS 门控 `CD34+ CD38-`（SVM 验证该门内 ~85% 为该群），转录层以 **`MLLT3` 最高** 的 LT-HSC-like 态作为 force-directed graph 的**基底节点**，并由 `CLEC9A`、`HLA-DRA` 进一步锚定[r1]。该节点不是一个单一静止态，而是**沿红系/髓系/淋系三条分支同时预启动（primed）**的连续体，其输出潜力随孕周发生内在的、三孕期依赖的切换（见 [[hsc_mpp_gestational_potency_switch_trilineage_decline]]）[r1]。

## Contexts

### Homo sapiens · Liver (fetal / 6–17 PCW)
- **RNA** (`10x 3' v2`, 14 livers, Harmony 按 7–8 / 9–11 / 12–14 / 15–17 PCW 四段分箱校正): +CLEC9A[r1], +HLA-DRA[r1], hi:MLLT3[r1], +CD34[r1], +SPINK2[r1], +HLF[r1], -MPO[r1], -ELANE[r1]
- **LDG/FDG 基底**：central node 的 FDG 基底对应一个 **LT-HSC-like** 状态（`CLEC9A`+、`HLA-DRA`+、**`MLLT3` 表达最高**）[r1]；`MLLT3` 高表达是本群最重要的正门控（哺乳动物 HSC 自我更新相关）[r1]
- **亚簇（early priming，非终末命运）**：同一 central node 内解析出 ① **LT-HSC**、② **lymphoid-primed ST-HSC-like**、③ **erythroid-biased（Mmp2-like）**、④ **myeloid-biased（Mmp3-like）** 四个状态的转录预启动——即**三条分支的分化偏向在读出的第一站即已存在**，而非由下游决定[r1]。小鼠命名（`Mmp2`/`Mmp3` 样）只作类比标签，**不可**当作人类 marker 搬运
- **FACS 门控验证（SVM/Random Forest，48 / 4,471 HVGs）**：`CD34+ CD38-` 门内 ~85% 为该群；`CD34+ CD38- CD45RA+`（MLP 门）**亦大部分落入 HSC/MPP**，因为对应 lymphoid-primed 状态；`CD34+ CD38+` 方为下游祖细胞[r1]
- **跨平台一致**：SMART-seq2 分选 349 个 FACS 门控细胞投影到 10x 的同群与早期祖细胞上（FDG 共嵌入），确认 droplet 定义成立[r1]
- **孕周依赖：静息度加深**：流式 `Ki67- DAPI-`（G0）比例**随孕周升高**（12–14 vs 7–8 PCW，**p=0.0136**）；胎儿肝/yolk sac 祖细胞整体比脐血与成人 BM HSC 更增殖（`MKI67`+，**p<0.0001**；vs 成人 BM p=0.0076）[r1]
- **相对脐血/成人 BM 的差异模块**：**↑HSPA1A**（蛋白质稳态/基因组完整性应激模块）、**↓HLA-B**（MHC-I 低；同轴对比 `ANXA1`、`DUSP1`）[r1]
- **同源比较**：胎儿肝 HSC/MPP 在 FDG 上向下连接 [[memp_megakaryocyte_erythroid_mast_progenitor]]、[[fetal_neutrophil_myeloid_progenitor]]、[[fetal_b_lineage_continuum_preprob_to_b]]、[[fetal_nk_ilc_precursor]] 与早期髓系前体，PAGA 连通性为这些分化边提供拓扑支持[r1]
- **微环境轴**：**HSC/MPP `NFKBIA` 随孕周下降**，与 Kupffer 细胞 **`TNFSF13B`（BAFF）随孕周上升** 呈相关（**p=0.0245**），被作者作为 B 系允许性生态位的候选轴[r1]（见 [[fetal_b_lineage_continuum_preprob_to_b]]）

### Homo sapiens · Non-lymphoid fetal tissues (Skin / Kidney / Yolk sac)
- **RNA** (`10x 3' v2`): HSC/MPP **在 NLT（胎儿皮肤 n=7、胎儿肾 n=3）中缺失**；NLT 内可见的 B 系细胞只从 pro-B/pre-B 起，**无 HSC/MPP 与 pre pro-B**——与肝/卵黄囊播种后原位成熟一致[r1]
- **Yolk sac** (2–3 PCW, n=3): 存在 `MKI67`+ 的原始祖细胞群，比脐血/成人 BM 更增殖（p<0.0001）[r1]

## Distinguishing

- **vs [[memp_megakaryocyte_erythroid_mast_progenitor]]**: MEMP 是 PAGA 上位于 HSC/MPP 下游的第一个共有祖细胞（红系-巨核-肥大三能），并携带明确的谱系规格化模块（红系 `TAL1/KLF1`；巨核 `F11R/PBX1/MEIS1`；肥大 `HES1`）；HSC/MPP 本身**缺少**这些定型模块，其红系/髓系偏向只是「biased priming」而非已规格化[r1]。判读时：`+SPINK2` 与 `+MLLT3`、`+CLEC9A` 支持 HSC/MPP，出现 `KLF1/TAL1` 或 `F11R/PBX1/MEIS1` 则应下移到 MEMP[r1]
- **vs [[fetal_neutrophil_myeloid_progenitor]]**: 后者以颗粒酶基因模块 `AZU1/PRTN3/ELANE/MPO` 与 `LYZ` 定义（myeloid-biased 分支的实际下游），HSC/MPP 为 `-MPO -ELANE`[r1]
- **vs [[fetal_b_lineage_continuum_preprob_to_b]] 的 pre pro-B**: pre pro-B 仍保留 `CD34` 与 `SPINK2`，故与 HSC/MPP **共标**；分界在 `IGLL1` 上调与 `MLLT3`/`CLEC9A` 下降，以及 HSC→B 转换基因 `SPIB/SP100/CTSS` 的出现[r1]。**不得仅凭 `CD34+ SPINK2+` 判为 HSC/MPP**
- **vs [[fetal_pdc_precursor_mixed_origin]] / [[fetal_dc1_dc2_clec9a_aoah]]**: `CLEC9A` 在本群与 DC1 均阳（不同原因：前者为 HSC 态标注，后者为 cDC1 定义），须以 `MLLT3`/`CD34` 与 `BATF3/ID2/CLEC11A`（DC 模块）区分[r1]
- **种属与时期限制**：`Mmp2-like` / `Mmp3-like` 为**小鼠 HSC 亚型命名类比**，本文数据中只是转录偏向的注释，不可作为人类 surface/marker 判据[r1]

## References

- [r1] Popescu, D., Botting, R. A., Stephenson, E., Green, K., Webb, S., Jardine, L., ... & Haniffa, M. (2019). Decoding human fetal liver haematopoiesis. Nature, 574(7778), 365-371. 10.1038/s41586-019-1652-y | year: 2019 | if: 50.5 | weight: 47

## Notes

- **采样窗口**：6–17 PCW（Carnegie 分期 ≤8 PCW，>8 PCW 用足长/膝跟长）；肝定植 ~3–4 PCW、BM 定植 ~11 PCW、BM 于 ~20 PCW 后主导——本群的「红系主导 → 淋/髓系输出」切换发生在此窗口内[r1]
- **本群是「状态」不是「终末类型」**：`granularity: cell_state`。四个亚簇为同一节点的转录预启动状态，暂不单建 `cell_identity` 子页；若后续文献将某一偏向解析为稳定类型，则拆页并以 `parent` 挂接本页
- **Caveat — 频率不可直接读作组织丰度**：细胞类型频率统计用负二项回归 + bootstrap 校正 FACS 分选门组成；肝组成再按 CD45+/CD45− 分选比例校正（p<0.05–0.0001）。单细胞 vs 双细胞比例差异显著（p=0.0194），影响 HSC/巨噬/红系共识别[r1]
- **Caveat — 粒细胞缺席**：胎儿肝中成熟中性粒/嗜碱/嗜酸粒细胞缺失（见 [[fetal_liver_granulocyte_absence_caveat]]），故本群的髓系读出只能到祖细胞层，不能据「无成熟粒细胞」推断髓系潜能缺失[r1]
- **临床/转化**：354 个 IUIS 先天性免疫缺陷基因中 **315 个**在本肝数据集中检出，且**信息密度最高处在早期淋巴/T 淋巴细胞簇**（见 [[early_lymphoid_t_lymphocyte_gata3]]）[r1]
- **Conflict status**：本批为单篇文献入库，与既有 `[r1]..[rK]` 无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目
- Related: [[memp_megakaryocyte_erythroid_mast_progenitor]], [[fetal_neutrophil_myeloid_progenitor]], [[fetal_b_lineage_continuum_preprob_to_b]], [[hsc_mpp_gestational_potency_switch_trilineage_decline]]; context [[popescu2019_human_fetal_liver_haematopoiesis]]