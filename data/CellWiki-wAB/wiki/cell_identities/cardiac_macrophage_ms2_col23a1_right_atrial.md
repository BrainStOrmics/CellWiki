---
id: cardiac_macrophage_ms2_col23a1_right_atrial
type: cell_identity
granularity: cell_state
title: Right-Atrial-Biased Cardiac Macrophage M-S2 (COL23A1+; 94.0% Right Atrial)
aliases: [M-S2, M_S2, M-S2 (COL23A1+), Right atrial macrophage M-S2, RA-biased cardiac macrophage]
cl_id: CL:0000235
parent: macrophage
confused_with: [cardiac_resident_macrophage_ms1_rbpj_f13a1, macrophage, monocyte, cardiac_activated_fibroblast_fb4_postn]
core_signature:
  rna:
    pos: [COL23A1, CD163, MRC1, COLEC12, MARCH1, SLC11A1]
    neg: [CD3E, MS4A1]
---

# Right-Atrial-Biased Cardiac Macrophage M-S2

> 成人人心巨噬细胞（cluster 8，常驻表型）中**腔室印记最清晰**的亚簇：**`COL23A1+`（AUC 0.65）**，且 **94.0% 的 M-S2 核来自右心房（RA）**[r1]。M-S2 与 [[cardiac_resident_macrophage_ms1_rbpj_f13a1]] 共享 cluster 8 的常驻门控（`CD163+ MRC1+ COLEC12+ MARCH1+ SLC11A1(NRAMP1)+`），因此它的身份是**常驻巨噬 × 右心房腔室偏倚**的联合体，而不是另一条髓系谱系。

## Contexts

### Homo sapiens · Heart (adult, normal — chamber-stratified lateral wall biopsy)
- **Assay / atlas frame** (`snRNA`, 10x Genomics 3′ v2): 287,269 nuclei，7 例神经学判定脑死亡器官供体（4 女 / 3 男），**四腔室侧壁**（LA/RA/LV/RV）采样，MAGNet 冷停搏、4 h 内冻存；CellRanger 2.1.1 → CellBender v0.1 → scVI → Louvain res 1.0，17 簇 / **9 大细胞类型** / >20 亚簇[r1]
- **RNA** (`snRNA`, M-S2 subcluster marker): +COL23A1[r1] —— **AUC 0.65**，恰在本文**亚簇层级判据**上（AUC >0.65 且 lnFC >0.50），因此这是**中等区分度**而非高特异 marker
- **RNA** (`snRNA`, cluster 8 / resident macrophage parent gate): +CD163[r1], +MRC1[r1], +COLEC12[r1], +MARCH1[r1], +SLC11A1(NRAMP1)[r1]（AUC 0.84 / 0.85 / 0.72 / 0.72 / 0.74）
- **Chamber imprint (quantitative)**: **94.0% 的 M-S2 核来自右心房**——本文中免疫区室内腔室偏倚最极端的亚簇[r1]
- **Chamber-axis frame** (`non-CM chamber DEGs`): 本文自陈 **RA 是跨谱系最分歧的腔室**（fibroblast 765 > endothelial 354 > **macrophage 320** > pericyte 125）→ [[cardiac_chamber_transcriptional_asymmetry_lv_rv_symmetry]][r1]。M-S2 的 RA 偏倚与这一全局格局一致
- **Gene-expression caveat（direction flipping）**: 本文报告**方向翻转基因**在非心肌细胞同样存在（fibroblast `CILP`/`ITGBL1`，endothelial `ZNF385D`）——即某基因在 atrial 与 ventricular 对比下符号相反。因此**任何按"心房高 = RA 高"的读法都须核对对比轴**；M-S2 的 94.0% 是**来源占比**统计，不是 DEG 符号
- **Statistic identity (关键)**: **94.0% 是"细胞来源腔室占比"，不是差异表达效应量**。这两类统计量在本库内必须分开记账（参见 `## Annotation Pitfalls`）
- **Excluded / artifact neighbours**: 胞质碎片簇（clusters 5/12、CM-S5、EC-S5）与异型双细胞被单列剔除 → [[cytoplasmic_fragment_artifact_cardiac_snrna]]；M-S2 为保留亚簇。去背景流程见 [[cellbender_ambient_background_removal_cardiac_snrna]]
- **Spatial / niche**: 本数据集**无空间模态**（无 Visium / smFISH / IHC），故 M-S2 的解剖微环境（心耳/梳状肌/窦房结区）**不可**由本页支撑

## Distinguishing

