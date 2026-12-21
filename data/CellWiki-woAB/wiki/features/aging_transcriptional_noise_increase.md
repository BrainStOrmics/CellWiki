---
id: aging_transcriptional_noise_increase
type: feature
feature_kind: program
title: Aging Transcriptional Noise Increase (UMI-downsampled, expression-binned lowest-CV genes, Euclidean distance to cell-type mean; corroborated by 1-Spearman)
modalities: [rna]
aliases: [Transcriptional noise, Aging noise, Increased transcriptional variability, Loss of transcriptional constraint]
key_cells: [at2_aged_high_cholesterol_lipid_loaded, alveolar_macrophage_aged_gpnmb_spp1, airway_club_cell]
---

# Aging Transcriptional Noise Increase

> 衰老肺中**细胞类型内部**转录变异度上升：单细胞不再紧密围绕其细胞类型均值，被解释为**表观遗传约束丧失 / 转录调控去约束**。这是 [[angelidis2019_aging_mouse_lung_dropseq_proteomics]] 提出的**原创计量方法**，也是全库「衰老噪声」概念的方法学出处[r1]。

## Composition / Mapping

- **度量定义（三步）**[r1]：
  1. **UMI 降采样（downsampling）** 至统一深度 —— 消除测序深度差异；
  2. 取**按表达量分箱、箱内 CV 最低**的基因集合 —— 只用「本应最稳定」的管家型基因，排除「高变异 = 高表达」的伪相关；
  3. 计算每个细胞到**其细胞类型均值**的**欧氏距离**，作为该细胞的 noise score。
- **鲁棒性**：另用 **1 − Spearman**（与细胞类型均值的秩相关补值）作为替代度量复算；并以**按小鼠平均**（mouse-averaged）与**逐细胞**两种口径各算一遍[r1]
- **统计**：Wilcoxon 检验，**adj p<0.05**，在**大多数细胞类型**中 aged > young[r1]
- **解释**：作者读作**表观遗传约束的丧失（loss of epigenetic constraint）**，即同一 cell type 内单个细胞的转录程序被「放松」[r1]

## Cross-modal Behavior

- **RNA（Drop-seq，整肺）**：主读出模态；见 [[dropseq_scrna_whole_lung_angelidis2019]] [r1]
- **蛋白层未验证**：本特征**没有**蛋白层读出（无对应流式/IF/MS 度量）——属于「只有转录噪声」的结论，不得写成蛋白可变性证据[r1]
- **与蛋白稳态的呼应（弱）**：作者将噪声上升与 [[collagen_iv_mrna_protein_decoupling_aging]] 类「mRNA–蛋白解耦」并置讨论（转录波动↑、蛋白稳态主导），但二者是**独立观察**，不构成因果链[r1]
- **chromatin 层**：无 scATAC/组蛋白数据；「表观约束丧失」是**推论**而非染色质层测量[r1]

## Specificity & Pitfalls

- **不能排除技术来源**：作者用降采样 + 表达分箱 + 替代度量三重防守，但**环境 RNA（ambient soup）**、双体、解离应激在老年肺中的比例变化仍可能贡献噪声 —— 见 [[ambient_scgb1a1_soup_filtering_protocol]]。任何复用本特征的下游页面须同时报告这三个防守步骤[r1]
- **「噪声↑」≠「某个基因↑」**：这是**分布层**特征，不可翻译成单个 marker 的上调；与 [[lung_inflammaging_il6_il1b_tnf_ifng_axis]] 的「均值位移」是**两条独立的轴**（均值 vs 方差）[r1]
- **细胞类型差异是连续的**：多数类型显著但强度不等；**2 型肺泡上皮（AT2）为范例**（[[at2_aged_high_cholesterol_lipid_loaded]]），不可把所有类型写成同等噪声上升[r1]
- **与「衰老 = 更少变异」的直觉相反**：同类型内变异**增加**而类型间身份保持（跨鼠 silhouette −0.074 说明簇结构年龄中性）—— 两者的并存正是本特征的定义[r1]
- **勿与衰老相关的 cell-state 比例变化混淆**：若老年组某类型内出现新的稳定 substate（如 [[alveolar_macrophage_aged_gpnmb_spp1]]），该 substate 本身会抬高「同类型内距离」——噪声上升**可能是未解析 substate 的混合物表现**，需先用 substate marker 排除[r1]

## References

- [r1] Angelidis, I., Simon, L. M., Fernandez, I. E., Strunz, M., Mayr, C. H., Greiffo, F. R., ... & Schiller, H. B. (2019). An atlas of the aging lung mapped by single cell transcriptomics and deep tissue proteomics. Nature Communications, 10, 963. 10.1038/s41467-019-08831-9 | year: 2019 | if: 14.7 | weight: 11.2

## Notes

- **为何建 feature 页而非塞进 cell_identity**：这是**跨细胞类型的 program**，且方法论（降采样 + 表达分箱 + 双度量）本身可复用；任何后续「衰老噪声」结论都应以本页的防守步骤为最低标准[r1]
- **落地实现要点**：降采样必须按 **UMI 计数**而非基因数；分箱须按**表达量**分层（否则 CV 与均值强相关）；欧氏距离须在**降采样后的标准化空间**内计算[r1]
- **待补**：人与小鼠的同度量对照；与 scATAC 的染色质可及性方差直接关联；单细胞谱系条码（lineage tracing）检验「噪声↑ = 约束丧失」的因果方向[r1]