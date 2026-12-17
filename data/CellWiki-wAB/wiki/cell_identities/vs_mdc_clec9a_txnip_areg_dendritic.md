---
id: vs_mdc_clec9a_txnip_areg_dendritic
type: cell_identity
granularity: cell_state
title: Vestibular Schwannoma Dendritic Cell (mDC) — CLEC9A+ TXNIP+ AREG+ FCER1A-high, FCGR1A/S100A8/9-low
aliases: [mDC, VS mDC, VS dendritic cell, CLEC9A+ TXNIP+ AREG+ DC, myeloid dendritic cell (vestibular schwannoma), VS myeloid subgroup 1]
cl_id: CL:0000990
parent: dendritic_cell
confused_with: [vs_classical_monocyte_s100a8_vcan_fcn1_pi3k_high, vs_intermediate_monocyte_ccl4_ccl3_ccr2_nfkb_high, vs_mhc2_hla_dpb1_antigen_presentation_hub, macrophage]
core_signature:
  rna:
    pos: [CLEC9A, TXNIP, AREG, FCER1A]
    neg: [S100A8, S100A9, VCAN, FCN1]
---

# Vestibular Schwannoma Dendritic Cell (mDC)

> The dendritic-cell arm (myeloid subgroup 1 of 3) of the vestibular-schwannoma myeloid compartment — which is **55.1% of all 22,309 high-quality cells** across the 3 tumors. Gated by the classical DC markers **`CLEC9A` + `TXNIP` + `AREG`** with **`FCER1A` ~1.0** (relative score), and **low/absent** monocyte-class genes `S100A8`, `S100A9`, `VCAN`, `FCN1`, `S100A10`, `PLAUR`.

## Contexts

### Homo sapiens · Vestibulocochlear nerve (Vestibular schwannoma / mDC)
- **RNA** (`10x Chromium 3' v3 scRNA-seq`, 3 tumors VS1–VS3): +CLEC9A[r1], +TXNIP[r1], +AREG[r1], hi:FCER1A[r1]（相对值 ~1.0）[r1]
- **RNA** (`10x`, 低/缺失门控): lo:S100A8[r1], lo:S100A9[r1], lo:VCAN[r1], lo:FCN1[r1], lo:S100A10[r1], lo:PLAUR[r1]（相对值低；与 [[vs_classical_monocyte_s100a8_vcan_fcn1_pi3k_high]] 的 ~1.0 形成对照）[r1]
- **RNA** (`10x`, 中间档): `RPS14`, `RPL13`, `BTG1`, `CCL4`, `CCL3L`, `CCL3`, `EGFR` 均为 ~0.2 —— 即**弱但可检**，不可读作阳性门控[r1]
- **Compartment context**: 髓系占 22,309 高质量细胞的 **55.10%**（cluster 1–5、11，约 12,283 cells）；本状态与经典单核、中间型单核并列为三大髓系亚群[r1]
- **Cell–cell communication** (`CellPhoneDB`, p<0.05):
  - `MIF`–`(CD74+CXCR4)`: 来自 FB-C2 / 经典单核 → mDC 的边，权重**仅 medium**（高权重在经典/中间型单核与 FB-C2 侧）[r1]
  - `IFNG`–`(IFNGR1+IFNGR2)`: 权重 medium（CD8 T → mDC/单核）[r1]
  - `TNFSF14`–`TNFRSF14` / `TNFSF14`–`LTBR`: p<0.01，但**权重 minimal**，广泛覆盖单核/mDC/FB-C1/FB-C2[r1]
- **Spatial/compartment structure**: 髓系与其它所有区室**负相关（−0.7 至 −0.9）**；成纤维–髓系为全局通信图中**最粗的一条边**（非本状态专属）[r1]

## Distinguishing

