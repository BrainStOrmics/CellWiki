---
id: human_embryonic_limb_atlas_pcw5_pcw9
type: context
title: Human Embryonic Limb Cell Atlas (PCW5–PCW9)
species: Homo sapiens
tissue: Limb
uberon_id: UBERON:0002101
aliases: [human embryonic limb atlas, Zhang 2024 limb atlas, PCW5-PCW9 limb, human limb developmental atlas, embryonic limb cell atlas]
conditions: [embryonic_limb, PCW5, PCW6, PCW7, PCW8, PCW9, limb_outgrowth, myogenesis, chondrogenesis, autopod_patterning]
---

# Human Embryonic Limb Cell Atlas (PCW5–PCW9)

> **PCW5–PCW9 人类胚胎肢体的单细胞 + 空间多组学图谱**：**125,955 个 scRNA-seq 细胞归于 67 个簇**（10x Genomics 3′ v2），配对 **PCW5–PCW8 的 10x Visium**（cell2location 去卷积）与 **PCW8 整条后肢的矢状重建**（三张连续切片经 [[visium_stitcher_multisection_spatial_assembly]] 拼接）[r1]。跨物种轴由 **13 例新建 C57BL/6J 小鼠肢体样本**（E12.5/E13.5/E16.5）+ **18 个已发表数据集**经 **MultiMAP**（同源基因 + 非同源基因并用）整合；三维验证用组织透明化 + **light-sheet 荧光显微**（PCW5/PCW6）[r1]。全图谱的主导轴是**时相漂移**：PCW5–PCW6 由**祖细胞态**（间充质 hub、早期成肌细胞、凝聚祖细胞）主导，**分化态**（软骨细胞、肌腱细胞、成骨细胞、成熟肌细胞）自 **PCW7** 起才涌现[r1]。

## Spatial Compartments

- **肢–躯干连接（limb–torso junction）**：近端间充质 `MEIS2+ WT1+`，即 [[limb_mesenchyme_proximal_meis2_wt1]]；其紧邻远端为 `MEIS2+ WT1−` 的 [[limb_mesenchyme_mes1_meis2_wt1_neg]][r1]。
- **Zeugopod（中段）**：`CITED1+` 且 **HOXA11 活性**的 [[limb_mesenchyme_mes2_mes3_cited1_hoxa11_zeugopod]] 携带中段位置身份；interzone 细胞在此段（膝/肘）富集[r1]。
- **Autopod（远端足板）三个空间域**（转录差异微妙但空间可分）：
  - **远端外周**：[[limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b]]（`LHX2+ MSX1+ SP9+`，含 `TFAP2B`）[r1]
  - **RDH10+ 远端域**：[[limb_mesenchyme_distal_rdh10_interdigital_death]]（视网膜醛合成，供指间细胞死亡）[r1]
  - **过渡域（紧邻近端于远端间充质、邻接 autopod 软骨祖细胞）**：[[limb_mesenchyme_transitional_irx1_msx1_digit_boundary]]（`IRX1+ MSX1+`）[r1]
