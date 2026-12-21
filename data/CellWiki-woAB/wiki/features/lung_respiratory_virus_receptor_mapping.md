---
id: lung_respiratory_virus_receptor_mapping
type: feature
feature_kind: spatial_niche
title: Respiratory Virus Receptor Cell-Type Map (NECTIN4 / CDHR3 / ACE2 / DPP4)
aliases: [lung virus receptor map, respiratory virus entry receptor atlas, NECTIN4-CDHR3-ACE2-DPP4]
modalities: [rna, spatial]
key_cells: [at2_quiescent_wif1_hhip, at2_signaling_wnt_wnt5a, ionocyte_pulmonary, serous_cell_airway, basal_cell_proximal_airway]
---

# Respiratory Virus Receptor Cell-Type Map (NECTIN4 / CDHR3 / ACE2 / DPP4)

> 把 **80 个病毒受体基因（其中 26 个呼吸道病毒受体）**映射到 58 个人类肺细胞类型上的**细胞类型–病毒入侵门户图谱**；配套同一图谱的 **233 个现存肺病基因**映射给出「确认/支持 27 个基因（12 种病）」与「新增候选 culprit 21 个基因（15 种病）」[r1]。

## Composition / Mapping

- **麻疹（measles, MV）— `NECTIN4`**：**club、ciliated、分化中 basal（Bas-d）、goblet** 四类上皮阳性；构成近端气道上皮的麻疹入侵门户 [r1]
- **鼻病毒 C（rhinovirus C）— `CDHR3`**：**ciliated 与 neuroendocrine** 细胞阳性；与临床「鼻病毒 C 加重哮喘/儿童感染」的细胞定位一致 [r1]
- **SARS / COVID-19 — `ACE2`**、**MERS — `DPP4`**：**两者均落在 AT2**（[[at2_quiescent_wif1_hhip]]、[[at2_signaling_wnt_wnt5a]] 所在肺泡上皮）；解释两类冠状病毒共享远端肺泡嗜性 [r1]
- **其它受体轴**：26 个呼吸道病毒受体逐一落到具体类型（详见原文 Supplement）；`CDHR3`/`NECTIN4` 为其中细胞定位最锐利者 [r1]
- **疾病基因并置**：`SERPINA1`、`HHIP`（COPD/emphysema）在人类**选择性定位于 AT2**；新候选 culprit：**周细胞**（肺动脉高压，[[pericyte_tbx5_human_lung]]）、**毛细血管内皮**（房室发育不良，[[alveolar_capillary_endothelial_cap_a]]）、**AT2**（COPD）[r1]

## Cross-modal Behavior

- **RNA（10x 3′ + Smart-seq2）**：受体表达以两平台逐类型表达谱判定；`ACE2` 属低丰度转录本，**3′ 端捕获下易 dropout**，阳性判定以簇级汇总而非单细胞为准 [r1]
- **Spatial（smFISH）**：对**新候选 culprit**（周细胞、毛细血管、Bro1/Bro2）以 smFISH 确认定位；≥2 名独立于测序供体的样本、每定量 ≥10 视野 [r1]
- **蛋白层**：本图谱**未做抗体/蛋白共染**验证受体蛋白，故「受体阳性 = 可被感染」仍为**推断**，须与 ACE2/NECTIN4 蛋白 IHC 及体外感染实验对接 [r1]

## Specificity & Pitfalls

- **受体表达 ≠ 感染许可**：转录本阳性仅为**必要非充分**条件；进入还需辅受体（如 TMPRSS2 类蛋白酶）与细胞状态，本页不给许可性结论 [r1]
- **`ACE2` 低表达陷阱**：AT2 为 `ACE2+` 但单细胞层面信号稀薄，**不得**因个别细胞 `ACE2−` 而排除 AT2 身份；应使用簇级 AT2 门控（`SFTPC`/`SFTPA1`/`ETV5`）[r1]
- **`DPP4` 与 `ACE2` 同落 AT2 但不同受体**：不可互替推断；MERS 与 SARS 的疾病表型差异不在本图谱的细胞定位层面 [r1]
- **`NECTIN4` 广谱 ≠ 泛上皮**：仅 club / ciliated / Bas-d / goblet，**AT1、AT2、离子细胞不在其中** — 用 `EPCAM+` 泛上皮门控会高估麻疹嗜性 [r1]
- **`CDHR3` 只到 ciliated 与 neuroendocrine**：neuroendocrine 细胞极稀少，其贡献有抽样不确定性 [r1]
- **疾病基因 culprit 的层级**：「确认/支持」为文献既有 culprit 的**再确认**（27 基因/12 病）；「新候选」为**图谱提名**（21 基因/15 病），需功能/遗传学独立验证，尤其**肺动脉高压-周细胞**与**房室发育不良-毛细血管**两条 [r1]
- **供体与设计偏置**：3 名供体（含 1 例轻度肺气肿吸烟者），且**无感染样本**；结论为**稳态肺的受体定位**，不等于感染后表达重塑 [r1]

## References

- [r1] Travaglini, K. J., Nabhan, A. N., Penland, L., Sinha, R., Gillich, A., Sit, R. V., ... & Krasnow, M. A. (2020). A molecular cell atlas of the human lung from single-cell RNA sequencing. Nature, 587(7835), 619-625. | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- 上游 context：[[human_lung_cell_atlas_travaglini2020]]；同族 feature：[[human_lung_types_mouse_evolution_divergence]]。
- 与跨物种页的关系：`ACE2`/`DPP4` 的 AT2 定位在人与小鼠**一致**；`SERPINA1`/`HHIP` 的 AT2 定位则属人类特异（见同族 feature 的 Type 3 表达 switch）。