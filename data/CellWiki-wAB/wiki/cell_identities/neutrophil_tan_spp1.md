---
id: neutrophil_tan_spp1
type: cell_identity
granularity: cell_state
title: SPP1+ TAN (Neu_10_SPP1)
aliases: [Neu_10_SPP1, Neu_10-SPP1, SPP1+ tumour-associated neutrophil, SPP1+ TAN, mNeu_11, SPP1+ TAN (mouse)]
cl_id: CL:0000775
parent: neutrophil
confused_with: [spp1_macrophage, neutrophil_tan_ifit1_pdl1, neutrophil_tan_ccl4_chemokine, neutrophil_tan_apoa2_lipid]
core_signature:
  rna:
    pos: [SPP1, CD274, CXCL8, IL1B]
    neg: [CD3E, MS4A1, HLA-DRA]
  protein:
    pos: [CD66B, PD-L1]
    neg: [CD3]
  chromatin:
    motifs: [MAFG, BHLHE40, HES4]
---

# SPP1+ TAN (Neu_10_SPP1)

> 肝肿瘤（PLC）肿瘤浸润中性粒细胞亚群，与 [[neutrophil_tan_ifit1_pdl1]]、[[neutrophil_tan_ccl4_chemokine]] 共同构成 TIME-ISM 的 **TAN 三联体（TAN triad）**；属促肿瘤、免疫抑制性髓系程序的一支，是 SPP1+ 巨噬细胞（[[spp1_macrophage]]）之外的第二个 SPP1 来源。

## Contexts

### Homo sapiens · Liver (PLC / TIME-ISM)
- **RNA** (`10x 3' scRNA`, unsorted, 34,307 neutrophils / 11 subsets, 160 samples / 124 patients): 簇标签 `Neu_10_SPP1`[r1]
- **Tissue restriction**: **TAN-enriched**（肿瘤内富集，外周血 PBN 与癌旁肝 ALN 中基本缺如）；归属 PBN → ALN → TAN 有序轨迹的终末段（见 [[neutrophil_pbn_aln_tan_trajectory]]）[r1]
- **Triad membership**: `Neu_09_IFIT1` / `Neu_10_SPP1` / `Neu_11_CCL4` 三簇合计占 TAN 的**平均 86.8%**；三联体**组合比例高**与更差 PFS 相关（见 [[tan_triad_ifit1_spp1_ccl4_prognostic]]）[r1]
- **TIME subtype 归属**: 属 **CM2 / TIME-ISM**（immune suppressive myeloid）主导模块；TIME-ISM 在 **ICC 中更富集**、预后更差（见 [[time_subtype_cellular_modules_cm1_cm5]]）[r1]
- **Tumour–TIME concordant feedback**: TIME-ISM 侧以 **CXCL1/3/8–CXCR2** 配体–受体对为主导，与肿瘤细胞侧配体表达一致升高（见 [[concordant_chemokine_feedback_time_ia_ism]]）[r1]
- **Chromatin** (`scATAC`, FACS-sorted patient neutrophils): TAN 段额外激活 **MAFG / BHLHE40 / HES4** 调控子；TAN 状态的重编程轴见 [[tan_tf_regulon_reprogramming]]（`SPI1` → `NFE2L2/CREM` → `MAFG/BHLHE40/HES4`）[r1]
- **In vitro TAN induction**: 人外周血中性粒细胞与 HepG2 / HCCLM3 / MHCC97H 共培养（对照 HEK293T）后，促血管生成与趋化程序、以及**多数 TAN 亚群**上调，PBN/ALN 亚群下调（诱导最强者为 `Neu_11_CCL4`）[r1]
- **Program（CM2 侧）**: 作为 "immune suppression by myeloid cells" / "pro-tumour cytokines" 程序（CM2）的组成部分被归类；CM2 相关趋化/炎性介质包括 **CXCL8** 与 **IL1B**（IL1B-high myeloid 与 TAN 亚群同属 CM2）；未在本簇上做单独功能扰动[r1]
- **门控（与非髓系共控）**: 髓系身份须以中性粒细胞门控 `+FCGR3B/+CSF3R/+CXCR2/CD66B`、`-CD3/-CD3E/-MS4A1`（蛋白层 `-CD3`）确认后，才可把 `+SPP1` 判给本簇[r1]
- **Frequency / 预后**: 三联体组合丰度与 PFS 负相关（log-rank，见 feature 页）；本文未给出本簇单独的生存统计[r1]

### Mus musculus · Liver (pTMC / pTMK, Trp53-cKO 肝癌模型)
- **RNA** (`10x 3' scRNA`, 17,780 neutrophils / 12 clusters, 29 samples / 8 mice): 跨物种整合 + 相关签名基因表达提示，人 `Neu_09/10/11` 对应小鼠 **`mNeu_10/11/12`**；小鼠 TAN 侧 `Cd274` 更高，与人一致[r1]
- **Targeting (`anti-Ly6G`, in vivo)**: 抗体处理下**多数 TAN 被清除**，而 `mNeu_09_Apoa2`（对应人 `Neu_07_APOA2`，[[neutrophil_tan_apoa2_lipid]]）反而扩张；即三联体成员属被耗竭的一侧（方法与效应见 [[anti_ly6g_neutrophil_depletion_mouse]]）[r1]

## Distinguishing