- **指间空间（IDS）vs 指**：PCW6.2 足板冠状切片上，IDS 为细胞死亡域、指为存活域 —— 见 [[limb_ids_vs_digit_cell_death_survival_module]][r1]。
- **软骨–骨轴（mid-diaphysis 定位）**：[[limb_chondrocyte_progenitor_sox9_col2a1_hi]]（`IHH+` 前肥大软骨细胞位于**胫骨与跖骨中段骨干**）→ [[limb_chondrocyte_hypertrophic_col10a1_mmp13]]（胫骨中段骨干，n=14）→ [[limb_osteoblast_runx2_satb2_bone_collar]]（胫骨/股骨**中段骨干骨领**）；perichondrial 细胞沿胫骨/股骨**全长**分布[r1]。
- **关节面**：[[limb_interzone_gdf5_foxp2_erg]]（`SOX5/6/9` 失活的关节形成域）与 [[limb_articular_chondrocyte_prg4_lubricin]]（`PRG4+`，映射到**关节表面**）[r1]。
- **肌腱 / 肌腱周围**：[[limb_tendon_tenocyte_scx_tnmd]] 的 tenocyte 映射到**腘绳肌、股四头肌与髌腱**；perimysium 环绕肌肉；enthesis 为 `SCX+ SOX9+`[r1]。
- **真皮 / 神经 / 平滑肌微环境**：[[limb_fibroblast_dermal_f10_hoxc5_neural_foxs1]] —— 真皮成纤维细胞与**基底细胞 + periderm** 共定位；`FOXS1+` 神经成纤维细胞围绕**坐骨与胫神经**、与髓鞘基因阳性胶质细胞共定位[r1]。
- **AER（顶端外胚层嵴）**：唯一一个 **AER-like 上皮簇** [[limb_aer_like_sp8_wnt6_fgf8]]（`SP8+ WNT6+`，仅 **9 个 `FGF8+` 细胞**，限于 PCW5–PCW6，RNA-ISH 验证）[r1]。
- **微环境定义**：以 **NMF environment** 定义，细胞类型在**占比 > 0.2** 处指派[r1]。

## Cell Roster

### PCW5–PCW9（67 clusters，全时相合并）
- **LPM-derived mesenchyme / skeleton / stroma（34 簇）**：
  - **Mesenchymal hub（PCW5–PCW6 主导）**：[[limb_mesenchyme_proximal_meis2_wt1]]、[[limb_mesenchyme_mes1_meis2_wt1_neg]]、`ISL1+Mes`（`ISL1+ MEIS2+ WT1−`，限于后肢**后侧**；尚无独立页）、[[limb_mesenchyme_mes2_mes3_cited1_hoxa11_zeugopod]]、[[limb_mesenchyme_mes4_transitional_lhx2_irx1_neg]] —— 六态总体见 [[limb_mesenchymal_six_state_pcw5_6_temporal_hub]][r1]
  - **Autopod mesenchyme**：[[limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b]]、[[limb_mesenchyme_distal_rdh10_interdigital_death]]、[[limb_mesenchyme_transitional_irx1_msx1_digit_boundary]]（三者均**增殖性**）[r1]
  - **Chondrocyte–osteoblast lineage**：[[limb_chondrocyte_progenitor_sox9_col2a1_hi]]、[[limb_chondrocyte_hypertrophic_col10a1_mmp13]]、[[limb_osteoblast_runx2_satb2_bone_collar]][r1]
  - **Joint**：[[limb_interzone_gdf5_foxp2_erg]]、[[limb_articular_chondrocyte_prg4_lubricin]][r1]
  - **Tendon / perimysium / enthesis**：[[limb_tendon_tenocyte_scx_tnmd]][r1]
  - **Fibroblast / neural fibroblast / smooth muscle**：[[limb_fibroblast_dermal_f10_hoxc5_neural_foxs1]]（含 `ADH+Fibro` / `InterMusFibro`）[r1]
- **Skeletal muscle lineage（8 簇，somite-derived）**：[[limb_myogenesis_two_wave_skeletal_muscle]]（`PAX3+` SkMP → `MyoB1`/`MyoC1` 胚胎波 vs `PAX3+PAX7+` → `MyoB2`/`MyoC2` 胎儿波）与 [[limb_pax7_progenitor_msc_repressor_maintenance]]（`MyoDlow PAX7+` 池）[r1]
- **Haematopoietic（14 簇）**：巨噬/红系/髓系区室 —— 本页不设页，仅记**占比池**；胎儿肝造血来源由 MultiMAP 小鼠整合确认[r1]
- **Endothelial（3 簇）**：肢体血管网；占比池，无独立页[r1]
- **Neural crest-derived（5 簇）**：Schwann/胶质与**神经成纤维细胞**（后者见 [[limb_fibroblast_dermal_f10_hoxc5_neural_foxs1]]）[r1]
- **Epithelial（3 簇）**：含 [[limb_aer_like_sp8_wnt6_fgf8]]；其余为表皮/periderm 相关池[r1]
- **Neurons**：**仅 n = 28 个细胞**（外周神经支配）—— 极低回收，禁止用于任何频数论证[r1]

