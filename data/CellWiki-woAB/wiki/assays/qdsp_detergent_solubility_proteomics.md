---
id: qdsp_detergent_solubility_proteomics
type: assay
title: QDSP — Sequential Detergent-Solubility Profiling Proteomics (extract-fraction shotgun MS; PC1=fraction, PC4=age, 432 secreted proteins)
modality: protein
aliases: [QDSP, Quantitative detergent solubility profiling, Sequential detergent extraction proteomics, detergent-solubility proteome]
---

# QDSP — Sequential Detergent-Solubility Profiling Proteomics

> 用**连续去垢剂提取**把同一份肺组织切成若干**溶解度组分**，再逐组分做 shotgun MS：把「蛋白有多少」和「蛋白被交联/不可溶到什么程度」拆成**两个可分离的读出轴**。是 [[angelidis2019_aging_mouse_lung_dropseq_proteomics]] 中与整组织 shotgun 蛋白质组**互补**的第二条蛋白臂[r1]。

## Detection Biases

- **分轴而非分基因**：PCA 显示 **PC1 = 提取组分（fraction）**、**PC4 = 年龄（age）** —— 即**溶解度轴与年龄轴在统计上可分离**，但年龄信号落在 PC4（**解释度较低**），故只看「溶解度改变数目」会低估年龄效应[r1]
- **只看溶解度会漏掉丰度效应**：多数 ECM 蛋白**并未**发生交联/溶解度改变；例如 [[collagen_iv_mrna_protein_decoupling_aging]] 的 IV 型胶原**溶解度不变**，说明其老年升高是**丰度效应而非不溶化**[r1]
- **分泌蛋白子集**：PCA 基于 **432 个分泌蛋白**（secreted proteins）构建 —— 结论**外推到胞内/膜蛋白需重新建模**[r1]
- **蛋白鉴定平台**：Q-Exactive shotgun MS + **MaxQuant 1.4.3.20**（与整组织蛋白臂同批），数据 PRIDE **PXD012307** [r1]

## QC & Artifact Signals

- **改变数量**：**74 个蛋白（其中 8 个 ECM）检出溶解度改变**（3-mo vs 24-mo，n=4/age）[r1]
- **方向性解读必须与丰度臂联读**：一个蛋白「溶解度改变」既可能是交联改变，也可能是丰度下降后组分占比重排 —— 必与整组织 shotgun 定量交叉[r1]
- **ECM 整体结论是阴性为主的**：既有的「衰老 = 广泛 ECM 交联」直觉在本数据中**不成立**（大多数 ECM 溶解度未变）[r1]
- **分母小**：8 个 ECM 溶解度改变蛋白不足以支撑通路级富集，只可作**个案（case-based）**陈述[r1]

## Cross-modal Alignment

- **与其他模态的对照口径**：本臂读出 = **溶解度**；[[collagen_iv_mrna_protein_decoupling_aging]] 的读出 = **丰度**（且 mRNA 为反向）；两者均为蛋白层，但**不可互相替代**（溶解度不变 ≠ 丰度不变）[r1]
- **与 Matrisome 丰度臂配对**：32 个 matrisome 蛋白的改变由**整组织 shotgun 丰度**定义，其中**少数**另有溶解度改变（如 [[aged_lung_matrisome_remodeling_32_proteins]] 记录的 XIV 型胶原与 Fraser 复合物）—— 联合读法才是「基质老化」的完整图景[r1]
- **RNA 侧无法替代**：本臂为纯蛋白读出，与 scRNA/bulk 的 mRNA 方向**允许不一致**（见 [[collagen_iv_mrna_protein_decoupling_aging]]）[r1]

## References

- [r1] Angelidis, I., Simon, L. M., Fernandez, I. E., Strunz, M., Mayr, C. H., Greiffo, F. R., ... & Schiller, H. B. (2019). An atlas of the aging lung mapped by single cell transcriptomics and deep tissue proteomics. Nature Communications, 10, 963. 10.1038/s41467-019-08831-9 | year: 2019 | if: 14.7 | weight: 11.2

## Notes

- **为何值得单列 assay 页**：常规 shotgun MS 只给**总量**；QDSP 把「量」与「可溶性/交联」解耦，是判断「基质老化是 proteostatic 还是 crosslinking」的关键实验设计[r1]
- **互补臂**：整组织 shotgun（5,212–5,138 proteins；213 regulated, FDR<10%）—— 见 [[angelidis2019_aging_mouse_lung_dropseq_proteomics]] [r1]
- **项目与上下文**：[[angelidis2019_aging_mouse_lung_dropseq_proteomics]]；数据 PRIDE **PXD012307** [r1]
- **待补**：QDSP 与丰度臂的联合生成模型；人肺组织的可比溶解度分级（当前无）[r1]