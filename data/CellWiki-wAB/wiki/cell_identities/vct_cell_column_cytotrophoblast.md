---
id: vct_cell_column_cytotrophoblast
type: cell_identity
granularity: cell_state
title: Cell-Column Cytotrophoblast (VCT-CCC) — NOTCH1-Driven Proliferative Column State
aliases: [VCT-CCC, Cell column cytotrophoblast, CCC, Cell-column CTB, VCT-CCC (Arutyunyan 2023)]
cl_id: CL:0000351
parent: villous_cytotrophoblast_egfr_nrp2_met
confused_with: [villous_cytotrophoblast_egfr_nrp2_met, extravillous_trophoblast_proliferative_evt1, vct_fusing_syncytial_intermediate]
core_signature:
  rna:
    pos: [NOTCH1, ITGB6, ITGA2, LPCAT1, CDH5, FOXM1]
    lo: [TP63, WLS, TNIK]
    neg: [HLA-G, MKI67]
  protein:
    pos: [NOTCH1, ITGB6]
    neg: [HLA-G]
  chromatin:
    motifs: [NOTCH1, RBPJ, FOXM1]
---

# Cell-Column Cytotrophoblast (VCT-CCC)

> 绒毛细胞滋养层脱离绒毛表面、构成**锚定绒毛细胞柱（trophoblast shell / cell column）**的增殖态。是 `VCT → VCT-CCC → EVT-1 → EVT-2` 侵袭路径的**第一站**：由 [[villous_cytotrophoblast_egfr_nrp2_met]] 经 **FOXM1–NOTCH1 轴**转变而来（`NOTCH1` 上调触发 `IRF6`/`TP63` 下调），并作为 [[extravillous_trophoblast_proliferative_evt1]] 与 [[extravillous_trophoblast_distal_evt2]] 的前体[r2]。

## Contexts

### Homo sapiens · Placenta (normal first trimester, 5–13 PCW) — ME2 trophoblast shell
- **RNA** (`snRNA-seq`, 10x): +NOTCH1[r2], +ITGB6[r2], +ITGA2[r2], +LPCAT1[r2], +CDH5[r2], +FOXM1[r2], lo:TP63[r2], lo:WLS[r2], lo:TNIK[r2], -HLA-G[r2]
- **Cell cycle** (`snRNA-seq`, proliferation module): 本状态**仍处于细胞周期**（细胞周期基因高、`MKI67` 可检出）—— 这是它作为“**增殖性**细胞柱层”的定义性属性；同时它已是 `-HLA-G`，故 `-HLA-G` 不得读作“非侵袭路”（与本状态相对，终末 dEVT 才展示 `-MKI67`）[r1,r2]
- **RNA** (`snRNA-seq`, differential vs VCT): NOTCH1 与 FOXM1 上调；**TP63、WLS、TNIK、LGR5 下调** —— 与 [[villous_cytotrophoblast_egfr_nrp2_met]] 的“`TP63+ BCAM+ LGR5+ WLS+ TNIK+`”极性**相反**，这是本状态的核心判别面[r2]
- **Chromatin** (`10x Multiome` snRNA+snATAC, MEFISTO 联合因子): `NOTCH1`/`RBPJ` 基序可及性随该转变上升；`FOXM1` 因子与**细胞周期**模块耦合（联合因子 F2 cycling）[r2]
- **Spatial** (`Visium` + cell2location 去卷积): 定位于**微环境 ME2（绒毛与蜕膜之间）**，即细胞柱/滋养层壳区域[r2]
- **Spatial** (`smFISH`/`IHC`): 位于锚定绒毛的细胞柱内，与下层 `HLA-G+` EVT 形成上下极性的连续层[r2]

### Homo sapiens · Placenta (normal first trimester) — 转变与分化轴
- **Trajectory** (`StOrder`, PAGA + 空间高斯过程): VCT 的共同祖先节点分出两条路——**合体路**（经 [[vct_fusing_syncytial_intermediate]] 到 [[syncytiotrophoblast]]）与**侵袭路**（经本状态进入 EVT）[r2]
- **Chromatin** (`Multiome`, MEFISTO 因子 F4/F6): 本状态位于 F4（早期侵袭）的起始端；F6 为晚期侵袭，F10 对应 eEVT；作者**排除 F5 作为技术性因子**（不得把 F5 当作生物学程序）[r2]
- **Regulatory axis**: 详见 [[foxm1_notch1_axis_vct_to_cell_column_transition]]（NOTCH1 介导的 `IRF6`/`TP63` 下调）[r2]

### Homo sapiens · Placenta (in vitro, PTO/TSC benchmark)
- **RNA** (`snRNA-seq` of primary trophoblast organoids, PTOs): PTOs **扩增 VCT-CCC 与早期 EVT-2 样状态**；而 TSCs 不产生 bona fide VCT，只给出不成熟的 iEVT-early。两侧**均不产生 GC 与 eEVT** —— 参见 [[organoid_tsc_model_benchmark_limits_gc_eevt_absent]][r2]