### Delta（时间轴上的群体变化）
- **PCW5–PCW6（祖细胞主导）**：六态间充质 hub 合计占 **PCW5.1 的 85%**、**PCW5.4 的 65%**，**至 PCW8 近乎消失**[r1]（见 [[limb_mesenchymal_six_state_pcw5_6_temporal_hub]]）
- **PCW7 起（分化涌现）**：软骨细胞、肌腱细胞、成骨细胞与成熟肌细胞出现；`SCXhi TNMDlow` 肌腱祖（PCW5）→ `TNMDhi` tenocyte（**PCW7+**）[r1]
- **AER-like 簇时相受限**：`FGF8+` 细胞**仅**见于 PCW5–PCW6（全图仅 9 个）[r1]
- **HOX 波次**：PCW5.6 的 `HOXA`/`HOXD` 格局对应**小鼠第二 Hox 波** —— HoxA 呈**不对称丢失**、HoxD 保持后侧限制、group 13 限于 autopod；`HOXA11-AS` 反义翻转见 [[limb_hoxa11_as_antisense_flip_distal_autopod]][r1]

### Mouse（E12.5 / E13.5 / E16.5，13 新建 + 18 published，MultiMAP 整合）
- **高度保守**：细胞组成、骨骼肌与 LPM 轨迹；近端 `MEIS2` vs 远端 `LHX2` 偏置；肢身份偏置（`TBX5` 前肢；`TBX4`/`PITX1`/`ISL1` 后肢）[r1]
- **差异（多为定量/技术性）**：小鼠 `PAX3+` 肌源祖**更多**；小鼠富集 `early DistMes` 与 `early ProxMes`；小鼠近端间充质**无 Wt1**（解剖时已剔除躯干）；小鼠上皮与免疫占比更高（可能为更快的成熟）；人 `PAX3+PAX7+` 肌源祖**更多**[r1]

## Annotation Pitfalls

- **无最早时相样本**：图谱自 **PCW5** 起，**不含更早的肢芽起始阶段** → 不得据此推断 PCW4 或之前的细胞状态，也不得把"最早的 hub 态"读作"肢芽最原始态"[r1]
- **3′ 端建库偏置**：10x 3′ v2 无法分辨异构体，短读长下的 `FGF8`/`WNT5A` 等低丰度配体零膨胀；核内 marker 判断同理见 [[scrna_10x_3p]] 与 [[snrna_seq]][r1]
- **scRNA-seq 与 Visium 的细胞类型覆盖不匹配**：部分簇在空间数据中无对应信号，**反之亦然** —— 禁止用"Visium 未见"判某簇不存在[r1]
- **Visium 空间分辨率低**：10 µm 切片、无单细胞分辨率，全部细胞类型归属须经 **cell2location 去卷积**；"同像素双阳性"是**像素级概率**而非单个细胞共表达（见 [[limb_fgf8_fgf10_fgfr2_proximal_mesenchyme_loop]]、[[limb_jag1_notch1_distal_posterior_mesenchyme_shh]]）[r1]
- **PCW 由 CRL 估算**：`PCW(days) = 0.9022 × CRL(mm) + 27.372` —— 为**回归估计**而非精确发育时钟，跨样本的 PCW 相同时序比较应留出误差[r1]
- **`WT1` 的人–鼠不对称是取材差异而非生物学差异**：小鼠近端间充质 `Wt1` 缺失源于**解剖时剔除躯干**，不得读作"小鼠无 WT1+ 近端间充质"[r1]
- **AER 的细胞学稀缺**：人类 `FGF8` 信号仅 9 个细胞 —— 这是**细胞池规模**的观察，不得读成"AER 功能缺失"，也禁止用 9 个细胞做任何比例的统计推断[r1]
- **极低回收群**：neurons（n = 28）不可用于频数/比例论证[r1]
- **簇名为单篇体系**：`Mes1–Mes4`、`MyoB1/MyoC1`、`early DistMes` 等一律按本体系限定名引用；不要与小鼠或成体图谱同名簇直接等同[r1]

