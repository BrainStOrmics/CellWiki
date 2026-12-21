---
id: human_cirrhotic_liver_cd45_npc_ramachandran2019
type: context
title: Human Cirrhotic vs Healthy Liver CD45+ / CD45− NPC Atlas (Ramachandran 2019; 66,135 cells, 10 livers, 10x 3' v2)
species: Homo sapiens
tissue: Liver
uberon_id: UBERON:0002107
aliases: [Ramachandran 2019 liver cirrhosis atlas, Human cirrhotic liver cell atlas, Fibrotic niche atlas, livercellatlas.mvm.ed.ac.uk]
conditions: [normal, cirrhosis, nafld_deconvolution, mouse_ccl4_comparator]
---

# Human Cirrhotic vs Healthy Liver CD45+ / CD45− NPC Atlas (Ramachandran 2019)

> 人类**肝硬化 vs 健康肝**的配对单细胞先验池：**10 例肝（5 健康 + 5 肝硬化）**，**CD45⁺ 白细胞**与 **CD45⁻ 非实质细胞（NPC）**双分选，**66,135 个肝驻留细胞**跨 **21 簇 / 10 谱系**（`10x Genomics Chromium 3′ v2`；>100,000 个细胞测序后过滤）[r1]。其核心产出是**纤维化生态位**的三元瘢痕核心（SAMΦ + SAEndo + SAMes）与三条可药靶内瘢痕轴。附**平行 PBMC 参考臂**（CD45⁺CD66b⁻）与**小鼠 CCl4 比较臂**（末次注射后 24 h）[r1]。

## Spatial Compartments

- **Fibrotic septae / collagen-positive scar（纤维化间隔，胶原阳性）**: 生态位本体 —— [[samphi_scar_associated_macrophage_trem2_cd9]]（TREM2⁺ 原位信号限于此）、[[saendo1_profibrogenic_plvap_vwa1_scar]]、[[saendo2_immunomodulatory_ackr1_scar]]、[[sames_scar_associated_mesenchymal_pdgfra]]（纤维状胶原的唯一来源）；见 [[fibrotic_niche_three_cell_scar_core]] [r1]
- **Parenchymal nodule（再生实质结节）**: SAMΦ **不在**此区（`TREM2` smFISH + `MNDA` IF + 胶原的三色判读）[r1]
- **Sinusoid（肝窦）/ space of Disse**: [[lssec_clec4g_lyve1]] 样稳态内皮（本图谱中为 **CD34⁻ CLEC4M⁺**，纤维化肝中减少）；[[kupffer_cell_cd163_vsig4]]（KC，metagene C，拓扑不同于 SAMΦ）[r1]
- **Portal / periportal zone**: SAMesB（`OSR1`⁺ 亚簇，携带门管区成纤维细胞标志）——健康肝中为 periportal，疾病中转为 scar-associated [r1]
- **Vascular / large vessel**: 血管平滑肌 [[smooth_muscle_cell]] 对应簇 Mes(1)（`MYH11`⁺）[r1]

## Cell Roster

### normal
- **Myeloid — Kupffer cells**: [[kupffer_cell_cd163_vsig4]]（MP(6)/MP(7) → KC(1)/KC(2)；KC(1) `TIMD4`⁺、KC(2) `TIMD4`⁻）[r1]
- **Myeloid — other**: [[monocyte]]（TMo，metagene D/E）、cDC1（metagene F）与 cDC2 [r1]
- **Mesenchymal**: [[hepatic_stellate_cell]]、[[hsc_rgs5_homeostatic_scar_excluded]]（Mes(2)，`RGS5`⁺；**纤维化生态位内缺如**）、[[smooth_muscle_cell]]（Mes(1)，`MYH11`⁺）、mesothelial（Mes(4)）[r1]
- **Endothelial**: [[lssec_clec4g_lyve1]]（Endo(1)，`CLEC4M`⁺ `CD34`⁻；健康为主，纤维化肝中减少）[r1]
- **Epithelial**: [[hepatocyte]]；[[cholangiocyte_epcam_krt19_high]][r1]

### cirrhosis
- **Expanded / scar-restricted**: [[samphi_scar_associated_macrophage_trem2_cd9]]（MP(4)/MP(5) → SAMΦ(1)/SAMΦ(2)；cycling SAMΦ 亚群亦扩张）、[[saendo1_profibrogenic_plvap_vwa1_scar]]（Endo(6)）、[[saendo2_immunomodulatory_ackr1_scar]]（Endo(7)）、[[sames_scar_associated_mesenchymal_pdgfra]]（Mes(3)）[r1]
- **Selectively depleted**: [[kupffer_cell_timd4_marco_fibrosis_loss]]（KC(2)，`MARCO`⁺ `TIMD4`⁻）——**`TIMD4`⁺ KC 数目与健康肝相等**，丢失限于 KC(2) [r1]
- **Reduced**: [[lssec_clec4g_lyve1]] 样 CD34⁻ CLEC4M⁺ 稳态内皮减少（**真实丢失 vs 解离偏置不可分**）[r1]
- **Absent from the niche**: [[hsc_rgs5_homeostatic_scar_excluded]]（`RGS5`⁺ 稳态 HSC，纤维化生态位内缺如）[r1]

### nafld_deconvolution (whole-liver microarray, 非单细胞臂)
- **Proportion shift only**: 全肝芯片去卷积示 [[samphi_scar_associated_macrophage_trem2_cd9]] 在 **NASH** 中扩张，随 **NAS 与纤维化评分**升高（两个独立 NAFLD 队列），与其它人口学变量无关 [r1]
- **不可分辨**: 芯片无法区分 [[kupffer_cell_cd163_vsig4]] 的 KC(1)/KC(2)，亦无法给出 SAEndo/SAMes 亚型级变化 [r1]

### mouse_ccl4_comparator (比较臂，非本 context 主体)
- **Conserved**: 小鼠 CCl4 纤维化（末次注射后 24 h）MP 经 **CCA 聚合**与人类 MP 对齐；`mSAMΦ`（mMP(2)，`Cd9`⁺`Trem2`⁺`Spp1`⁺`Lgals3`⁺）与 `hSAMΦ` 共聚，见 [[sc_aggregation_cross_species_human_mouse_liver]] [r1]

## Annotation Pitfalls

- **血液污染簇的过滤（CXCR4 驻留判据）**：肝驻留细胞的 `CXCR4` 高于同源 PBMC；据此**显式剔除簇 1 与 13**（血液来源簇）。只用组织样本而不设血液参考臂时，这两簇会被误当肝驻留群体 [r1]
- **分选偏置（CD45⁺ / CD45⁻ 双分选）**：非免疫 NPC 只能经 CD45⁻ 分选回收，故「比例」是**分选后**的组成，不等于组织占比 [r1]
- **解离偏置（<3 h 至液滴包裹）**：全流程设计为**患者到液滴包裹 <3 h**、取**非缺血肝的楔形活检**（在血管阻断前取材）以抑制解离应激；但即便有此控制，**脆弱大细胞（LSEC、hepatocyte）仍被低估**，且「纤维化肝中 LSEC 减少」无法区分真实丢失与回收率差异 [r1]
- **KC 是亚群分层的，不是单一体**：`CD163`⁺ 同时标记 KC(1)、KC(2) 与 SAMΦ；只凭 `CD163` 会把瘢痕巨噬细胞读成 KC。必须用 `TIMD4`（KC(1)⁺ / KC(2)⁻ / SAMΦ⁻）+ `TREM2`/`CD9`（SAMΦ⁺）[r1]
- **生态位共定位 ≠ 定量距离**：`TREM2` smFISH + 多重 IF（酪胺 Cy3/Cy5/Fluorescein）+ `CLEC4M` IHC 在**独立切片**上给出区域归属；**无空间转录组**，不能给细胞间距离或共捕获统计 [r1]
- **NAFLD 臂是去卷积，不是单细胞**：不要与单细胞层的亚群结论并列比较；它只支持「SAMΦ 丰度随纤维化评分升高」这一比例层陈述 [r1]
- **跨疾病的病因异质性**：肝硬化臂含病毒性、酒精性等混合病因，**未做病因分层**；组间比较（每臂 n=5 肝）未校正协变量 [r1]
- **与 [[aizarani2019_human_liver_atlas]] 的差异**：对方为 mCEL-Seq2 plate-based、非患病且**无纤维化臂**；两图谱的簇比例**不可直接互比**（平台深度、分选策略、细胞数均不同）[r1]

## References

- [r1] Ramachandran, P., Dobie, R., Wilson-Kanamori, J. R., Dora, E. F., Henderson, B. E. P., Luu, N. T., Portman, J. R., Matchett, K. P., Brice, M., Marwick, J. A., Taylor, R. S., Efremova, M., Vento-Tormo, R., Carragher, N. O., Kendall, T. J., Fallowfield, J. A., Harrison, E. M., Mole, D. J., Wigmore, S. J., Newsome, P. N., Weston, C. J., Iredale, J. P., Tacke, F., Pollard, J. W., Ponting, C. P., Marioni, J. C., Teichmann, S. A., & Henderson, N. C. (2019). Resolving the fibrotic niche of human liver cirrhosis at single-cell level. Nature, 575(7783), 512-518. | year: 2019 | if: 50.5 | weight: 47

## Notes

- **数据规模**：>100,000 细胞测序 → **66,135** 个肝驻留细胞（**21 簇 / 10 谱系**）；10 例肝（5 健康 + 5 肝硬化）+ 平行 PBMC 参考 + 小鼠 CCl4 比较臂。
- **归一化/聚类**：`10x Genomics Chromium 3′ v2`；详见 [[scrna_10x_3p_liver_cd45_sort_ramachandran2019]]（消化、分选、固定/成像、RNAscope、流式黏附等全套参数）。
- **交互访问**：`livercellatlas.mvm.ed.ac.uk`（开放基因浏览器）。
- **生态位与轴页**：[[fibrotic_niche_three_cell_scar_core]]、[[fibrotic_neck_tnfsf12_pdgfb_samphi_to_sames_axis]]、[[fibrotic_neck_saendo_jag_notch3_axis_dbz]]、[[kupffer_timd4_marco_selective_fibrotic_loss]]、[[samphi_profibrogenic_metagene_module1]]。
- **跨疾病定位**：与非患病肝 [[aizarani2019_human_liver_atlas]]、肝癌 [[liver_cancer_time_timelaser_xue2022]] 构成「非患病 → 肝硬化 → 肿瘤」三段对照（本页居中）。
- **跨物种**：[[sc_aggregation_cross_species_human_mouse_liver]]。
- **冲突状态**：本批为单篇文献入库，与既有页面无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目；`CD34` 判别方向（本页 LSEC = CD34⁻ vs 既有 [[mavec_cd34_aqp1]] = CD34⁺）**属不同细胞类型的分工**而非矛盾。