- **vs [[neutrophil_tan_ifit1_pdl1]]（`Neu_09_IFIT1`）**: 同属三联体；`Neu_09` 以 **IFIT1+ 与最高 PD-L1 蛋白**为主轴（PD-L1+ 抑制 CD8 T，可被 anti-PD-L1 逆转），`Neu_10_SPP1` 以 **SPP1** 为主轴。二者在本文中是并列亚群而非共同门控，未见 SPP1 与 PD-L1 的共表达定量[r1]。
- **vs [[neutrophil_tan_ccl4_chemokine]]（`Neu_11_CCL4`）**: `Neu_11` 以 `CCL3/CCL4` 高、CCL4 染色质可及性与分泌蛋白升高、CCL4–CCR5 招募巨噬细胞为定义；`Neu_10` 的趋化输出未单独验证[r1]。
- **vs [[spp1_macrophage]]（`Mph_03_SPP1`）**: **同基因、异谱系**——两者均为 SPP1 来源且同属 TIME-ISM 的免疫抑制髓系程序（详见 [[spp1_macrophage]]）。鉴别须用中性粒细胞门控 `+CSF3R/+FCGR3B/+CXCR2/CD66B`、`-CD68/-CD163/-C1QA`，且中性粒细胞 `HLA-DRA/C1QA` 为负[r1]。
- **vs PBN 的 `Neu_03_ISG15`（[[neutrophil_pbn_s100a12_isg15_txnip]]）**: 虽同属干扰素相关命名区间，`Neu_03` 为**外周血富集、SPI1 高**，且为 `IFIT1+ PD-L1-low`；肿瘤内富集的 `Neu_09_IFIT1` 才带 PD-L1，故任何 "IFIT1+" 记录都须标注组织来源[r1]。
- **vs [[neutrophil_tan_apoa2_lipid]]（`Neu_07_APOA2`）**: `Neu_07` 带肝脂代谢签名、预后**有利**，且 anti-Ly6G 后**保留/扩张**；`Neu_10_SPP1` 属被耗竭的促肿瘤侧[r1]。
- **vs 泛 [[neutrophil]]**: 泛门控 `+CSF3R/+FCGR3B/+CXCR2/+S100A8/+S100A9` 仍成立；本页记录的是叠加 `+SPP1` 的肿瘤内状态[r1]。

## Annotation Pitfalls

- **`SPP1` 的跨谱系/ambient 混淆**: `SPP1` 在巨噬细胞、成纤维细胞与上皮中均高表达，肿瘤内 ambient 污染风险高（参见 [[spp1_macrophage]] 中同一陷阱）；判定本簇须以 `+FCGR3B/+CSF3R/+CXCR2` 排他，不可单凭 `SPP1`[r1]。
- **低转录计数陷阱**: 中性粒细胞基因数极低，本文对中性粒细胞改用 **100–6,000 genes** 的基因检出阈值（常规为 500–6,000）、在 500 HVGs 上以 resolution 0.8 聚类，并**剔除 1,514 个技术基因**（线粒体/HSP/核糖体/解离基因）；按常规免疫细胞参数重聚类会丢失/错分该状态（见 [[low_transcript_immune_cell_clustering_parameters]]）[r1]。
- **未做抗体富集**: 本文样本为 unsorted、无富集流程（避免中性粒细胞丢失与偏倚），但**解离 < 1 h 且细胞置于冰上**；跨数据集套用本页 marker 时须确认对方流程是否同等温和[r1]。
- **簇编号为单篇内部体系**: `Neu_10` 仅在本 TIMELASER 编号内有效；小鼠侧对应号为 `mNeu_10/11/12`（为三者整体对应，非一对一映射），两者均收入 `aliases`，不得作为身份锚定的唯一依据[r1]。
- **"促肿瘤"是模块级归因**: 本簇的免疫抑制/促肿瘤属性来自 CM2 模块富集与三联体预后关联，**缺少本簇特异的体内清除或共培养功能实验**；不可写成已证实的机制结论[r1]。
- **Ro/e 富集方向须标注口径**: 组织偏好以 Ro/e（observed/expected，>1 为富集）给出，TAN 亚群的比例与 PBN/ALN 亚群不共分母，跨组织直接比较亚群比例无意义[r1]。
- **人队列为观察性**: 无盲法、无随机化；所有预后结论均来自 PFS log-rank，未做多因素校正[r1]。

## References

- [r1] Xue, R., Zhang, Q., Cao, Q., Kong, R., Xu, X., Li, K., ... & Zhang, Z. (2022). Liver tumour immune microenvironment subtypes and neutrophil heterogeneity. Nature, 612(7938), 141-147. 10.1038/s41586-022-05400-x | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- Canonical Cell Ontology anchor: `CL:0000775`；谱系门控与 QC 见 [[neutrophil]]。
- 同组三联体页：[[neutrophil_tan_ifit1_pdl1]]（IFIT1+ / PD-L1+）、[[neutrophil_tan_ccl4_chemokine]]（CCL4+）；三联体预后轴见 [[tan_triad_ifit1_spp1_ccl4_prognostic]]。
- 语境页：[[liver_cancer_time_timelaser_xue2022]]；轨迹位置见 [[neutrophil_pbn_aln_tan_trajectory]]；TIME 分型见 [[time_subtype_cellular_modules_cm1_cm5]]。
- 本页与 [[spp1_macrophage]] 共享 `SPP1` 分子轴但**不共享谱系**：两页均应写明"另一 SPP1 来源"，以免 `SPP1+` 被当作单一细胞类型的判据。
- 抗体靶向证据均为间接（anti-Ly6G 为宽谱耗竭，非本簇特异敲除）；作者将其定位为选择性清除 `Neu_09/10/11` 的近端代理（见 [[anti_ly6g_neutrophil_depletion_mouse]]）。