## References

- [r1] Zhang, B., He, P., Lawrence, J. E. G., Wang, S., Tuck, E., Williams, B. A., Roberts, K., Kleshchevnikov, A., Polanski, K., Li, T., ... & Teichmann, S. A. (2024). A human embryonic limb cell atlas resolved in space and time. Nature, 635(8039), 668-678. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- **规模**: 125,955 scRNA-seq 细胞 / **67 簇**（10x 3′ v2, PCW5–PCW9）；34 LPM-间充质/骨架/基质、8 骨骼肌、14 造血、3 内皮、5 神经嵴、3 上皮（含 1 AER-like）、neurons n=28[r1]
- **QC / 处理**: 每细胞 ≥200 基因、基因在 ≥5 细胞中检出、线粒体 ≤10%、**Scrublet** 去双细胞（人 1,450 / 鼠 958）、**bbknn** 批次校正、Leiden 聚类[r1]
- **空间**: Visium 10 µm 冷冻切片，通透 **18 min（PCW6）/ 24 min（更老样本）**，Space Ranger **v1.1.0**；去卷积 **cell2location**；PCW8 整条后肢由 **3 张连续切片**经 [[visium_stitcher_multisection_spatial_assembly]] 重建[r1]
- **轨迹与调控**: **PAGA + diffusion maps + force-directed graphs**；调控程序 **SCENIC**；细胞通讯 **CellPhoneDB v2.1.4**[r1]
- **三维验证**: 组织透明化 + light-sheet 荧光显微（PCW5/PCW6）；另用 **RNA-ISH** 验证 AER `FGF8`、enthesis、perichondrium[r1]
- **跨模态/交叉引用**: 空间装配 [[visium_stitcher_multisection_spatial_assembly]]；信号环路 [[limb_fgf8_fgf10_fgfr2_proximal_mesenchyme_loop]]、[[limb_wnt5a_fzd10_fzd4_proximodistal_polarity]]、[[limb_jag1_notch1_distal_posterior_mesenchyme_shh]]；前后轴/指间 [[limb_ids_vs_digit_cell_death_survival_module]]；HOX [[limb_hoxa11_as_antisense_flip_distal_autopod]][r1]
- **PITX1 的修订**: `PITX1` 在**前肢与后肢**肌肉中**均**表达（含 PCW5 的 `PAX3+` 细胞，IF + RT–qPCR 验证）—— 修订了"`PITX1` 仅限后肢"的简单模型[r1]
- **`MSC`（musculin/MyoR）功能验证**: 在 FACS 分选的 `CD31− CD45− CD184+` 人原代胚胎肢体成肌细胞中 siRNA 敲低 `MSC` → `MYOG`、`MYH2/3/4`、`TNNT1` 上调（RT–qPCR），确立 `MSC` 作为**维持肢体肌祖身份**的刹车[r1]
- **PAGA/RNA velocity 的未决**: 单样本的软骨祖细胞究竟"先进入 resting"还是"直接进入增殖"仍未定[r1]
- **Conflict status**: 本批为单篇文献入库，与既有页面 `[rN]` **无 marker 极性/富集方向冲突**，未在 `contradictions.md` 登记新条目；但对既有知识的**修订**须并记：`PITX1` 的"后肢限定"模型被本页 `[r1]` 修正，`FGF8` 在**近端间充质**的表达此前仅见于有尾类（urodeles）[r1]
- **书目记录分歧**: 本条目按 manifest 归档为 Zhang 2024；论文的对应作者行为 Hongbo Zhang 与 Sarah A. Teichmann[r1]