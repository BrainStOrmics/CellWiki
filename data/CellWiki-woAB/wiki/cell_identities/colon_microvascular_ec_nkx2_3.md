---
id: colon_microvascular_ec_nkx2_3
type: cell_identity
granularity: cell_type
title: Colonic Microvascular Endothelial Cell (NKX2-3-Enriched IBD Risk Locus; Post-Capillary Venule TNFSF10 Autocrine)
aliases: [EC microvascular, colonic microvascular EC, microvascular endothelial cell, E_microvascular, post-capillary venule EC (colon)]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_ackr1_hev_like, saendo1_profibrogenic_plvap_vwa1_scar, saendo2_immunomodulatory_ackr1_scar, pericyte, fibroblast]
core_signature:
  rna:
    pos: [PECAM1, CDH5, VWF, NKX2-3, TNFSF10, PLVAP]
    neg: [PTPRC, EPCAM, PDGFRB, PROX1]
  protein:
    pos: [CD31, CD144]
    neg: [CD45, PDPN]
  chromatin:
    motifs: [NKX2-3, ERG, SOX17]
---

# Colonic Microvascular Endothelial Cell (NKX2-3-Enriched)

> 结肠固有层/黏膜的**微血管内皮细胞**，是该图谱 **4 个内皮亚群**之一[r1]。两个关键属性：① 携带 **`NKX2-3`** —— 一个**造血/免疫相关 IBD 风险基因**，其风险信号**富集于本群**（而非上皮或成纤维细胞）；② **毛细血管后微静脉（post-capillary venule）** 侧呈现 **`TNFSF10`（TRAIL）自分泌**信号[r1]。

## Contexts

### Homo sapiens · Colon (Ulcerative Colitis / inflamed)
- **RNA** (`10x 3' droplet scRNA-seq`, EPI/LP 分选): 4 个内皮亚群之一（与另 3 个内皮簇、1 个神经胶质簇并列于非免疫区室）[r1]
- **UC-associated change**: 内皮区室呈**支持血管化（vascularization-supporting）**方向的表达改变 [r1]
- **Risk-gene enrichment**: `NKX2-3` 作为 IBD/UC GWAS 风险基因在**本内皮簇富集**；作者明确指出其为**造血（hematopoietic）系风险基因**却在**内皮**中被捕获 —— 提示风险基因的**表达细胞 ≠ 被遗传学归因的细胞**[r1]（见 [[ibd_gwas_single_cell_coexpression_module_causal_gene_nomination]]）
- **Autocrine circuit**: `TNFSF10` 信号在**毛细血管后微静脉**呈**自分泌**（配体与受体在同一群体）[r1]
- **Pericyte axis (adjacent, not this page)**: 结肠周细胞为 `PDGFD` 信号的**受体端**（`PDGFD → pericyte` 相关性；见 [[colonic_receptor_ligand_compartment_rewiring_uc]]）[r1]

### Homo sapiens · Colon (Ulcerative Colitis / non-inflamed)
- **Δ vs inflamed**: 差异表达签名在**内镜下正常**的 UC 活检中与炎症活检高度相似 —— 见 [[uc_non_inflamed_inflamed_transcriptional_equivalence]][r1]

### Homo sapiens · Colon (healthy / homeostasis)
- **Baseline**: 稳态结肠黏膜存在该微血管内皮群；本图谱的所有内皮亚群均在同一 51-亚群分类框架下回收 [r1]

## Distinguishing