## Distinguishing

- **vs [[villous_cytotrophoblast_egfr_nrp2_met]]**: VCT 是 `TP63+ BCAM+ LGR5+ WLS+ TNIK+`（绒毛内单层、双分化潜能）；VCT-CCC **下调 TP63/WLS/TNIK** 并**上调 NOTCH1/ITGB6/ITGA2/LPCAT1/CDH5**，已脱离绒毛表面进入细胞柱[r2]。**不可**把 `TP63-lo` 当作 dropout——它是该转变的**判别特征**（且方向与 F4/AUC 一致）[r2]。
- **vs [[extravillous_trophoblast_proliferative_evt1]]**: EVT-1 是**离开细胞柱后的增殖性 EVT**，以 `JAG1`/`HES4` NOTCH 输出 + `GATA6` 为特征；VCT-CCC 仍属细胞柱内的柱状增殖层，以 `NOTCH1`/`ITGB6`/`LPCAT1` 为特征[r2]。
- **vs [[vct_fusing_syncytial_intermediate]]**: 合体路中间态为 `GREM2-hi` + ERV 融合基因（`ERVW-1`/`ERVFRD-1`/`ERVV-1`）`-hi`、`WLS/TNIK/LGR5` low；本状态**同样低 WLS/TNIK 但不高 GREM2/ERV**，且 NOTCH1 高 —— 判别必须用**两条轴同时**（GREM2/ERV vs NOTCH1/ITGB6），单用「WLS/TNIK low」会把两侧混淆[r2]。
- **vs [[decidual_extravillous_trophoblast_hlag_pdl1]]**: dEVT 是 `HLA-G-hi`、细胞周期熄灭的终末侵袭态；VCT-CCC 仍增殖且 `-HLA-G`[r1,r2]。**禁止**把 `-HLA-G` 读作“非侵袭路”——本状态正是侵袭路的起点[r2]。
- **`ITGA2` 的二义性**: `ITGA2` 在本状态与 eEVT 侧（`COL21A1–ITGA2` 受体端）都出现，故 `ITGA2+` **不能**单独区分细胞柱 CTB 与 eEVT，须配 `NOTCH1/ITGB6/LPCAT1`（CCC）或 `NCAM1/GGT1/MMP12`（eEVT）[r2]。

## References

- [r1] Vento-Tormo, R., Efremova, M., Botting, R. A., Turco, M. Y., Vento-Tormo, M., Meyer, K. B., ... & Teichmann, S. A. (2018). Single-cell reconstruction of the early maternal–fetal interface in humans. Nature, 563(7731), 347-353. 10.1038/s41586-018-0698-6 | year: 2018 | if: 50.5 | weight: 46.5
- [r2] Arutyunyan, A., Roberts, K., Troulé, K., Wong, F. C. K., Prigmore, E., Teissandier, A., ... & Vento-Tormo, R. (2023). Spatial multiomics map of trophoblast development in early pregnancy. Nature, 616(7955), 143-151. 10.1038/s41586-023-05869-0 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **粒度**：本页为 `cell_state`，`parent: villous_cytotrophoblast_egfr_nrp2_met`（VCT 的柱状增殖态，非独立谱系）。Cell Ontology 共享 `CL:0000351`（trophoblast）——**同一 CL 号挂在多个 trophoblast 状态页上属预期**，不可用 `cl_id` 单独判身份。
- **命名去前缀**：原论文聚类标签 `ME2` 属**微环境（microenvironment）编号**而非细胞簇编号；本库把 ME 编号收入正文语境（见 [[arutyunyan2023_early_pregnancy_spatial_multiomics]]），`id` 使用跨论文规范名。
- **证据层级**：`NOTCH1` 上调 + `TP63`/`IRF6` 下调的**因果方向**来自 MEFISTO 联合因子与 RNA/ATAC 的**相关**结构 + 文献先例，**未**在本数据中做 NOTCH1 扰动实验；`FOXM1–NOTCH1` 的“轴”应读作**发育程序**而非已验证的调控级联[r2]。
- **PTO 的可用性**：若研究问题涉及细胞柱（VCT-CCC）或 EVT-2-early，PTO 是合适模型；若涉及 GC 或 eEVT，PTO/TSC **均不可替代**（母体蜕膜与动脉线索缺失）[r2]。
- **与 [r1] 的口径差**：`[r1]`（Vento-Tormo 2018）把侵袭路径直接写作 `VCT → EVT`，未解析细胞柱中间态；本页的 VCT-CCC 是对该段路径的**细化**而非替换 —— 引用旧叙事的 `VCT → EVT` 时仍成立（见 [[decidual_extravillous_trophoblast_hlag_pdl1]]），但不得据此否认中间态存在[r1,r2]。