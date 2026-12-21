---
id: at2_aged_high_cholesterol_lipid_loaded
type: cell_identity
granularity: cell_state
title: Aged Alveolar Type 2 Cell State (MHC-I-high, Scd1-high, Nrf2-high, SREBP-active/low-Insig1 cholesterol biosynthesis, mTOR-high, neutral-lipid-accumulated; 121 DE genes)
aliases: [Aged AT2, Aging AT2 state, AT2 (aged), AT2-age, Lipid-laden AT2, Cholesterol-high AT2, 衰老AT2, 老化肺泡II型细胞, AT2_old, ATII (aged 24 mo)]
cl_id: CL:0002063
parent: at2_quiescent_wif1_hhip
confused_with: [at2_quiescent_wif1_hhip, at2_signaling_wnt_wnt5a, transitional_at2_ager_cav1_krt8_fibrotic, lipofibroblast_human_lung]
core_signature:
  rna:
    pos: [Scd1, Nfe2l2, H2-K1, H2-D1, B2m]
    lo: [Insig1]
  protein:
    pos: [H2-K1, Epcam]
    neg: [CD45, CD31]
---

# Aged Alveolar Type 2 Cell State (Aged AT2)

> **小鼠 24 月龄 AT2 的衰老态**：在保留 AT2 身份内核（`Sftpc`/`Sftpa1`/`Abca3`）的前提下，叠加四组亚状态：**① MHC-I 高**（`H2-K1`、`H2-D1`、`H2-Q7`、`B2m`，流式验证）、**② 胆固醇生物合成程序激活**（预测 SREBP/`Srebf2` 激活、`Insig1` 降低、25 个 `Insig1` 受抑靶基因上调）、**③ 应激-脂质轴**（`Scd1`、Nrf2/`Nfe2l2`、mTOR）、**④ 中性脂滴累积**（LipidTox / Nile-red 阳性）[r1]。共 **121 个 DE 基因**（老 vs 幼），是本文**代谢层面的核心发现**，也是**转录噪音最高**的示例细胞类型[r1]。

## Contexts

### Mus musculus · Lung (aging 24 mo vs 3 mo)
- **RNA** (`Drop-seq`, whole-lung, 8 young vs 7 old mice, 14,813 cells)：AT2 簇 121 个 DE 基因[r1]
- **MHC-I 高**：`+H2-K1`、`+H2-D1`、`+H2-Q7`、`+B2m`[r1] —— 本研究中**唯一获得蛋白层面确认**的衰老 DE 特征之一：`Epcam+` 细胞流式验证 MHC-I 升高（见 [[aging_mhc1_upregulation_epithelial_flow_validated]]）[r1]
- **胆固醇生物合成（顶级富集类别）**：通路富集第一；IPA 预测 **SREBP/`Srebf2` 激活**，伴随 **`Insig1` 降低**与 **25 个 `Insig1` 受抑靶基因去抑制上调**[r1] —— 见 [[aged_at2_metabolic_remodeling_cholesterol_srebp_insig1]]
- **应激-脂质与生长通路**：`+Scd1`（Δ9-去饱和酶，应激存活脂质轴）；Nrf2/`Nfe2l2` 氧化应激签名升高；mTOR 信号升高[r1]
- **脂质表型**：`proSP-C+` AT2 中 **LipidTox 中性脂染色阳性**；`CD45−` 细胞 FSC-hi/lo 组分 **Nile-red 流式 MFI 升高**（`CD45+` 组分不升高）[r1]
- **转录噪音**：本态为**转录噪音最高的示例**（UMI 降采样 + 表达量分层最低-CV 基因的欧氏距离度量，`1−Spearman` 佐证）—— 见 [[aging_transcriptional_noise_increase]][r1]
- **独立确认臂**：流式分选 AT2 的 bulk RNA-seq（3 mo vs 22 mo，n=4/age）复现 scRNA-seq 的 DE 方向[r1]