- **vs [[vs_classical_monocyte_s100a8_vcan_fcn1_pi3k_high]]**: 后者 `S100A8/S100A9/VCAN/FCN1/S100A10/PLAUR` 全 ~1.0 且 `CCL4/CCL3L/CCL3` 为**强负**（−0.5 至 −0.8）；本状态 `FCER1A` ~1.0 而上述单核基因**低**，且 `CCL4/CCL3L/CCL3` 为**弱正（~0.2）**[r1]。
- **vs [[vs_intermediate_monocyte_ccl4_ccl3_ccr2_nfkb_high]]**: 后者 `CCL4/CCL3L/CCL3/CCL2/EGFR` ~1.0 且 `FCER1A` **−1.0**；本状态恰好相反（`FCER1A` ~1.0、`EGFR` ~0.2）[r1]。
- **vs [[macrophage]] / [[vs_myeloid_complement_tlr_csf1r_module_hub_vsig4]]**: 本状态不走 `VSIG4`/补体模块（`C1QA/B`、`C3AR1`、`CSF1R` 伙伴簇）路线；论文将 VSIG4-high 定义为巨噬/髓系模块并做 IHC[cross-page, 见该页 r1]。
- **vs [[vs_mhc2_hla_dpb1_antigen_presentation_hub]]**: 本状态是 MHC-II hub 的**DC 侧载体**（`HLA-DMA/DPA1/DPB1/DMB`，degree 10 网络）；注意该 hub 页记录 `CL:0000990`，与本页同谱系，引用时须以「DC 侧 vs 胶质侧（SC-C1/SC-C3）vs 巨噬侧（MdM3/MdM4）」三分记账[r1]。

## Annotation Pitfalls

- **「CLEC9A」并不必等于 cDC1**: 论文按 `CLEC9A/TXNIP/AREG` 命名 mDC，但同时给出 `FCER1A` ~1.0（cDC2 经典门控）。**两套经典 DC 亚型门控在本簇上重叠**，不可据此定性为 cDC1 或 cDC2[r1]。
- **~0.2 档的基因不可当阳性**: `CCL4/CCL3L/CCL3/EGFR/RPS14/RPL13/BTG1` 均 ~0.2，属「弱、非判别」档；把它读成阳性会把本状态与中间型单核混淆[r1]。
- **CellPhoneDB 权重是推断**: 全部边为 permutation p<0.05 的**推断**，本状态侧仅 medium/minimal；`IFNG–IFNGR`（medium）不能读作已证实的 T→DC 炎症轴[r1]。
- **髓系占 55.1% 是组成读数、非定量生物学**: 该比例仅来自 3 例肿瘤（VS1 53% / VS2 77% / VS3 43% 髓系），**无正常前庭神经对照**[r1]。
- **细胞数内部不一致**: 论文出现 22,309 / 9,877 / 224,309 三种细胞数；本库统一采用 **22,309**[r1]。
- **无功能性验证、无 IHC**: 本论文的 IHC 只覆盖 `HLA-DPB1` 与 `VSIG4`；mDC 亚群划分仅 scRNA + CellPhoneDB 层[r1]。

## References

- [r1] Chu, Y., et al. (2022). Single-cell sequencing reveals the cell map and transcriptional network of sporadic vestibular schwannoma. Frontiers in Molecular Neuroscience. 10.3389/fnmol.2022.984529 | year: 2022 | if: 3.5 | weight: 1.5
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- **谱系锚点**: `CL:0000990`（conventional dendritic cell）[r2]；经 `parent: dendritic_cell` 挂接。
- **病种语境**: 良性肿瘤（散发性前庭神经鞘瘤，非 NF2），炎症性 TME，**非癌性微环境**；论文中的「恶性/侵袭」类比均为引文导入。
- 队列页：[[chu2022_sporadic_vestibular_schwannoma_scrna_3tumor]]；管线：[[scrna_10x_3p_vs_qc_scdblfinder_progeny_dorothea_workflow]]。
- **相邻状态**: [[vs_classical_monocyte_s100a8_vcan_fcn1_pi3k_high]]、[[vs_intermediate_monocyte_ccl4_ccl3_ccr2_nfkb_high]]（中间型单核再聚类为 MdM1–4，见 [[vs_monocyte_derived_macrophage_mdm1_ccl4_il1b_chemotaxis]]、[[vs_monocyte_derived_macrophage_mdm3_gpnmb_mhc2_antigen_presentation]]）。