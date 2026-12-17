---
id: kc2_lsec_doublet_artifact_b_cell2
type: feature
feature_kind: program
title: KC2 / B cell2 LSEC Doublet Artifact (no unique DEGs; CD206/ESAM/CD26/CD31/CD38 = LSEC markers) — only ONE bona fide Kupffer cell population
aliases:
  - KC2 doublet
  - B cell2 doublet
  - pseudo-Kupffer cluster
  - KC2 / B cell2 LSEC doublet artifact
modalities: [rna, protein]
key_cells: [kupffer_cell_vsig4_folr2_cd5l_clec4f, lssec_clec4g_lyve1]
---

# KC2 / B cell2 — LSEC 双胞体伪影

> Guilliams 2022 对**既有文献的两个已发表簇**做再分析，给出一个**否证性**结论：所谓「第二个 Kupffer cell 群（KC2）」与「B cell2」不是新的巨噬细胞状态，而是 **LSEC 双胞体（doublets）**[r1]。判据是：这些簇**共表达 `CD206 / ESAM / CD26 / CD31 / CD38` —— 全部是 LSEC 标记**，同时**没有任何 unique DEG**[r1]。结论：肝内**只有一个 bona fide Kupffer cell 群**（`VSIG4+ FOLR2+ CD5L+ CXCL13+`）[[kupffer_cell_vsig4_folr2_cd5l_clec4f]][r1]。

## Composition / Mapping

- **共表达的 LSEC 标记面板**: **`CD206`（MRC1）、`ESAM`、`CD26`（DPP4）、`CD31`（PECAM1）、`CD38`**[r1] —— 本文明确认定这五个**都是 LSEC 标记**，故其组合出现即指向内皮身份
- **unique DEG = 0**: 这些簇相对真实 KC 与真实 LSEC **不产生任何独占差异基因** —— 这是「双胞体而非新状态」的关键判据（新状态应有自己的 unique program）[r1]
- **正确的 KC 身份**: 唯一 bona fide Kupffer 群为 **`VSIG4+ FOLR2+ CD5L+ CXCL13+`**；其中 `CD5L` mRNA 为 **KC 特异**[r1]
- **「B cell2」同理**: 同样被判为 LSEC 双胞体；`CD38` 在此面板中是 LSEC 侧标记，**不可**当作浆细胞/免疫标记使用[r1]

## Cross-modal Behavior

- **RNA（scRNA）层即可识别**: 共表达 + 无 unique DEG 两条在转录层面就能判定，无需蛋白[r1]
- **蛋白（CITE-seq / MICS）层确认**: LSEC 表面 (`CD206`, `CD26`, `CD31`) 与 KC 表面程序在同簇中被同时**蛋白**检出 —— 即双胞体是**蛋白层可见**的异型污染，不是测序噪声[r1]
- **检出为何依赖解离**: 本 atlas 并行跑了**离体**与**体内酶解**两套 scRNA-seq，加上 **snRNA-seq**（最能复现体内真实比例）；双胞体发生率随解离流程变化 ⇒ 是**样本制备**层面的伪影[[snrna_seq]][r1]
- **空间层不救**: 双胞体是解离产物，原位 Visium / MICS 不会给出对应位置 —— 若某簇在空间上无定位，应加重对双胞体的怀疑[r1]

## Specificity & Pitfalls

- **命名撞车警告（本库已登记）**：本页的「KC2 双胞体」与 Ramachandran 2019 的 **`KC(2)` = `TIMD4− MARCO+` Kupffer 亚群**（[[kupffer_cell_timd4_marco_fibrosis_loss]]）**完全不是同一实体** —— 后者是**真实的** Kupffer 亚群（有 MARCO/VSIG4 程序、有纤维化中的选择性丢失方向），前者是**伪影**。两文献的命名惯性相同、结论相反，参见 `contradictions.md`[r1]
- **不要用 `CD206`（MRC1）单独判 KC**: 它在 KC 与 LSEC（以及多种巨噬）上都阳性；在本 panel 里它是 **LSEC 侧**的成员。同理 `CD31/PECAM1` 阳性**不得**被解释成「巨噬细胞表达内皮标记的生物学发现」[r1]
- **「无 unique DEG」不是「表达量低」**: 判据是比较后**没有独占基因**；若某簇只是低质量/low-UMI，也不会有 unique DEG —— 须同时检查该簇是否高表达 LSEC 标记 + 高 UMI 双峰特征，避免把「低质量簇」与「双胞体」混为一谈[r1]
- **KC 与内皮共享程序是真实存在的背景噪声**：Aizarani 2019 已报告 Kupffer 亚群**与内皮共享基因程序**[[kupffer_cell_cd163_vsig4]]；因此本页的判据必须是 **「共表达 + 无 unique DEG」** 两条并列，而不能只看「有内皮基因」[r1]
- **KC 门控的正面写法**：`+VSIG4`, `+FOLR2`, `+CD5L`, `+CXCL13`, `-PECAM1/-ESAM/-CD26`。最佳**蛋白**标记是 **VSIG4**（流式 + 共聚焦，冰冻与石蜡切片均验证）[r1]
- **对下游分析的连带影响**：若不做剔除，`Acvrl1`/BMP 通路信号被内皮污染稀释，会低估 [[alk1_bmp9_bmp10_kc_maintenance_axis]]；「KC 亚群数目」也会被高估[r1]

## References

- [r1] Guilliams, M., Bonnardel, J., Haest, B., Vanderborght, B., Wagner, C., Remmerie, A., ... & Scott, C. L. (2022). Spatial proteogenomics reveals distinct and evolutionarily conserved hepatic macrophage niches. Cell, 185(2), 379-396. 10.1016/j.cell.2021.12.018 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **性质**：本页是**伪影手册条目**（heterotypic doublet 的一个具体、且**推翻了已发表簇**的实例）—— 与本库其他 doublet/ambient 条目同类，但额外具备「文献否证」权重[r1]
- **审计对象**：既往文献报告的 KC2 与 B cell2 两个簇（本文再分析其公开数据）[r1]
- 相关：[[kupffer_cell_vsig4_folr2_cd5l_clec4f]]（唯一 bona fide KC）、[[lssec_clec4g_lyve1]]（真正的内皮身份）、context [[hepatic_myeloid_spatial_proteogenomics_guilliams2022]]
- **冲突状态**：本页与 Ramachandran 2019 的 `KC(2)` 命名撞车但实体不同 —— 已登记 `contradictions.md`，两说并存不合并