---
id: schwann_sc6_fbxw7_dna_damage_repair_state
type: cell_identity
granularity: cell_state
title: Vestibular Schwannoma Schwann Cell Subgroup SC-C6_FBXW7 — FBXW7+ SCF-Ubiquitin-Ligase State with Unique DNA-Damage-Repair GSVA (MMR/BER/NER, ABC Transporters; pseudotime origin)
aliases: [SC-C6, SC-C6_FBXW7, SCC6, Schwann SC-C6_FBXW7, VS FBXW7+ Schwann cell, FBXW7-high Schwann cell (VS)]
cl_id: CL:0002573
parent: schwann_cell
confused_with: [schwann_sc4_ccr5_ccl5_chemokine_high, schwann_sc5_myelin_ncmap_prx_myelinating, schwann_sc1_sc3_hla_dpb1_dra_antigen_presentation]
core_signature:
  rna:
    pos: [FBXW7, SOX10]
    neg: [HLA-DPB1, MBP]
---

# Vestibular Schwannoma Schwann Cell Subgroup SC-C6_FBXW7 — FBXW7+ SCF-Ubiquitin-Ligase State with Unique DNA-Damage-Repair GSVA

> The **only** Schwann-cell subgroup of sporadic vestibular schwannoma that is **uniquely `FBXW7+`** (SCF-type ubiquitin-ligase substrate-recognition factor; targets cyclin E, c-MYC, c-JUN and Notch for proteasomal degradation) and **uniquely GSVA-positive for mismatch repair, base excision repair, nucleotide excision repair and ABC transporters** (all **negative** in SC-C1/C2/C4). Shares the **pseudotime origin** with [[schwann_sc5_myelin_ncmap_prx_myelinating]].

## Contexts

### Homo sapiens · Vestibulocochlear nerve (Vestibular schwannoma / SC-C6_FBXW7)
- **RNA** (`10x Chromium 3' v3 scRNA-seq`, 3 tumors VS1–VS3): +FBXW7[r1]（SC 亚群中**唯一**）、+IFI27[r1]（SC-C1/2/3/6 高、SC-C4/C5 低）[r1]
- **Relative expression**: 与 [[schwann_sc4_ccr5_ccl5_chemokine_high]] 同处相对 `FBXW7` 高位（dot/scatter ~0.5）；但仅 SC-C6 达到「唯一阳性」的亚群级判据[r1]
- **Pathway** (`GSVA 1.34.0`, MSigDB): **错配修复（MMR）、碱基切除修复（BER）、核苷酸切除修复（NER）、ABC 转运蛋白**四通路**唯一阳性**；在 SC-C1/C2/C4 中为**阴性**[r1]
- **Motif/TF program** (`DoRothea` 推断，高活性): ETV4, NR2C2, TBP, USF1, E2F4, MYC, CREB3, SP1, NFE2, KLF4[r1]
- **Pseudotime** (`Monocle-style`): **SC-C6 与 SC-C5_Myelin 共居轨迹起点**，由起点分出三条发散分支[r1]
- **Cell–cell communication** (`CellPhoneDB`, p<0.05): 论文未报 SC-C6 为高权重配体端；VS 的趋化因子发送主力为成纤维细胞与中间型单核细胞（见 [[vs_cxcl_chemokine_axis_fibroblast_to_immune_sender_matrix]]）[r1]
- **Cited anchor（外部文献，非本数据集证据）**: `Fbxw7` 缺失可使髓鞘化 Schwann 细胞**包绕多根轴突**（Harty et al. 2019）；`FBXW7` 在卵巢癌、乳腺癌、结直肠癌中突变/缺失[r1]

## Distinguishing