- **vs [[cardiac_resident_macrophage_ms1_rbpj_f13a1]]（M-S1）**: M-S1 为 `RBPJ+ F13A1+`（AUC 0.85 / 0.84）且**无腔室偏倚**；M-S2 为 `COL23A1+`（AUC 0.65）且 **94.0% RA**。两者**共享** cluster 8 常驻门控（`CD163/MRC1/COLEC12/MARCH1/SLC11A1`）—— 这意味着**肺/肝式"常驻 marker"在本图谱无法区分 M-S1 与 M-S2**，判别必须落到 `RBPJ/F13A1` vs `COL23A1` + 腔室来源。**禁止**因两者同父簇而合并，也禁止把 `COL23A1+` 当作泛常驻巨噬 marker。
- **vs [[macrophage]]（泛巨噬门控）**: 泛巨噬为 `CD68+ C1QA/B/C+ APOE+`[r1]；M-S2 的判别轴是 `COL23A1` + RA 来源。`CD163`/`MRC1` 属**父簇**门控，不专属 M-S2。
- **vs [[monocyte]]**: 单核侧为 `S100A8/A9+ FCN1+`；本数据集未把 M-S2 归入单核。注意本页**不主张** M-S2 为单核来源（无谱系追踪或克隆证据）。
- **vs [[cardiac_activated_fibroblast_fb4_postn]] / 间质细胞**: `COL23A1` 是**胶原 XXIII 型 α1 链**，属 *胶原基因* —— 成纤维侧大量表达胶原模块（`COL1A1/COL1A2/COL3A1`）。因此 **`COL23A1+` 单独阳性存在"胶原基因误读为成纤维"的风险**：本页判型必须同时确认 `+PTPRC`（免疫）/ `-DCN`（非成纤维）。反之，成纤维激活态（本数据集 FB-S4 的 `ADAMTS4/VCAN/AXL`）不得因同带 `VCAN` 之类胶原基质基因而与 M-S2 混。
- **vs [[cardiac_endocardial_ec_bmx_npr3_ecs2]] / EC**: 内皮侧 `PECAM1+ VWF+`；M-S2 为 `+PTPRC`/`-PECAM1`。
- **AUC 0.65 的读法**: 这是**亚簇阈值临界值**，与 M-S1 的 0.85 不在同一档；说明 `COL23A1` 的区分度**弱**。作者自陈 AUC 不蕴含"其他细胞类型不表达"，故本页的**主要身份证据是腔室来源占比（94.0% RA），而非 COL23A1 的 AUC**。

## References

- [r1] Tucker, N. R., Chaffin, M., Bedi, K. C., Papangeli, I., Akkad, A.-D., Arduini, A., ... & Ellinor, P. T. (2020). Transcriptional and Cellular Diversity of the Human Heart. Circulation, 142(5), 466-482. 10.1161/CIRCULATIONAHA.119.045401 | year: 2020 | if: 35.5 | weight: 32.5

## Notes

- **粒度选择**：本页定为 `cell_state`（`parent: macrophage`），因为 M-S2 是 **cluster 8 常驻巨噬父簇之下的一个亚簇**，其定义轴是**腔室偏倚（94.0% RA）** + `COL23A1`，非独立谱系或独立 CL 术语；`cl_id: CL:0000235` 借用自父代巨噬细胞本体术语。
- **命名去除论文前缀**：`M-S2` 为 Tucker 2020 的簇标签，已收入 `aliases`；跨论文通用名写作 "right-atrial-biased cardiac macrophage"，**跨图谱引用应写全 "Tucker 2020 M-S2"**。
- **"94.0% RA" 是来源占比，不是 DEG 效应量（最重要的读数纪律）**：该数字描述**细胞在四腔室中的归属分布**，与"M-S2 在 RA 高表达某基因"是两种统计。本库内不得把它写成"RA 富集 94% 倍数"（作者未给出 M-S2 在各腔室的**相对富集度**，只给了来源构成）。若需富集度，应在原始数据上以**每腔室内 M-S2 占比**重算 —— 作者未报告该项。
- **腔室来源占比 ≠ 组织丰度**：四腔室侧壁采样量并不均衡（56 个文库生成、**44 个通过 QC**），各腔室的经济核数不同；因此 94.0% 是**测到的 M-S2 核的来源构成**，不等同于"RA 巨噬中 94% 是 M-S2"，也不等同于 RA 内 M-S2 的**绝对细胞数**。
- **`COL23A1` 是胶原基因 → 判型交叉污染风险**：该基因属胶原 α 链家族，与成纤维细胞大量表达的间质胶原共用基因家族命名；因此**不得**单凭 `COL23A1+` 判 M-S2，必须同时用 `+PTPRC` / `-DCN` 定位髓系。
- **"RA 最分歧腔室"的全局格局与本页的独立性**：本文跨谱系比较给出 RA 是最分歧腔室（macrophage 320 个腔室 DEG）→ [[cardiac_chamber_transcriptional_asymmetry_lv_rv_symmetry]]。但**本页的 94.0% 是来源构成统计，与该 DEG 计数无因果/推导关系**；两者只能作为**互相一致的旁证**并列，不可互证为同一来源。
- **3′ poly-A 偏置 & 核 RNA 偏置**：本文为 3′ 端核转录组，**系统性欠读非 poly(A) 化转录本**；胞浆/短寿命转录本读数偏低，缺失不得读作阴性（见 [[snrna_seq]]）。
- **ambient 与错配**：本数据集 ambient 污染可把腔室限制性转录本错配到其他细胞类型（作者举例：*NPPA* 出现在 FB-S2、*VWF* 出现在 P-S2）[r1]。**对 M-S2 这一腔室敏感簇尤其致命**：心房本底转录本（如 NPPA 类）外溢可能伪造腔室印记 —— 故本文先做 CellBender 去背景（见 [[cellbender_ambient_background_removal_cardiac_snrna]]），但**去背景后仍须核对**。
- **稀有亚簇的功效上限**：本文自陈**稀有细胞类型差异表达功效不足**（7 供体、4 女 / 3 男）；故本页**不写** M-S2 的疾病扩增、性别差异或 chamber DEG 明细。本文 macrophage 全域仅 3 个性别相关 DEG（含 chrX/Y）→ [[cardiac_sex_specific_expression_neb_znf827_crispld2]]。
- **无空间模态、无原位验证**：M-S2 的"右心房"身份来自**活检采样标签 + 去背景后的转录组聚类归属**，没有原位验证；不得据此主张"右心房存在独特的巨噬生态位"。
- **与本库其他"腔室印记"结论的边界**：本文另有 **EC-3 = 88.2% 右心房**的内皮亚簇，属**同向旁证**（同一扫描的免疫与内皮区室各有一个 RA 偏簇）；但二者是不同谱系、不同统计单元，**不得合并成一个"RA 印记细胞"条目**。