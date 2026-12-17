---
id: schwann_sc5_myelin_ncmap_prx_myelinating
type: cell_identity
granularity: cell_state
title: Vestibular Schwannoma Schwann Cell Subgroup SC-C5_Myelin — KCNJ10+ GJB1+ MBP+ NCMAP+ PRX+ Non-Dense-Myelin Myelinating State (G2-phase-enriched, TF activity highest, pseudotime origin; SOX10+)
aliases: [SC-C5, SC-C5_Myelin, SCC5, Schwann SC-C5_Myelin, VS myelinating Schwann cell, NCMAP+ PRX+ Schwann cell, non-dense myelin Schwann cell (VS)]
cl_id: CL:0002573
parent: schwann_cell
confused_with: [schwann_prx_myelinating_mature, schwann_sc1_sc3_hla_dpb1_dra_antigen_presentation, schwann_sc6_fbxw7_dna_damage_repair_state, schwann_novhi_axonogenic]
core_signature:
  rna:
    pos: [KCNJ10, GJB1, MBP, NCMAP, PRX, SOX10]
    lo: [L1CAM]
    neg: [HLA-DPB1]
---

# Vestibular Schwannoma Schwann Cell Subgroup SC-C5_Myelin — KCNJ10+ GJB1+ MBP+ NCMAP+ PRX+ Non-Dense-Myelin Myelinating State

> The **myelinating / axon-support pole** of the vestibular-schwannoma Schwann-cell compartment: `KCNJ10+ GJB1+ MBP+` with the **non-dense myelin markers `NCMAP` + `PRX`**, `L1CAM`-low, `SOX10+`. **Mostly G2 phase**, carries the **highest DoRothea TF activity of any SC subgroup**, and — together with [[schwann_sc6_fbxw7_dna_damage_repair_state]] — sits at the **pseudotime origin**, proposed as the differentiation-competent pole that maintains normal vestibular-nerve myelin biology.

## Contexts

### Homo sapiens · Vestibulocochlear nerve (Vestibular schwannoma / SC-C5_Myelin)
- **RNA** (`10x Chromium 3' v3 scRNA-seq`, 3 tumors VS1–VS3): +KCNJ10[r1], +GJB1[r1], +MBP[r1], +NCMAP[r1], +PRX[r1], +SOX10[r1], lo:L1CAM[r1]（SC-C1 为 `L1CAM/NCAM1`-high，SC-C5_Myelin 为 `L1CAM`-low）[r1]
- **RNA** (`10x`): +MT-ATP6[r1], +IFI27[r1]（SC-C1/2/3/6 亦高；SC-C4/C5 一侧在论文中写作 IFI27-**low** —— 见 Annotation Pitfalls 的极性冲突）[r1]
- **Cell cycle**: 多数细胞处于 **G2 phase**[r1]
- **Motif/TF program** (`DoRothea` 推断，**SC 亚群中活性最高**): NR2C2, TBP, USF1, E2F4, MYC, CREB3, SP1, NR2F1, BACH2, CREM, TEAD4, ZKSCAN1, PKNOX1, PRDM14, GABPA, ZNF384, MYOD1, KLF4, NFE2, ELF1, KLF1[r1]
- **Pseudotime** (`Monocle-style`): **SC-C5_Myelin 与 SC-C6_FBXW7 位于轨迹起点**，由此分出三条发散分支（State 1–8 分布于各支）[r1]
- **Functional module** (`GO`): myelination、受损神经元存活促进、axon regeneration[r1]
- **Pathway** (`GSVA`): 在 MMR/BER/NER 与 ABC transporter 四通路上为**阴性**（阴性于 SC-C1/C2/C4；唯一阳性者为 SC-C6）[r1]
- **Cell–cell communication** (`CellPhoneDB`, p<0.05): 论文未报本状态为高权重配体端发送者；VS 的 CXCL/CCL 发送端为成纤维细胞与中间型单核细胞[r1]

## Distinguishing

