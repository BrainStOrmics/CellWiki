---
id: schwann_abca8_myelinating
type: cell_identity
granularity: cell_state
title: Myelinating Schwann Cell (ABCA8+ EGR2+ MPZ+ MBP+)
aliases: [S01_Schwann-ABCA8, S01, Schwann-ABCA8, ABCA8+ Schwann cell, Myelinating Schwann cell]
cl_id: CL:0002573
parent: schwann_cell
confused_with: [schwann_tgfbi_transforming, schwann_serpina3_repair_like, fibroblast_nrp2_endoneurial]
core_signature:
  rna:
    pos: [ABCA8, EGR2, MPZ, MBP]
    neg: [TGFBI, FN1, SERPINA3]
---

# Myelinating Schwann Cell (ABCA8+ EGR2+ MPZ+ MBP+)

> Homeostatic myelinating Schwann cell state (`ABCA8+ EGR2+ MPZ+ MBP+`) of pancreatic nerves whose abundance **falls with proximity to the malignant ductal niche** and rises radially with distance from tumor.

## Contexts

### Homo sapiens · Pancreas (PDAC / tumor-associated nerve)
- **RNA** (`snRNA-seq + scRNA-seq`): +ABCA8[r1], +EGR2[r1], +MPZ[r1], +MBP[r1], -TGFBI[r1], -FN1[r1], -SERPINA3[r1]
- **Lineage gate**: 与 [[schwann_cell]] 一致（`+SOX10/+PLP1`），不以 `ABCA8` 单独定性[r1]
- **Radial gradient**: 本状态比例与**距肿瘤距离正相关**（约 0.27 → 0.38），并随靠近恶性 ductal niche 而下降[r1]
- **Spatial** (`Visium + RCTD`, 见 [[rctd_deconvolution]]): 位于 `N12_Nerve` niche 的远离肿瘤端；neighborhood 分析（MISTy）显示与 [[fibroblast_nrp2_endoneurial]] 的邻域预测强度高[r1]
- **Nerve status**: 在**未受侵神经**中相对保留；受侵神经中让位于 [[schwann_tgfbi_transforming]] 与 [[schwann_serpina3_repair_like]][r1]
- **Cohort association**: 与 low-NI 端的 nerve-TLS 结构（[[nerve_tls_structure_nts]]）共存（见 [[pdac_neural_invasion_cohort]]）[r1]

## Distinguishing

- **vs [[schwann_tgfbi_transforming]]**: 后者为 `+TGFBI/+FN1`，位于神经侵袭的 leading edge，二者呈**反向的径向梯度**；本状态保有 `+EGR2/+MPZ/+MBP` 的髓鞘化身份[r1]。
- **vs [[schwann_serpina3_repair_like]]**: 修复样状态为 `+SERPINA3/+GFAP/+JUNB/+JUND/+FOS` 而 **low EGR2/MBP/MPZ**；本状态髓鞘基因高[r1]。
- **vs [[fibroblast_nrp2_endoneurial]]**: 神经内膜成纤维细胞 `+LUM/+DCN/+APOD/+PDGFRA` 且 `-SOX10/-MPZ/-PLP1`；本状态为神经胶质身份[r1]。
- **vs [[schwann_cell]]（泛门控）**: 泛神经胶质 `+S100B/+SOX10/+PLP1/+NGFR` 仍成立；本页限定为胰腺肿瘤相关神经中 `+ABCA8/+EGR2` 的成髓鞘极点[r1]。

## Annotation Pitfalls

- **"成髓鞘"身份在肿瘤相关神经中不稳定**：靠近恶性 ductal niche 时髓鞘基因整体下调，若仅以 `MPZ/MBP` 阈值判定会系统性低估 Schwann 总量而高估"重塑"状态；应以 `SOX10/PLP1` 谱系门控先行[r1]。
- **`ABCA8` 为转运体而非谱系特异标志**：`ABCA8` 在成纤维细胞等间质亚群中亦可检出（本文 F07_Fibro-NRP2 亦列 `ABCA10`/`ABCA8` 相关表达谱系），须与 `+SOX10/+MPZ/+EGR2` 共控[r1]。
- **径向梯度为相关性**：比例随肿瘤距离的升高（0.27→0.38）来自空间分箱的关联统计，不能读作"肿瘤抑制成髓鞘化"的因果结论[r1]。
- **神经元本底缺失**：数据集中神经元 soma 位于胰外神经节、轴突 RNA 含量低，故本状态只由神经胶质转录组识别，不支持神经元–Schwann 表达绝对丰度的直接比较[r1]。
- **簇名带编号**：`S01_Schwann-ABCA8` 为单篇编号，已收入 `aliases`，不进入 `id`[r1]。

## References

- [r1] Chen, M., et al. (2025). Integrated single-cell and spatial transcriptomics uncover distinct cellular subtypes involved in neural invasion in pancreatic cancer. Cancer Cell. 10.1016/j.ccell.2025.06.020 | year: 2025 | if: 48.8 | weight: 48.3
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor for the parental lineage: `CL:0002573`[r2]；本页为 PDAC 组织特异的 `cell_state`，经 `parent: schwann_cell` 挂接。
- 本状态是该病理轴上的**基线（homeostatic）项**：其向 [[schwann_tgfbi_transforming]] 的转换由 [[mycaf_mmp11_tgfb_source]] / [[macro_nlrp3_il1b]] 来源的 TGFβ1 驱动（见 [[pdac_neural_invasion_cohort]]）。