---
id: schwann_serpina3_repair_like
type: cell_identity
granularity: cell_state
title: Repair-Like Schwann Cell (SERPINA3+ GFAP+ AP-1-high, Büngner-like)
aliases: [S03_Schwann-SERPINA3, S03, Schwann-SERPINA3, SERPINA3+ Schwann cell, Repair Schwann cell, Büngner-band-like Schwann cell]
cl_id: CL:0002573
parent: schwann_cell
confused_with: [schwann_tgfbi_transforming, schwann_abca8_myelinating, fibroblast_nrp2_endoneurial]
core_signature:
  rna:
    pos: [SERPINA3, GFAP, JUNB, JUND, FOS, CCL2, CDH6, ENG]
    lo: [EGR2, MBP, MPZ]
    neg: [TGFBI, FN1]
---

# Repair-Like Schwann Cell (SERPINA3+ GFAP+ AP-1-high, Büngner-like)

> AP-1–high, Büngner-band-like repair Schwann cell state (`SERPINA3+ GFAP+`, low `EGR2/MBP/MPZ`) that **significantly expands in invaded versus non-invaded nerve spots**; driven by a TGFβ-TF route distinct from the canonical c-Jun repair program.

## Contexts

### Homo sapiens · Pancreas (PDAC / invaded nerve)
- **RNA** (`snRNA-seq + scRNA-seq`): +SERPINA3[r1], +GFAP[r1], +JUNB[r1], +JUND[r1], +FOS[r1], +CCL2[r1], +CDH6[r1], +ENG[r1], +COL4A4[r1], lo:EGR2[r1], lo:MBP[r1], lo:MPZ[r1], -TGFBI[r1], -FN1[r1]
- **Invasion association** (`Visium` 神经 spot 组分): **受侵神经 spot 显著高于非受侵神经 spot**（median 0.006, IQR 0.002–0.010 vs 0.001, 0.000–0.002；Wilcoxon **p<0.0001**；n=155 vs n=636 spots）[r1]
- **Radial gradient**: **无**径向梯度（与 [[schwann_tgfbi_transforming]] 的陡峭梯度不同），提示其为"受侵后状态"而非"邻近驱动状态"[r1]
- **Spatial** (`MISTy` 邻域建模, 见 [[rctd_deconvolution]]): 与 [[fibroblast_nrp2_endoneurial]]、[[schwann_tgfbi_transforming]] 的邻域预测强度均偏低，构成相对独立的神经内组分[r1]
- **Morphology/state cue**: Büngner-band-like（repair Schwann cell）转录特征——髓鞘程序关闭、AP-1 与 `GFAP` 开启[citation needed: 形态学证据见 r1 的 repair-like 注释]

## Distinguishing

- **vs [[schwann_tgfbi_transforming]]**: 本状态 `+SERPINA3/+GFAP/+JUNB/+JUND/+FOS`、AP-1 高活；TGFBI+ 状态 `+TGFBI/+FN1`、SMAD/TFAP2A/RUNX1 高活，且位于神经侵袭 leading edge、有径向梯度[r1]。
- **vs [[schwann_abca8_myelinating]]**: 成髓鞘状态 `+ABCA8/+EGR2/+MPZ/+MBP` 高；本状态这三个髓鞘基因 **low/absent**[r1]。
- **vs 经典 c-Jun 驱动 repair Schwann cell（损伤模型）**: 作者明确本状态走 **TGFβ-TF 驱动路线**，与经典 c-Jun 修复路线不同，不可直接套用外周神经损伤文献的 repair 定义[r1]。
- **vs [[fibroblast_nrp2_endoneurial]]**: 成纤维细胞 `+LUM/+DCN/+PDGFRA`、`-SOX10/-PLP1`；本状态保留神经胶质谱系门控[r1]。

## Annotation Pitfalls

- **"Repair" 是状态类比，不是损伤模型证据**：Büngner-like 命名基于转录相似性；本文为肿瘤神经侵袭组织，无神经切断/挤压模型的直接对照[r1]。
- **`AP-1` 高活来源于 regulon 活性而非单一基因**：`JUNB/JUND/FOS` 为 AP-1 家族成员，其活性高度依赖转录后修饰，scRNA 层面的升高不等同于 AP-1 蛋白活性（磷酸化 c-Jun 需 IHC/蛋白验证）[r1]。
- **`SERPINA3` 非神经胶质特异**：作为急性期蛋白，在反应性星形胶质、成纤维细胞与上皮中均可检出，须与 `+SOX10/+PLP1` 谱系门控联合[r1]。
- **髓鞘基因低 ≠ 谱系丢失**：本状态仍为 Schwann 谱系（`SOX10/PLP1` 阳性），不可因 `MPZ/MBP` 低而误判为非胶质细胞[r1]。
- **spatial 显著性依赖 spot 计数**：p<0.0001 基于 155 vs 636 spots 的组分比较，spot 内为 RCTD 反卷积估计而非真实计数[r1]。
- **簇名带编号**：`S03_Schwann-SERPINA3` 为单篇编号，已收入 `aliases`，不进入 `id`[r1]。

## References

- [r1] Chen, M., et al. (2025). Integrated single-cell and spatial transcriptomics uncover distinct cellular subtypes involved in neural invasion in pancreatic cancer. Cancer Cell. 10.1016/j.ccell.2025.06.020 | year: 2025 | if: 48.8 | weight: 48.3
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor for the parental lineage: `CL:0002573`[r2]；本页为 PDAC 组织特异的 `cell_state`，经 `parent: schwann_cell` 挂接。
- 与 [[schwann_tgfbi_transforming]] 构成 Schwann 重塑的两条并行终点；上游 TGFβ1 来源页：[[mycaf_mmp11_tgfb_source]]、[[macro_nlrp3_il1b]]（见 [[pdac_neural_invasion_cohort]]）。