### Mus musculus · Lung (cell-type specificity of the program)
- **Nrf2 提升为 AT2 特异方向**：[[airway_club_cell]] 的同一氧化应激签名**方向相反（下降）**[r1]
- **mTOR 提升可见于 AT2 + club**，而 **ciliated 与 goblet 细胞无 mTOR 增高** → mTOR 激活是「分泌/祖细胞近端」性状而非泛上皮[r1]
- **胆固醇生物合成增高仅见于 AT2 与 [[lipofibroblast_human_lung]]（脂成纤维细胞）** → [[at2_lipofibroblast_cholesterol_coaging_axis]][r1]
- **MHC-I 升高为跨谱系主题**：与泛组织性炎症性衰老（inflammaging）一致 —— 见 [[lung_inflammaging_il6_il1b_tnf_ifng_axis]][r1]
- **线粒体 OXPHOS 下降**：见于衰老肺的 OXPHOS 减弱主题（与 [[lung_inflammaging_il6_il1b_tnf_ifng_axis]] 同轴）[r1]

## Distinguishing

- **vs [[at2_quiescent_wif1_hhip]]（AT2 主态/静息态）**：静息态为人肺 AT2 主导态，以 `WIF1`/`HHIP`/`CDKN1A` 为标志；本页是**小鼠 24 月龄的年龄获得态**，判别轴不是 Wnt/Hedgehog 极性而是**胆固醇生物合成 + MHC-I + Nrf2 + Scd1** 四联[r1]。两页均共享 AT2 身份内核（`SFTPC`/`SFTPA1`/`ETV5`），**不得**用本页的衰老基因去改写静息态的 `core_signature`。
- **vs [[at2_signaling_wnt_wnt5a]]（AT2-s）**：AT2-s 是 `WNT5A/LRP5/CTNNBIP1` 正向 Wnt 机器的**罕见伴生态**；本页是**年龄轴**而非 Wnt 轴，且 MDA/代谢程序来源不同。注意本页所据 Atlas 明确**未做 age-neutral 的簇内亚聚类**（跨样本 silhouette = −0.074），故「衰老 AT2 是否与 AT2-s 是同一轴的两端」**未知**，不得互相替代[r1]。
- **vs [[transitional_at2_ager_cav1_krt8_fibrotic]]**：transitional AT2 以 `AGER`/`CAV1`（AT1 程序）+ `KRT8` 类 aberrant-basaloid 中间态 + 纤维化语境定义，属**AT1 转分化轴**（人、纤维化）；本页为老 vs 幼的 scRNA DE 轴，**无** AT1 程序去抑制与纤维化语境[r1]。
- **vs [[lipofibroblast_human_lung]]**：脂成纤维细胞是 `PLIN2+ APOE+` 的 **EPCAM− CD31− CD45−** 基质细胞；本页为 `Epcam+` 上皮，且流式确认脂质升高限于 `CD45−` 组分（见上）。两者**仅共享**胆固醇生物合成程序的年龄上升这一个轴（[[at2_lipofibroblast_cholesterol_coaging_axis]]），**不是同一细胞**，亦不可因共享脂质主题而合并[r1]。
- **vs 未加年龄限定的 [[at2_quiescent_wif1_hhip]]/AT2 泛标注**：见到 `H2-K1`/`B2m` 高、`Scd1` 高的 AT2 不应直接改判为新的 `cell_type`——本页 `granularity: cell_state`，`cl_id` 沿用 `CL:0002063`[r1]。

## Annotation Pitfalls