- **vs [[schwann_sc4_ccr5_ccl5_chemokine_high]]**: 二者共享相对 `FBXW7` 高位，但 SC-C4 以 chemokine activity GO + 相对 `CCL5` 高为限定，且其 MMR/BER/NER/ABC transporter GSVA 为**阴性**；SC-C6 才是唯一阳性者[r1]。
- **vs [[schwann_sc5_myelin_ncmap_prx_myelinating]]**: 同为伪时序起点，但 SC-C5_Myelin 以 `KCNJ10/GJB1/MBP/NCMAP/PRX` 髓鞘程序 + G2 相 + 最高 TF 活性为限定，且 MMR/BER/NER 阴性[r1]。
- **vs [[schwann_sc1_sc3_hla_dpb1_dra_antigen_presentation]]**: 后者 `HLA-DPB1/HLA-DRA/S100A6`-high + hematopoiesis GSVA、`L1CAM`-high；本状态不在这条抗原呈递/去分化轴上[r1]。

## Annotation Pitfalls

- **「FBXW7+」不等于 FBXW7 功能丧失语境**: 本文只报告**表达**（相对高 + 唯一阳性），`FBXW7` 在 VS 中的**突变/缺失状态未被检测**；引用 Harty 2019 的 `Fbxw7` 缺失表型属**跨语境类比**，不可作为本数据集的因果证据[r1]。
- **GSVA 阳性 ≠ 通路活性**: GSVA 是基因集**打分**，`ABC transporters` 富集不能读成耐药表型；论文未做药物外排或 DNA 损伤的功能实验[r1]。
- **伪时序起点非方向性**: Monocle-style 起点由转录相似度拓扑给出，不能据此断言 SC-C6 是祖细胞；作者仅表述为 "proposed differentiation-competent pole"[r1]。
- **TF 活性为推断层**: DoRothea 的 ETV4/MYC/NFE2/KLF4 活性来自 motif–共表达推断，未做 ChIP/CUT&RUN[r1]。
- **`IFI27` 极性在同一篇内不一致**（SC-C1/2/3/6 高 vs SC-C4/C5 低 与 另一处 SC-C5 阳性并存的描述）；`IFI27` 不可作 SC-C6 的判别基因[r1]。
- **标签书写不一致**: SC-C6 亦写作 `SC-C6_FBXW7`；同源标签收入 aliases；SC-C5 侧另有 `SCC5` 混写（见 [[schwann_sc5_myelin_ncmap_prx_myelinating]]）[r1]。
- **零湿台验证**: 作者明确声明 `FBXW7`、`NCMAP/PRX`、`PKNOX1` 等亚群判据仍需功能实验验证[r1]。
- **n = 3 例肿瘤；无正常前庭神经 scRNA 对照**；细胞数在论文内不一致（22,309 / 9,877 / 224,309），本库统一采用 **22,309**[r1]。

## References

- [r1] Chu, Y., et al. (2022). Single-cell sequencing reveals the cell map and transcriptional network of sporadic vestibular schwannoma. Frontiers in Molecular Neuroscience. 10.3389/fnmol.2022.984529 | year: 2022 | if: 3.5 | weight: 1.5
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- **谱系锚点**: `CL:0002573`（Schwann cell）[r2]；经 `parent: schwann_cell` 挂接。
- **配套 feature 页**: [[vs_schwann_fbxw7_proteasomal_degradation_dna_repair_axis]]（FBXW7–SCF 降解 / DNA 修复轴）。
- 队列页：[[chu2022_sporadic_vestibular_schwannoma_scrna_3tumor]]；管线：[[scrna_10x_3p_vs_qc_scdblfinder_progeny_dorothea_workflow]]。
- **证据层级**: 亚群划分与 GSVA/TF 读数均为**补充材料级**分辨率；无 IHC 或功能验证（本论文的 IHC 验证只覆盖 `HLA-DPB1` 与 `VSIG4` 两个 hub，见 [[vs_mhc2_hla_dpb1_antigen_presentation_hub]]、[[vs_myeloid_complement_tlr_csf1r_module_hub_vsig4]]）。