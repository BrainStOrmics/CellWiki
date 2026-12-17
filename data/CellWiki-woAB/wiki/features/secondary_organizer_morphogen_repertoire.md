---
id: secondary_organizer_morphogen_repertoire
type: feature
feature_kind: program
title: Secondary Organizer Morphogen Repertoire Taxonomy (Shh-ventral vs Wnt/Bmp-dorsal; Fgf boundary inducers; Neuregulin antihems)
aliases: [secondary organizer taxonomy, organizer morphogen repertoire, ZLI-cortical hem-roof plate program]
modalities: [rna, spatial]
key_cells: [secondary_organizer_shh_ventral, secondary_organizer_wnt_bmp_dorsal]
---

# Secondary Organizer Morphogen Repertoire Taxonomy

> 分泌形态发生素的 **radial-glia-like 组织者细胞**的转录组分类法：**4 个腹侧化 Shh+ 组织者 + 4 个背侧化 Wnt/Bmp+ 组织者 + 3 个 Fgf 边界诱导者 + 2 个较晚出现的 Neuregulin antihem 组织者**。这是「发育组织者理论」在单细胞层面的转录组验证——组织者不是概念,而是可枚举的细胞簇[r1]。

## Composition / Mapping

### 腹侧化组织者（`Shh+`，4 簇）→ [[secondary_organizer_shh_ventral]]
| 组织者 | 判别 marker |
|---|---|
| 下丘脑底板（hypothalamic floor plate） | `Shh+`, `Dlk1+`（Notch 配体）；**显著 `Spon1−`, `Ntn1−`**（唯一）[r1] |
| Zona limitans intrathalamica（ZLI） | `Wnt5a+`, `Wnt5b+`, `Lrtm1+`, `Pappa+`[r1] |
| 中脑底板（mesencephalic floor plate） | 共享 `Wnt5a/Wnt5b/Lrtm1` + **`Dkk2+`**（判别性）[r1] |

- **共享 core**：ZLI 与中脑底板共享 `Wnt5a/Wnt5b/Lrtm1`；**下丘脑底板与之不同**（`Dlk1+` 而非 Wnt5 模块）——故「Shh+」只是上位门控，簇内判别需靠上述组合[r1]。

### 背侧化组织者（`Wnt/Bmp+`，4 簇）→ [[secondary_organizer_wnt_bmp_dorsal]]
- **共享模块**：`Wnt9a+`, `Wnt3a+`, `Rspo1+`, `Rspo3+`, `Bmp6+`[r1]
| 组织者 | 判别 marker |
|---|---|
| Cortical hem | `Wnt7b+`, `Rspo2+`[r1] |
| Roof plate（roof plate，脊髓/后脑通用） | `Wnt3+`, `Fzd10+`[r1] |
| 中脑 roof plate | `Ntf3+`[r1] |
| 菱脑 roof plate | `Sost+`[r1] |

### 其他组织者类
- **Fgf 表达的边界诱导者（3 簇）**：位于区域边界（如 MHB 邻域）；以 Fgf 家族为签名[r1]。
- **Neuregulin 表达的 antihem 组织者（2 簇）**：**出现较晚**（时间上晚于 Shh+ / Wnt-Bmp+ 组织者）；功能上与 cortical hem 相对（antihem，即背侧中线的第二个诱导源）[r1]。

### 空间 ground truth
- **HybISS 119 基因原位测序（E10.5，见 [[hybiss_in_situ_sequencing]]）** 解析出 40 个胚胎 territor，每个 territor 的信号/patterning repertoire 唯一 → 组织者簇的形态发生素组合在组织原位得到印证[r1]。
- **边界诱导者与 antihem 的时序**：HybISS 为 E10.5 单时点，**无法**独立验证「Neuregulin antihem 更晚出现」这一时序论断（该论断来自 scRNA 时间窗分布）[r1]。

## Cross-modal Behavior

- **scRNA ↔ HybISS**：HybISS 为 119 基因靶向面板；面板外的形态发生素基因在空间层**未测量**，不得当作阴性[r1]。
- **scRNA ↔ 组织者功能**：本 taxonomy 只给出**转录组定义**；「是否真的在分泌并在原位建立梯度」需形态学/梯度测量，原文未做。故本 feature 的「组织者」是**分子定义**，不是**功能验证**[r1]。
- **时序**：Shh+ 腹侧组织者（E9–E11）与 Wnt/Bmp+ 背侧组织者同期；Fgf 边界诱导者同期；Neuregulin antihem 稍晚[r1]。

## Specificity & Pitfalls

- **「表达形态发生素」≠「组织者」**：判定组织者必须同时满足 (1) radial-glia-like 形态（对应 [[radial_glia_neurogenic]] 邻域）与 (2) 形态发生素组合 + 邻域诱导逻辑。单看 `Shh+` 或 `Wnt3a+` 会把普通底板/roof 细胞误判为组织者[r1]。
- **`Wnt5a/Wnt5b/Lrtm1` 不具簇特异性**：ZLI 与中脑底板共用该组合，必须加 **`Dkk2`（中脑底板）** 才能分开；只用 Wnt5 组合会导致两簇合并[r1]。
- **`Dlk1` 是 Notch 配体，不是泛底板 marker**：下丘脑底板的定义性观测反而是**阴性证据**（`Spon1−`, `Ntn1−`）——在候选筛选中要用**双重排除**才唯一[r1]。
- **`Bmp6` 出现在背侧组织者共享模块中**：这与其它组织/器官语境中的 `Bmp6` 极性不相干，不得跨语境套用（见库内既有 `Bmp6` 极性矛盾登记）[r1]。
- **`Sost` 是菱脑 roof plate 标记**但同时也是公认的 Wnt 拮抗剂——与其所在的 Wnt/Bmp+ 背侧模块在语义上张力（同簇表达 Wnt 又表达拮抗剂）；原文未解释，属**未解决**的观测[r1]。
- **组织者簇数少（13 簇）**：`4+4+3+2 = 13` 的枚举在该数据集内成立；若换数据集/时点，簇数会变，不得把「13」当常数[r1]。
- **形态发生素梯度不来自单细胞**：单细胞解离破坏空间，梯度方向与长度不可从 scRNA 推断；必须回到 HybISS/ISH[r1]。

## References

- [r1] La Manno, G., Siletti, K., Furlan, A., Gyllborg, D., Vinsland, E., Mossi Albiach, A., ... & Linnarsson, S. (2021). Molecular architecture of the developing mouse brain. Nature, 596(7870), 92-96. 10.1038/s41586-021-03775-x | year: 2021 | if: 50.5 | weight: 48

## Notes

- **归属细胞**：[[secondary_organizer_shh_ventral]]、[[secondary_organizer_wnt_bmp_dorsal]]；两者 `parent` 均为 [[neuroepithelial_early_embryo]]。
- **上游 context**：[[mouse_embryonic_brain_development_lamanno2021]]。
- **邻域 feature**：早期八分区 divergence 见 [[neuroepithelial_octant_spatial_divergence]]；组织者所在中线/背腹语境同源[r1]。
- 本页不写 marker 表：所有 `+gene` 判据回到两个 organizer cell_identity 页[r1]。