- **vs [[schwann_prx_myelinating_mature]]**: 本页在 `PRX+` 髓鞘骨架之上加了 **`NCMAP+`（非致密髓鞘标记）**、`KCNJ10/GJB1/MBP`-high 与 `L1CAM`-low 的肿瘤内状态限定；成熟髓鞘参照页无 `NCMAP` 与肿瘤语境限定[r1]。
- **vs [[schwann_sc1_sc3_hla_dpb1_dra_antigen_presentation]]**: 对立极。后者 `HLA-DPB1/HLA-DRA/S100A6`-high、`L1CAM/NCAM1`-high、`KCNJ10/GJB1/MBP`-low；本状态相反[r1]。
- **vs [[schwann_sc6_fbxw7_dna_damage_repair_state]]**: 同为伪时序起点，但 SC-C6 是**唯一 `FBXW7+`** 且**唯一 MMR/BER/NER/ABC transporter GSVA 阳性**者；本状态无 FBXW7 与 DNA 修复富集，以髓鞘 + G2 相为特征[r1]。
- **vs [[schwann_novhi_axonogenic]]**: 二者都读作 "axon-support" 语义，但标志基因集互不重合（`KCNJ10/GJB1/MBP/NCMAP/PRX` vs `NOV` 轴），**不可互替**；且本页来自不同数据集（Chu 2022 10x vs Dong 2025 BD Rhapsody/空间），未做跨数据集共嵌[cross-context, 非本页 r1 结论]。
- **vs [[schwann_sc4_ccr5_ccl5_chemokine_high]]**: SC-C4 以 chemokine activity GO + 相对 `CCL5` 高为限定；本状态不以趋化因子输出为特征[r1]。

## Annotation Pitfalls

- **标签书写不一致**: 论文将本亚群写作 `SC-C5_Myelin` / `SC-C5` / `SCC5` 三种形式；同源簇名一律收入 aliases[r1]。
- **`FOXA2` 文本/图矛盾（作者未解决）**: 正文把 `FOXA2` 列为 SC-C5 高活性 TF，但 **DoRothea 热图中 SC-C5 的 FOXA2 打分低**；本库**不将 FOXA2 写入 `core_signature`**，亦不作为门控[r1]。
- **`IFI27` 极性在同一篇内不一致**: 一段文字把 `IFI27` 列为 SC-C1/2/3/6 高、SC-C4/C5 低；另一处描述 SC-C5 为 `IFI27` 阳性。**两说并存**，`IFI27` 不可作 SC-C5 的判别基因[r1]。
- **G2 相比例 ≠ 增殖结论**: 「多数 G2」来自细胞周期打分（Seurat 层），未做 Ki-67/EdU 原位验证；G2 富集可能混有轨迹顺序效应[r1]。
- **最高 TF 活性 ≠ 最高转录输出**: DoRothea 是基于 motif/基因共表达**推断**的 TF 活性，与蛋白层活性无关[r1]。
- **伪时序起点 = 转录相似度，非方向性证据**: Monocle-style 伪时序给出的是**拓扑起点**，不能据此断言 SC-C5 是真实祖细胞；作者亦仅表述为 "proposed differentiation-competent pole"[r1]。
- **无正常前庭神经对照**: 「维持正常前庭神经髓鞘生物学」的比较基线来自既有文献，**非本文自采正常神经 scRNA**；n = 3 例肿瘤[r1]。
- **零湿台验证**: `NCMAP`、`PRX`、`PKNOX1` 等亚群判据均无功能实验支撑（作者明言尚需功能实验）[r1]。

## References

- [r1] Chu, Y., et al. (2022). Single-cell sequencing reveals the cell map and transcriptional network of sporadic vestibular schwannoma. Frontiers in Molecular Neuroscience. 10.3389/fnmol.2022.984529 | year: 2022 | if: 3.5 | weight: 1.5
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- **谱系锚点**: `CL:0002573`（Schwann cell）[r2]；经 `parent: schwann_cell` 挂接。
- **中文/写作提示**: 引用时写全 `SC-C5_Myelin（Chu 2022, 10x 3' scRNA, n=3 VS）`，并同句标注 `FOXA2 文本/热图矛盾` 与 `IFI27 极性冲突`，避免被下游页面当作稳定门控搬运。
- 队列页：[[chu2022_sporadic_vestibular_schwannoma_scrna_3tumor]]；管线：[[scrna_10x_3p_vs_qc_scdblfinder_progeny_dorothea_workflow]]。
- TF 活性与 G2 相的定量细节为**补充材料级**分辨率。