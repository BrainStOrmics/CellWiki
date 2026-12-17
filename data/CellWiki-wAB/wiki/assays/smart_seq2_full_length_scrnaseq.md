---
id: smart_seq2_full_length_scrnaseq
type: assay
title: Smart-seq2 Full-Length Plate-Based scRNA-seq (96-Well Sorted Single Cells)
modality: rna
aliases: [Smart-seq2, Smart-seq, plate-based scRNA-seq, FACS-sorted 96-well scRNA-seq, full-length scRNA-seq]
---

# Smart-seq2 Full-Length Plate-Based scRNA-seq (96-Well Sorted Single Cells)

> 96 孔板分选单细胞 + 全长 cDNA 扩增的板式 scRNA-seq。**深度优先、通量受限**：单细胞基因检出数远高于液滴法，但每次实验仅覆盖数百至数千细胞。

## Detection Biases

- **全长转录本覆盖（含 3' 与 5' 端）**：全长 cDNA + 转座酶打断，理论上对基因全长均匀取样，因此可分辨剪接异构体、5' 端与内部外显子——这是 [[scrna_10x_3p]] / [[scrna_10x_5p]] 的 3'/5' 端计数做不到的（异构体类特征见 [[cd45_isoforms]]）[r1,r2]。
- **低丰度转录本检出率高**：单细胞转录本捕获效率接近 1 个分子的量级，`TMEM255B` 这类中低表达表面/跨膜基因在板式法里稳定检出，在液滴法中常呈零膨胀[r1,r2]。
- **通量天花板**：FACS 单细胞直接落入含裂解液的 96 孔板，通量为 96 孔 × 板数；跨器官/跨条件比较时往往只能用**共同子集**（如禽类内耳听觉-前庭比较中合并 512 细胞的 working set）[r1]。
- **无 UMI**：依赖 PCR 去重或直接以标准化读段数定量，扩增偏倚会放大高表达转录本的方差[r1]。

## QC & Artifact Signals

- **空孔与碎片孔**：无 UMI 的板式法中「空孔」不表现为液滴法那样的 ambient 基因计数，而表现为基因检出数骤降；须按检出基因数/ERCC 设定阈值排除[r1]。
- **PCR 扩增偏倚**：Smart-seq2 采用 biotin-TSO + 长 PCR 循环，GC 与转录本长度偏倚均高于 UMI 法；比较绝对表达量时须谨慎[r1]。
- **完整细胞 vs 细胞核**：板式法通常需要**完整活细胞**，故大而脆弱细胞（如成熟毛细胞、神经元）的捕获仍受酶解与机械分离影响；冻存组织需改用 [[snrna_seq]]。
- **解离应激（板式法同样存在）**：FACS 前仍需酶解/机械解离，[[dissociation_stress_signature]] 同样会发生，只是板式法无液滴式 ambient soup[r1]。

## Cross-modal Alignment

- **跨平台比较必须重定基因集合**：板式法与液滴法的检出基因集高度不对称；跨器官/跨技术对比前须先收敛到共同表达基因（如 Seurat `SCTransform` + 共变基因/PCA）再建联合降维[r1]。
- **可作为液滴法 marker 的「金标准」**：板式法的低 dropout 使其适合作为标记基因真值集，再用 [[hcr_in_situ_hybridization]] / 蛋白染色做原位确认[r1]。
- **与 [[snrna_seq]] 的互补**：细胞内定位 vs 全细胞 RNA；后者更易捕获胞浆长转录本[r2]。

## References

- [r1] Sato, M. P., et al. (2025). Transcriptomic comparison of avian auditory and vestibular sensory epithelia. iScience. 10.1016/j.isci.2025.113780 | year: 2025 | if: 4.6 | weight: 4.1
- [r2] Picelli, S., Faridani, O. R., Björklund, Å. K., Winberg, G., Sagasser, S., & Sandberg, R. (2014). Full-length RNA-seq from single cells using Smart-seq2. Nature Protocols, 9(1), 171-181. 10.1038/nprot.2014.006 | year: 2014 | if: 14.7 | weight: 3.7

## Notes

- 与目录内 [[scrna_10x_3p]]、[[scrna_10x_5p]]、[[snrna_seq]] 并列的第四类 RNA 读出；差别在**通量 vs 深度**的取舍而非化学原理。
- 板式法常见衍生物：Smart-seq+ (搭桥预扩增)、FLASH-seq、VASA-seq——同属全长/高深度家族，检出偏倚与本页一致。