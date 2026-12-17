---
id: schwann_tgfbi_transforming
type: cell_identity
granularity: cell_state
title: Transforming Schwann Cell (TGFBI+ FN1+; TGFβ-Induced)
aliases: [S02_Schwann-TGFBI, S02, Schwann-TGFBI, TGFBI+ Schwann cell, Transforming Schwann cell]
cl_id: CL:0002573
parent: schwann_cell
confused_with: [schwann_abca8_myelinating, schwann_serpina3_repair_like, fibroblast_nrp2_endoneurial]
core_signature:
  rna:
    pos: [TGFBI, FN1, PDPN, ITGB1, LAMA2, NRP2]
    neg: [ABCA8, SERPINA3]
  chromatin:
    motifs: [RUNX1, TFAP2A, SMAD1, SOX10]
---

# Transforming Schwann Cell (TGFBI+ FN1+; TGFβ-Induced)

> TGFβ1-induced, ECM-remodeling Schwann cell state (`TGFBI+ FN1+`) sitting at the **leading edge of neural invasion**; associated with worse overall survival in TCGA-PDAC and with a pro-migratory secretome.

## Contexts

### Homo sapiens · Pancreas (PDAC / high-NI, tumor-associated nerve)
- **RNA** (`snRNA-seq + scRNA-seq`): +TGFBI[r1], +FN1[r1], +PLAUR[r1], +VIM[r1], +PDPN[r1], +ITGB1[r1], +ITGA6[r1], +LAMC2[r1], +COL8A1[r1], +COL12A1[r1], +LAMA2[r1], +NRP2[r1], +TGFB1[r1], +RUNX2[r1], +MAF[r1], +P4HA2[r1], +GPC1[r1], -ABCA8[r1], -SERPINA3[r1]
- **Regulon activity** (`SCENIC`-style): 最高活性转录因子为 **RUNX1、TFAP2A、SMAD1**（另含 SOX10、HMG20B、ARID5B、HMGA1、MAF、NR2F2、UBP1）[r1]
- **Pathway / GO**: cadherin binding、focal adhesion、integrin-mediated signaling、neuron projection organization/migration[r1]
- **Radial gradient**: 从 radius 1 → 5 随靠近恶性 ductal niche **陡升**，与 [[schwann_abca8_myelinating]] 的反向梯度相对[r1]
- **Spatial** (`Visium + RCTD` / MISTy, 见 [[rctd_deconvolution]]): 位于神经侵袭 leading edge；与 [[fibroblast_nrp2_endoneurial]] 的邻域预测强度中等，与 [[schwann_serpina3_repair_like]] 偏低[r1]
- **Prognosis** (`TCGA-PDAC`, N=136, log-rank): 本状态 signature 高表达 → **总生存更差**[r1]
- **Stroma coupling**: [[mycaf_mmp11_tgfb_source]] 与 [[macro_nlrp3_il1b]] 是神经周围 TGFB1 的主要来源，CellChat 指向强 **TGFβ → 本状态** 信号（见 [[pdac_neural_invasion_cohort]]）[r1]

### Homo sapiens · Nerve-derived cell line (sNF96.2, in vitro perturbation)
- **Identity match** (`ssGSEA`): sNF96.2 在转录水平**最接近 S02_Schwann-TGFBI**（而非 S01/S03）[r1]
- **Perturbation**: TGFβ1（20 ng/mL）处理 sNF96.2 后 **`TGFBI`、`FN1` 上调，`ABCA8` 受抑**；该效应可被 TGFβRI 抑制剂 **SB505124** 阻断[r1]
- **Functional readout**: sNF96.2 共培养使 PANC-1 transwell 迁移数升高（约 11 → 约 40）；TGFβ1 预处理的 Schwann 条件培养基提高 PANC-1 / MIA PaCa-2 迁移速度（Blank 0.27、SCM-NC 0.34、SCM-TGFβ 0.40、+SB505124 0.36 µm/min）[r1]

