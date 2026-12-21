---
id: alveolar_macrophage_cd69_resident
type: cell_identity
granularity: cell_state
title: Lung-Resident Alveolar Macrophage (CD69-high residence signature)
aliases: [Alveolar macrophage, AM, Lung-resident alveolar macrophage, CD69-high alveolar macrophage, 肺泡巨噬细胞]
cl_id: CL:0000583
parent: macrophage
confused_with: [macrophage, dendritic_cell, dc_trem2_ccr1_lung]
core_signature:
  rna:
    pos: [CD69]
    neg: [EPCAM, PECAM1]
---

# Lung-Resident Alveolar Macrophage (CD69-high residence signature)

> 肺**驻留**（lung-restricted）肺泡巨噬细胞簇：以 **`CD69`-high** 为驻留签名核心。本文 25 个免疫类型中的 **11 个肺驻留簇**之一；`CD69` 亦为**跨谱系共享的人类肺驻留核心签名**的一部分（与小鼠脾/肠/肝 CD8+ T 细胞驻留签名重叠），髓系另有其特异子节目[r1]。

## Contexts

### Homo sapiens · Lung (normal)
- **RNA** (`10x Chromium 3' scRNA-seq`, 3 donors): hi:CD69[r1]（驻留签名核心）；肺泡巨噬细胞簇为**仅/几乎仅从肺回收**的 11 个簇之一[r1]
- **RNA** (`Smart-seq2` 全长板式): 与 10x 簇互证[r1]
- **Spatial** (`multiplexed smFISH`): 肺泡区室定位；≥2 名与测序不同供体、≥10 视野[r1]
- **分选区室**: `CD31+ CD45+`（内皮+免疫）组分[r1]
- **Tissue-vs-blood 仲裁**: 以 2 例配对**外周血** + 21 类 bulk RNA-seq 参考 + ~5,000 血细胞 scRNA 判定"组织限制 vs 循环"[r1]

### Homo sapiens · Lung (residence program)
- **Program** (`core residency signature`): 人类肺驻留签名在**淋巴细胞**层面被归纳为**核心驻留节目**（与小鼠脾/肠/肝 CD8+ T 驻留签名重叠）；髓系侧补以**髓系特异子节目**[r1]
- **跨簇分布**: `CD69`-high 出现在 11 个肺驻留簇内，**非**本型独有[r1]

## Distinguishing

- **vs 循环单核/巨噬（血液匹配对照）**: 本文以配对血为对照；驻留判定基于**仅从肺回收** + 驻留节目，而非单一 `CD69`[r1]。
- **vs [[dc_trem2_ccr1_lung]]**: 后者为 CCR1+ 新 DC 群、携脂质机器（`APOC1/APOE/CYP27A1`）；本型为肺驻留巨噬簇[r1]。
- **vs [[dc_igsf21_ccr1_asthma]]**: 后者 `IGSF21+ CCR1+`、近端血管旁；与本型分属 DC 与巨噬两轴[r1]。
- **vs [[macrophage]] 泛类**: 本页 `granularity: cell_state`——`CD69`-high 是**驻留态**加密记录，不构成新的 `cell_type`；`cl_id: CL:0000583`（alveolar macrophage）作宽带锚点[r1]。

## Annotation Pitfalls

- **`CD69` 的致命 caveat（作者自陈）**：本文明确提示**肺内细胞的 `CD69` 上调可能是"离开组织（egress）诱导"的表达，而非真正驻留**——因此 `CD69`-high **不得单独**作为驻留判据；须联合「仅从肺回收」与配对血参照[r1]。
- **`CD69` 非巨噬特异**：`CD69` 是泛驻留/激活标志，出现于 T/NK/ILC 等；本型判型不能只靠它[r1]。
- **tissue-vs-blood DEG 的共性技术 caveat**：作者提示部分 DEG 可能源于**胶原酶处理**与**循环 RNA**（如含胶原/游离 RNA 转录本），故血液-组织比较方向须谨慎[r1]。
- **无批次校正**：跨供体比例/簇大小不可合并比较；比较限**同一供体内**[r1]。
- **供体健康**：1 名 75 岁男性（轻度肺气肿、吸烟）与 2 名女性非吸烟者（carcinoid 手术）——"正常肺"并非完全无病变；巨噬细胞节目易受吸烟/炎症影响，解释时应说明[r1]。
- **未捕获细胞**：**神经元与胶质**（极少）、**tuft cell**（疾病相关）、**嗜酸性粒细胞**（需专门分离）未被捕获——本图谱的免疫清单**不含**这些[r1]。

## References

- [r1] Travaglini, K. J., Nabhan, A. N., Penland, L., Sinha, R., Gillich, A., Sit, R. V., ... & Krasnow, M. A. (2020). A molecular cell atlas of the human lung from single-cell RNA sequencing. Nature, 587(7835), 619-625. 10.1038/s41586-020-2922-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- 主图谱 context：[[human_lung_cell_atlas_travaglini2020]]。
- **驻留签名范围**：11/25 免疫类型为肺驻留簇；核心驻留节目跨**淋巴与髓系**，髓系有特异子节目[r1]。
- **同批增殖态**：MP-p（增殖巨噬）、NK/T-p（增殖 NK/T）；本型不在增殖态之列[r1]。
- **规模**：58 populations（15 epithelial / 9 endothelial / 9 stromal / 25 immune）；10x 3' 65,662 cells + Smart-seq2 9,404 cells；3 名供体[r1]。
- 待补：`CD69` 蛋白层「驻留 vs 离体诱导」的对照（离体培养/解离时程）；肺泡巨噬与血液单核的定量比例。