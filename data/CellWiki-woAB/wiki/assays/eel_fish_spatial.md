---
id: eel_fish_spatial
type: assay
title: EEL FISH (Enhanced Electric-Field FISH) — 440-Gene Spatial Transcriptomics
modality: spatial
aliases: [EEL FISH, Enhanced Electric-Field FISH, EEL-FISH, 440-gene EEL FISH]
---

# EEL FISH (Enhanced Electric-Field FISH)

> 电场驱动的迭代杂交空间转录组：在组织切片上多轮成像，单张切片可解析数百基因的亚细胞级定位。在 Braun 2023 中以 **440 基因 panel、3 张矢状切片**验证 scRNA-seq 簇的解剖域归属[r1]。

## Detection Biases

- **Panel 依赖（非全转录组）**: 仅 440 个预先选定基因；簇身份的判定受 panel 覆盖度限制——某簇的 scRNA-seq marker 若不在 panel 内，空间上**不可判为阴性**[r1]。
- **靶向基因集偏向**: panel 由 scRNA-seq 差异基因挑选，已被 scRNA-seq 捕获的群体（大簇、高表达簇）被系统性偏好；稀有/低表达群体容易被 `-` 误读[r1]。
- **切片平面偏置**: 仅 3 张**矢状**切片，覆盖的是该平面的解剖域；侧向（冠状/轴位）结构域在该平面可能不连续或缺失，不得据单切片推断三维分布[r1]。
- **转录本分辨率 vs 细胞分割**: EEL FISH 为 mRNA 原位计数，须叠加细胞分割/域划分才能落到「细胞类型」层面；当分割差时（大胞体、胞体稀疏的神经上皮），信号可被错配到邻近细胞[r1]。

## QC & Artifact Signals

- **电场贴壁/穿透不足**: 电场辅助的探针递送若在组织边缘或致密区失效，可造成**区域性的整体信号衰减**（而非真实生物学低表达）；须以看家基因/负对照探针的空间均匀性检查[r1]。
- **迭代成像漂移与配准误差**: 多轮杂交-成像的切片位移累积会造成同一细胞跨轮错位；未做轮间配准会**人为产生「共表达」假象**[r1]。
- **组织形态完整性**: 冷冻/固定质量差的区域（对应 scRNA-seq 侧的「损伤区域」）信号散乱，须与形态学对照筛查[r1]。
- **Panel 内背景/自发荧光**: 红细胞与含铁区域的自发荧光可在高背景通道冒充阳性[r1]。

## Cross-modal Alignment

- **簇 → 解剖域映射（BoneFight / FISHscale）**: 用聚类后的 scRNA-seq 参考签名对 EEL FISH 空间基因谱做域注释（BoneFight 标注 + FISHscale 交互式聚类与空间绘图），把每个解剖域回指到 scRNA-seq 簇[r1]。
- **正向验证 / 负向判据**: 空间归属与 scRNA-seq 簇身份一致视为**正向支持**；**不一致不得单方面否证** scRNA-seq 簇——优先怀疑 panel 覆盖、切片平面或分割误差[r1]。
- **与 Visium 的互补**: 同一论文另用 8 张 10x Visium 切片（无面板限制但分辨率低、spot 为多细胞）；EEL FISH 提供**基因级、亚细胞级**精度，Visium 提供**全转录组、低分辨率**的宽覆盖，两者交叉确认才能把「域」与「簇」对齐[r1]。
- **与 scRNA-seq 联合判读**: EEL FISH 的空间域划分常被用于复核误解剖（dissection-provenance）判定——例如某些「异位」群体在空间上确实位于相邻解剖域而非取材污染（反之亦然）[r1]。

## References

- [r1] Braun, E., et al. (2023). Comprehensive cell atlas of the first-trimester developing human brain. Science. 10.1126/science.adf1226 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- **配套软件**: BoneFight（解剖域标注）与 FISHscale（聚类/空间可视化）[r1]。
- **规模**: 440 基因 panel、3 张矢状切片；对照 8 张 Visium 切片[r1]。
- 同类需求下与 [[scrna_10x_3p]] 靶向 panel 方案（如 Xenium/CosMx 类）不同：EEL FISH 的 panel 为**论文定制**，跨研究不可直接复用同一基因集[r1]。