- **vs [[endothelial_ackr1_hev_like]]（ACKR1⁺ 毛细血管后微静脉 HEV 样 EC）**: 两者都涉及**毛细血管后微静脉**生态位，但判据 panel **完全不同** —— ACKR1 页为 `ACKR1/SELP/SELE/IL33/MADCAM1+`、`-CHST4`、**直肠癌 TNT 后**语境；本页为 `NKX2-3` 富集 + `TNFSF10` 自分泌、**UC 结肠**语境。**`ACKR1` 单独阳性不构成本页判据，`NKX2-3` 亦未被 ACKR1 页采集**（见 contradictions.md 第 18 条「同一招募母题、两套共标 panel」）[r1 本页]。
- **vs [[saendo1_profibrogenic_plvap_vwa1_scar]] / [[saendo2_immunomodulatory_ackr1_scar]]**: 肝硬化瘢痕相关内皮以 `CD34+ PLVAP+`（±`ACKR1`）+ **瘢痕区限制** 定义，且在 CD45⁻ NPC 分选组分中获得；本页为**结肠黏膜微血管**、非瘢痕语境，`PLVAP` 虽可阳但**不是判别轴**。
- **vs [[pericyte]]**: 周细胞为 `RGS5+ PDGFRB+ MYH11+`、`-PECAM1/-CDH5`，且是 `PDGFD` 的**受体端**；本页为 `+PECAM1/+CDH5/+VWF`、`-PDGFRB` 的内皮细胞。
- **vs [[fibroblast]]**: 结肠成纤维细胞（如 [[colon_fibroblast_rspo3_isc_niche_wnt2b]]、[[colon_fibroblast_iaf_il11_il13ra2_osmr]]）为 `-PECAM1/-CDH5`、`+PDGFRA` 及 ECM/趋化因子程序；本页无 ECM 分泌程序。
- **vs 淋巴管内皮**: 本页 `-PROX1/-LYVE1/-PDPN`；淋巴管内皮以 `PROX1/LYVE1/PDPN` 判别。

## Annotation Pitfalls

- **`NKX2-3` 的富集方向 ≠ 因果细胞**: `NKX2-3` 是**造血系**风险基因却在**内皮**簇高表达；论文的解读是「风险基因可被非致病谱系表达」，**不得**据此写成「NKX2-3 通过内皮驱动 UC」。该结果属**富集性联想 + 共表达模块提名**，不是功能实验 [r1]。
- **4 个内皮亚群之间未做表观分层**: 本图谱为纯转录组（无 scATAC），内皮亚群身份仅靠 RNA；与来自其他器官/疾病的内皮 `cell_state`（如 `endothelial_artery_*`、`endothelial_capillary_tmem100_scavenging` 等）**不可直接合并**。
- **`TNFSF10` 自分泌是网络推断**: 「自分泌」来自 Ramilowski receptor–ligand 网络的配体–受体同群共现与表达相关性，**非**阻断实验或蛋白层证据；不写作已证明的自分泌信号环路 [r1]。
- **「支持血管化」为通路层描述**: 该结论基于 KEGG 通路富集（239 条通路映射）与疾病态 DE，而非血管密度/形态计量；不得读作实测的血管新生 [r1]。
- **EPI/LP 分选对内皮回收的影响**: 内皮细胞经酶解后脆弱，LP 分选回收率可能不均衡；簇比例不可直接读作组织血管密度 [r1]。
- **缺黏膜下结构**: 本图谱采样限于结肠镜下活检的**黏膜**（约 2.4 mm²/活检），不含黏膜下层大血管；本页**不代表**结肠全层血管内皮 [r1]。
- **未回收细胞类型的连带限制**: 缺 pDC、中性粒细胞、黏膜下肠神经元；内皮–免疫互作结论因此不完整 [r1]。

## References

- [r1] Smillie, C. S., Biton, M., Ordovas-Montanes, J., Sullivan, K. M., Burgin, G., Graham, D. B., Yu, V., Herbst, R., Herman, J. S., Loader, J., ... & Regev, A. (2019). Intra- and Inter-cellular Rewiring of the Human Colon during Ulcerative Colitis. Cell, 178(3), 714-730. 10.1016/j.cell.2019.06.029 | year: 2019 | if: 45.5 | weight: 42

## Notes

- 谱系挂接：[[endothelial_cell]]（`CL:0000115`）。
- 语境页：[[smillie2019_ulcerative_colitis_colon_atlas]]；检测方案：[[colon_biopsy_epi_lp_fractionated_10x_scrna_smillie2019]]。
- 相关特征页：[[ibd_gwas_single_cell_coexpression_module_causal_gene_nomination]]、[[colonic_receptor_ligand_compartment_rewiring_uc]]、[[uc_non_inflamed_inflamed_transcriptional_equivalence]]。
- **`granularity: cell_type` 的理由**：本页记录的是结肠黏膜的一个**结构性内皮类型**（微血管），疾病态只叠加了表达层改变（血管化支持、`TNFSF10` 自分泌），未构成独立的疾病限定状态页。