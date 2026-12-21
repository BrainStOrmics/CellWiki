---
id: glioblast_radial_glia_transition_program
type: feature
feature_kind: program
title: Radial Glia -> Glioblast Transition Program (~6,000 genes; Tnc/Egfr/Olig1/Olig2/Aqp4/Stat3) with Regional-Identity Loss in OPC
aliases: [glioblast transition program, RG-to-glioblast divergence, 6000-gene glial transition]
modalities: [rna]
key_cells: [radial_glia_neurogenic, glioblast, pre_opc_early_gliogenic, oligodendrocyte, astrocyte]
---

# Radial Glia → Glioblast Transition Program

> 胚胎脑发育中**最大的单次转录转变**：神经源性放射状胶质（[[radial_glia_neurogenic]]）→ 胶质定向的 glioblast（[[glioblast]]）之间约 **6,000 个基因** 的差异。附带一个关键不对称性——**神经源性放射状胶质保留区域身份，而 OPC/少突胶质谱系在定向后丢失区域身份**[r1]。

## Composition / Mapping

### 转变的两端
- **起点 · Neurogenic radial glia**（E12–E16）：`Neurog2+`, `Dlx2+`；**约 89% 的 600+ 细胞周期基因**在此富集；按区域分成离散簇（**区域身份保留**）[r1]。
- **终点 · Glioblast**（glial-committed）：`Tnc+`, `Egfr+`, `Olig1+`, `Olig2+`, `Aqp4+`, `Stat3+`，并携带**谷氨酸受体与 GABA 受体基因**（提示已具备接收神经元信号的元件）[r1]。
- **差异规模**：glioblast-vs-radial-glia 对比中**约 6,000 个基因被富集** —— 超过该图谱中其他任何转变（如组织者分化）[r1]。

### Pre-OPC（最早胶质生成态，E12–E13）
- `Egfr+`，配 Notch 配体 **`Dll1+`, `Dll3+`, `Dll4+`**；高 `Olig1`、`Olig2`、`Crlf1+`（可溶性 Cntfr 通路）[r1]。
- 与 OPC 关系最近（[[pre_opc_early_gliogenic]]），被读作**胶质生成的起点事件**[r1]。

### 亚谱系的区域化不对称
- **端脑偏向的 glioblast** → 支持星形胶质谱系（telencephalic-biased glioblast → astrocyte）[r1]。
- **非端脑 glioblast / OPC**：**混合** 前脑/中脑/后脑来源（mixed origin）[r1]。
- **Astrocyte 首现**：约 E15，`Gfap+`, `Agt+`, `Aqp4+`（见 [[astrocyte]]）[r1]。

### 区域身份的丢失（本 feature 的第二条轴）
- **Neurogenic radial glia 保留** 区域簇；**OPC/少突胶质谱系丢失** 区域身份[r1]。
- **丢失是「衰减」而非「抹除」**：以 glioblast/OPC 训练的 **TF 区域分类器仍能回收低水平区域defining 基因** 信号 —— 即区域身份 *attenuated, not erased*[r1]。
- 该不对称与「区域化干细胞池」的早期 organization（[[neuroepithelial_octant_spatial_divergence]]）构成前后对照：早期以区域为主，胶质定向后区域逐渐退场，唯有神经元谱系（尤其皮层兴奋性，见 [[cortical_excitatory_pseudolineage]]）保留强区域印记[r1]。

## Cross-modal Behavior

- **仅 scRNA-seq（10x Chromium v1，见 [[scrna_10x_3p]]）**：本 feature 无配对蛋白/染色质数据；`Tnc`/`Egfr`/`Olig2` 的阳性是**转录本**层证据，写作蛋白阳性属越界[r1]。
- **与 HybISS 的关系**：HybISS（[[hybiss_in_situ_sequencing]]）为 **E10.5** 单时点、119 基因面板；E12–E16 的胶质转变**不在**其时间/面板覆盖内，故本 feature 无空间验证[r1]。
- **与 Allen ISH（Voxhunt）的关系**：Voxhunt 映射到 E11/E13，覆盖 glioblast 出现的早段，`Egfr`/`Olig2` 类基因的立体定位可作部分正交证据；E15+ 的 astrocyte 出现无空间对照[r1]。
- **与成年图谱的 continuity**：OPC 谱系在 Zeisel 2018（[[mouse_nervous_system_cell_atlas_zeisel2018]]）中被记为**脑内单一共同类型**，并保留 `Hox` 位置记忆 —— 与本页「区域身份衰减但未抹除」方向一致[r1]。

## Specificity & Pitfalls

- **`Egfr` 不是胶质谱系唯一门控**：`Egfr` 亦见于其他前体；必须与 `Olig1/Olig2` + `Tnc` 或 Notch 配体组合联用[r1]。
- **`Tnc` 高表达不等于 glioblast**：`Tnc` 是胞外基质基因，反应性/星形谱系亦可高表达；在本数据集的语境（`Egfr+ Olig2+ Tnc+` 组合）才成立[r1]。
- **「6,000 基因」是差异量，不是分类器**：它是该对比的富集基因总数；不得把「6,000」当作可迁移的阈值或 marker 数（不同对比窗会变）[r1]。
- **区域分类器回收低信号会被误读为「区域身份仍完整」**：分类器在高维空间对弱信号敏感，能回收 ≠ 该基因有生物学意义的表达量；须以表达量直方图而非分类准确率作判据[r1]。
- **`Dll1/3/4` 共表达的含义**：三个 Notch 配体同时高表达提示自分泌/近邻 Notch 激活，但是否构成 Notch 依赖（如 ligand-presenting）需功能实验，原文未做[r1]。
- **`Aqp4` 在 glioblast 阶段已出现**：不应把 `Aqp4` 阳性直接读作成熟星形胶质（未成熟前体亦可表达）；门控需结合 `Gfap/Agt` 与 E15 之后的时间窗[r1]。
- **pre-OPC → OPC 的连续性**：两者转录组最接近，簇边界受聚类分辨率影响；「pre-OPC」作为**过渡态**而非独立 cell_type 的读法更稳妥[r1]。

## References

- [r1] La Manno, G., Siletti, K., Furlan, A., Gyllborg, D., Vinsland, E., Mossi Albiach, A., ... & Linnarsson, S. (2021). Molecular architecture of the developing mouse brain. Nature, 596(7870), 92-96. 10.1038/s41586-021-03775-x | year: 2021 | if: 50.5 | weight: 48

## Notes

- **承载页**：[[glioblast]]（`parent: radial_glia_neurogenic`）、[[pre_opc_early_gliogenic]]（`parent: glioblast`）；对照端为 [[radial_glia_neurogenic]]（`parent: neuroepithelial_early_embryo`）。
- **下游连续性**：[[oligodendrocyte]]（OPC→COP→NFOL→MOL 的脑内共同类型）；[[astrocyte]]（E15 首现）。
- **上游 context**：[[mouse_embryonic_brain_development_lamanno2021]]。
- **肿瘤学外延**：GBM 的非整倍体肿瘤细胞匹配到**胚胎**前体（含 proliferating progenitors），含 `egfr` 类程序；见 [[aneuploid_embryonic_euploid_adult_tumor_reference_mapping]][r1]。