## Distinguishing

- **vs [[schwann_abca8_myelinating]]**: `+TGFBI/+FN1` 且 `-ABCA8`（髓鞘程序 `EGR2/MPZ/MBP` 低）；两者为同一谱系内的**可逆状态转换**（TGFβ1 可抑制 `ABCA8`）[r1]。
- **vs [[schwann_serpina3_repair_like]]**: 修复样状态为 `+SERPINA3/+GFAP/+JUNB/+JUND/+FOS`、AP-1 高活、**无径向梯度**；本状态为 `+TGFBI/+FN1`、SMAD/TFAP2A/RUNX1 调控、有径向梯度[r1]。
- **vs [[fibroblast_nrp2_endoneurial]]**: 两者共享 `+NRP2/+NGFR/+CD34/+TMEM100/+APOD/+LAMA2` 等高表达项，但成纤维细胞以 `+LUM/+DCN/+PDGFRA/+COL1A1` 为骨架且 `-SOX10/-MPZ`；本状态保留 `SOX10/PLP1` 胶质身份[r1]。
- **vs 经典 repair Schwann 细胞（c-Jun 驱动）**: 本状态主要由 **TGFβ1–SMAD/TFAP2A/RUNX1** 路线驱动，作者将其与经典 c-Jun repair 路线明确区分[r1]。

## Annotation Pitfalls

- **共享表达谱导致的双重注释**：`NRP2/NGFR/CD34/TMEM100/APOD/NGFR` 同时出现在本状态与 [[fibroblast_nrp2_endoneurial]]，若仅凭这些基因聚类会把神经胶质与神经内膜成纤维细胞混为一簇；必须以 `+SOX10/+PLP1/+MPZ` vs `+LUM/+DCN/+PDGFRA` 拆开[r1]。
- **`TGFBI` 非本状态独有**：`TGFBI` 在成纤维细胞与巨噬细胞中亦可强表达（ambient 风险），须结合 `SOX10` 谱系门控（见 [[ambient_rna_contamination]]）[r1]。
- **重组 TGFBI 单独效应极弱**：重组 TGFBI 蛋白在划痕实验中仅产生极小效应，作者明确指出 **其他分泌介质共同贡献**；不可把功能归因于 TGFBI 单分子[r1]。
- **共培养与上清实验为瘤内细胞系证据**：sNF96.2 与 PANC-1/MIA PaCa-2 的 transwell、划痕为体外读出，未做体内神经侵袭模型[r1]。
- **预后为 signature 级关联**：TCGA-PDAC OS 关联基于本状态 signature 打分，不是状态丰度的直接因果估计[r1]。
- **簇名带编号**：`S02_Schwann-TGFBI` 为单篇编号，已收入 `aliases`，不进入 `id`[r1]。
- **TGFβ 方向的推断部分**：TGFβ 信号方向性来自 CellChat/COMMOT，尚缺体内谱系示踪[r1]。

## References

- [r1] Chen, M., et al. (2025). Integrated single-cell and spatial transcriptomics uncover distinct cellular subtypes involved in neural invasion in pancreatic cancer. Cancer Cell. 10.1016/j.ccell.2025.06.020 | year: 2025 | if: 48.8 | weight: 48.3
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor for the parental lineage: `CL:0002573`[r2]；本页为 PDAC 组织特异的 `cell_state`，经 `parent: schwann_cell` 挂接。
- 本状态是 TGFβ1 驱动的**核心可转化节点**：上游 [[mycaf_mmp11_tgfb_source]] / [[macro_nlrp3_il1b]]，下游为 ECM 重塑与生长因子分泌；药理阻断点为 TGFβRI（SB505124）。
- 反向梯度对照页：[[schwann_abca8_myelinating]]；同轴另一修复样终点：[[schwann_serpina3_repair_like]]。