- **年龄语境外推禁止**：本页 DE 全部来自 **mouse 3 mo vs 24 mo** Drop-seq。**不得**把「衰老 AT2 = MHC-I-hi Scd1-hi」当作人肺衰老的既证结论；人类同源表述须注明未验证。
- **方法学边界（作者自陈）**：跨样本 silhouette 仅 **−0.074**，簇边界基本 age-neutral —— 这**有利于**细胞类型身份（类型定义不由年龄主导），但**限制**了本态作为「簇内亚状态」的边界严格性：本页因此是**同一 AT2 簇内的年龄差异程序**，而非聚类分离出来的独立簇[r1]。
- **ambient RNA 是实质性问题**：本文以空珠 barcode 检出 **153 个 ambient 基因**（`Scgb1a1` 近 100% 细胞可检出，为经典汤转录本），DE 检验前过滤、**112 个基因保留**用于差异检验 —— 见 [[ambient_scgb1a1_soup_filtering_protocol]] / [[ambient_rna_contamination]][r1]。**解释跨谱系「共上调」基因（尤其 Ig 基因、`Scgb1a1`）前必须先查该过滤流程。**
- **组成学混杂**：作者明确提示 **bulk 年龄 DE 会被细胞组成变化混杂**（Dirichlet 回归比例 + isoMDS 在 p<0.005 分离 3 mo 与 22 mo）—— 若用 bulk 而非分选细胞解读本态，须先核对细胞比例 —— 见 [[bulk_deconvolution_dirichlet_mds]] [r1]。
- **仅少量基因获蛋白验证**：121 个 DE 基因中只有 MHC-I（`Epcam+` 流式）与脂质表型（LipidTox / Nile-red）被蛋白/表型层验证；**其余转录结论均为单模态**，不能默认蛋白层成立（对照的教训：见 [[collagen_iv_mrna_protein_decoupling_aging]] 的 mRNA–蛋白反向解耦）[r1]。
- **`Scd1` 与 `Insig1` 的方向性**：`Scd1` 是**年龄升高**；`Insig1` 是**降低**（去抑制 SREBP 靶基因）—— 二者常被笼统写作「脂质合成基因升高」，在门控时必须区分极性，**不得**把 `Insig1` 当作本态的正向 marker。
- **Nrf2 不能跨细胞类型搬运**：本页 Nrf2 签名**升高**，而 [[airway_club_cell]] 中同一签名**降低**；任何跨越上皮亚型的 Nrf2 用法都必须写明细胞类型，见 [[lung_inflammaging_il6_il1b_tnf_ifng_axis]] 的细胞类型分层[r1]。
- **聚类伪影剔除**：两个仅含单只小鼠的簇被作者作为批次伪影移除；若在本数据上做簇比例比较须复核该项[r1]。

## References

- [r1] Angelidis, I., Simon, L. M., Fernandez, I. E., Strunz, M., Mayr, C. H., Greiffo, F. R., ... & Schiller, H. B. (2019). An atlas of the aging lung mapped by single cell transcriptomics and deep tissue proteomics. Nature Communications, 10(1), 963. 10.1038/s41467-019-08831-9 | year: 2019 | if: 14.7 | weight: 11.2

## Notes

- **主图谱 context**：[[angelidis2019_aging_mouse_lung_dropseq_proteomics]]（Drop-seq 3 mo n=8 vs 24 mo n=7；14,813 cells / 36 clusters / 30 cell types；bulk RNA-seq 3 vs 22 mo，flow-sorted AM+AT2 bulk n=4/age；Q-Exactive MS proteomics + QDSP）。
- **配套 assay 页**：[[dropseq_scrna_whole_lung_angelidis2019]]（共识 HVG >4 mice → ICA 30 comps → tSNE+Louvain）、[[bulk_deconvolution_dirichlet_mds]]、[[qdsp_detergent_solubility_proteomics]]。
- **配套 feature 页**：[[aged_at2_metabolic_remodeling_cholesterol_srebp_insig1]]、[[aging_mhc1_upregulation_epithelial_flow_validated]]、[[at2_lipofibroblast_cholesterol_coaging_axis]]、[[aging_transcriptional_noise_increase]]、[[lung_inflammaging_il6_il1b_tnf_ifng_axis]]。
- **粒度与 `parent` 说明**：`granularity: cell_state`，`parent: at2_quiescent_wif1_hhip`（AT2 主导态页）；`cl_id: CL:0002063` 作 AT2 宽带本体锚点，**不表示本态有独立本体项**。**注意**：本页是**跨物种 parent 借用**（小鼠衰老态挂人主导态页）—— 借用以表达「AT2 身份的年龄变异版本」，不表示已建立人–鼠状态对应；见 [[human_lung_types_mouse_evolution_divergence]]。
- **数据与代码**：`theislab.github.io/LungAgingAtlas`；蛋白组数据 PRIDE **PXD012307**。
- **跨文献张力（已登记）**：本文在小鼠肺中把**脂成纤维细胞**作为胆固醇生物合成共衰老伙伴（并给其 `Col14a1-low` 的操作性判别），而 [[lipofibroblast_human_lung]] 记录 Travaglini 2020 判定人 lipofibroblast 为**人特异**（小鼠侧脂质节目分散于肺泡成纤维/肌成纤维）。两者**并存不合并** —— 见 `contradictions.md` 条目「小鼠 lipofibroblast 的存在与 `Col14a1-low` 判别 vs 人特异判定」。
- **待补**：`Srebf2`/`Insig1` 的蛋白层与核转位证据；`Scd1` 蛋白/脂质去饱和产物定量；衰老 AT2 是否在功能上影响表面活性物质分泌（本文无机能量/张力测定）；人类样本（IPF/COPD/老龄化）的照搬性验证。