---
id: cd4_t_th17_il23r
type: cell_identity
granularity: cell_type
title: IL23R+ TH17 Cell (CD4_C08-IL23R; MSS-tumour-enriched)
aliases: [CD4_C08-IL23R, CD4_C08_IL23R, TH17, IL23R+ TH17, Th17 cell, IL-17-producing CD4 T cell]
cl_id: CL:0000899
parent: cd4_t_cell
confused_with: [cd4_t_treg_il17_rorc, cd4_treg_il10_gut_niche, cd4_t_tfh_ifng_th1, cd4_t_cxcl13_th1_tfh_mixed]
core_signature:
  rna:
    pos: [IL23R, RORC, IL17A, CCR6, KLRB1]
    neg: [FOXP3, CD8A]
---

# IL23R+ TH17 Cell (CD4_C08-IL23R; MSS-tumour-enriched)

> 结直肠癌肿瘤与黏膜中的 `IL23R+ RORC+ IL17A+` CD4 辅助 T 状态：**肿瘤富集且 MSS 偏倚**（与 MSI-H 富集的 [[cd4_t_cxcl13_th1_tfh_mixed]] 呈镜像），在 MSS 的 TCGA COAD/READ（n=286）Bulk 层面同样升高；并是 [[cd4_t_treg_il17_rorc]] 的**发育来源**（TCR 共享 + STARTRAC-tran）[r1]。

## Contexts

### Homo sapiens · Colorectum (CRC, treatment-naive)
- **RNA** (`plate-based full-length scRNA + paired TCRαβ`, 10,805 post-QC T cells / 12 patients; 8 MSS + 4 MSI-H): +IL23R[r1], +RORC[r1], +IL17A[r1]
- **Cluster**: `CD4_C08-IL23R`（12 个 CD4 簇之一；`CD4+CD25^-/int` TH 分选门内）[r1]
- **富集方向**: **tumour-enriched**；**MSS-biased**（MSI-H 侧上升的是 `CD4_C09-CXCL13` BHLHE40⁺ Th1-like）[r1]
- **Bulk 验证**: TH17 签名在 **MSS TCGA COAD/READ（n=286）** 中升高；MSI-H（n=62）侧升高的是 CXCL13⁺BHLHE40⁺ Th1-like 签名[r1]
- **STARTRAC-tran**: 与肿瘤 Treg 中的 [[cd4_t_treg_il17_rorc]] 共享 TCR → 判读为 TH17 → iTreg 的转换来源支[r1]
- **跨癌种**: TH17 与 IEL 是 **CRC-specific** 特征（CRC 相对 HCC/NSCLC 升高）；NSCLC 以 TRM(ZNF683) 富集[r1]

### Homo sapiens · Colorectum (adjacent normal mucosa)
- **RNA** (`full-length scRNA`): 黏膜内亦可检出，符合黏膜屏障相关的 TH17 生态位[r1]

## Distinguishing

- **vs [[cd4_t_treg_il17_rorc]]**: 共享 `RORC` 轴与 TCR 克隆；判据为 `-FOXP3 +IL17A`（TH17）vs `+FOXP3 -IL17A`（iTreg）—— `FOXP3⁺RORγ⁺` 共表达见于后者 IHC[r1]。
- **vs [[cd4_treg_il10_gut_niche]]（CD4_C11-IL10 / c26）**: 二者共享 `IL23R`（该基因跨谱系，不能作 TH17 判据）；后者 `+FOXP3/+IL10` 为 Treg 身份[r1]。
- **vs [[cd4_t_tfh_ifng_th1]]（CD4_C07-GZMK）与 [[cd4_t_cxcl13_th1_tfh_mixed]]（CD4_C09-CXCL13）**: 后两者为 `IFNG⁺` Th1-like（`TBX21⁺`），TH17 以 `IL17A/RORC/IL23R` 定义；MSI-H 侧扩增的是 CXCL13⁺ Th1-like 而非 TH17[r1]。
- **vs [[cd4_t_temra_gnly]]（CD4_C03-GNLY）**: 后者 `NKG7/PRF1/GNLY/GZMH` 细胞毒程序，非 `IL17A` 型[r1]。

## Annotation Pitfalls

- **`IL23R` 跨谱系共享**：`IL23R` 同时出现在 Treg 状态（[[cd4_treg_il10_gut_niche]]、[[cd4_t_treg_il17_rorc]]），故 `+IL23R` 不能单独作 TH17 判据，须配 `+IL17A`/`+RORC` 且 `-FOXP3`[r1]。
- **`IL17A` 在 scRNA 上检出低**：`IL17A` 为低丰度活化转录本，plate-based full-length 才相对可靠；在液滴 3′ 平台常 dropout，判读应退守 `+IL23R/+RORC/+CCR6` 与 `-FOXP3`[r1]。
- **MSS/MSI 是"对照轴"，不是"量级"**：本文的 MSS 偏倚来自簇比例方向与 TCGA Bulk 签名方向两个口径；写结论必须标对照轴（MSI-H n=62 vs MSS n=286）[r1]。
- **"TH17 富集"不等于"IL-17 蛋白已验证"**：本簇的功能证据为转录组 + Bulk 签名，未做本簇 IL-17 蛋白/功能验证[r1]。
- **TCR 共享推断为相关性**：TH17 → iTreg 由 clonotype 共享 + STARTRAC-tran 推断，作者明确为**非直接谱系追踪**[r1]。
- **`KLRB1`(CD161) 亦见于 Treg/其他 T 状态**，在本簇中只作辅助描述[r1]。

## References

- [r1] Zhang, L., et al. (2018). Lineage tracking reveals dynamic relationships of T cells in colorectal cancer. Nature. 10.1038/s41586-018-0694-x | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- 父页 [[cd4_t_cell]]；同克隆的 Treg 命运见 [[cd4_t_treg_il17_rorc]]；MSI-H 镜像群体见 [[cd4_t_cxcl13_th1_tfh_mixed]]（BHLHE40 轴，见 [[bhlhe40_cxcl13_th1_msi_msi_checkpoint_axis]]）。
- 上游语境：[[crc_t_cell_lineage_tracking_zhang2018]]；克隆指标定义见 [[startrac_lineage_indices]]。