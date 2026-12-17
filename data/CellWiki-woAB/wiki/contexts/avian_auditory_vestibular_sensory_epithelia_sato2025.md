---
id: avian_auditory_vestibular_sensory_epithelia_sato2025
type: context
title: Avian (Chicken) Basilar Papilla & Utricle Sensory Epithelia Atlas (Sato 2025; Smart-seq2, sisomicin ablation, HCR validation)
species: Gallus gallus
tissue: Inner ear sensory epithelium
uberon_id: null
aliases: [chicken basilar papilla + utricle, avian auditory vs vestibular epithelia, Sato2025 avian inner ear, BP + Utricle 512-cell working set]
conditions: [normal, sisomicin_ablation_96h, sisomicin_ablation_3wk, regenerative_turnover]
---

# Avian (Chicken) Basilar Papilla & Utricle Sensory Epithelia Atlas (Sato 2025)

> 鸡（*Gallus gallus*）内耳**两套感觉上皮**的跨器官比较先验池：**基底乳头 basilar papilla（BP，听觉）**与**椭圆囊 utricle（U，前庭，含 striola 与 extrastriola）**。两器官取自已发表的 **Smart-seq2 板式全长 scRNA-seq**（96 孔 FACS 单细胞；STAR/RSEM 定量，*Gallus gallus* v6.0；Seurat `SCTransform` → PCA → t-SNE），并重切为**共同的 512 细胞 working set** 以做跨器官比较。验证层为 [[hcr_in_situ_hybridization]] 原位、免疫染色（`MYO7A`/`SOX2`/`VIM`/F-actin/DAPI）与**经外半规管给药的新霉素类（sisomicin）氨基糖苷消融**[r1]。
>
> 本页只写**空间分区、先验细胞池与群体 Delta**；各细胞类型的 marker 门控以其 `cell_identity` 页为唯一真相源。

## Spatial Compartments

- **Basilar papilla —— 听觉感觉上皮**（哺乳动物 organ of Corti 的鸟类同源器官）：**高/短**毛细胞（对应哺乳类 IHC/OHC），无柱细胞与 Deiters 细胞式的双层刚性结构[r1]
  - 毛细胞：[[bp_hair_cell_mature]]（BP.S1/BP.S2）[r1]
  - 支持细胞：[[basilar_papilla_supporting_cell]]（BP.S3/BP.S4）[r1]
  - 与其相关的听觉特异程序：[[auditory_sialyltransferase_hair_cell_signature]]；**成熟 BP 毛细胞无纤毛/动纤毛转录程序**[r1]
- **Utricle —— 前庭椭圆囊**（耳石器官，含两个相邻亚域）[r1]
  - **Striola（纹状区，中央）**：含 **type I** 与 **type II** 两种毛细胞 → [[utricle_hair_cell_type1_striolar]], [[utricle_hair_cell_type2_striolar]]；伴 striolar 支持细胞 [[utricle_supporting_cell]]（U.S2）[r1]
  - **Extrastriola（纹周区，外围）**：**仅 type II** → [[utricle_hair_cell_type2_extrastriolar]]；伴 U.S1 一般支持细胞 [[utricle_supporting_cell]][r1]
  - 与其相关的**前庭动纤毛维持程序**：[[vestibular_kinocilium_hair_cell_program]]（utricle 毛细胞专属，成熟 BP 中 HCR 阴性）[r1]
- **Apical–basal / 支持细胞层**：BP 与 utricle 支持细胞共享**毛细胞/支持细胞共同祖细胞谱系（common HC/SC progenitor）**，是鸟类的再生储备池（细胞周期再入或转分化）[r1]
- **HCR 原位定位**：`TRIM2` / `CA2` / `ST3GAL1` / `MYO1H` 呈 BP 选择性；`CALB2` / `SYN3` / `RASD2` / `CRABP1` / `NREP` / `VIM` 呈 utricle 专属；`MYO1H` 在 utricle 仅于 striolar type II 有低而特异的信号[r1]

## Cell Roster

### normal（稳态，512 细胞 working set）

- **Pan-hair-cell 核心（两器官共有）**：[[avian_sensory_hair_cell]]（`TMEM255B+` `B3GNTL+`；`MYO7A+` 免疫染色）——跨亚型通用身份模块见 [[pan_hair_cell_core_tmem255b]]；子类与状态见其下四个毛细胞页[r1]
- **BP 毛细胞**：[[bp_hair_cell_mature]]（cluster 5；BP.S1/BP.S2；348 genes enriched vs utricle HC）[r1]
- **Utricle 毛细胞**：[[utricle_hair_cell_type1_striolar]]（U.S8）、[[utricle_hair_cell_type2_striolar]]（U.S7）、[[utricle_hair_cell_type2_extrastriolar]]（U.S5）[r1]
- **BP 支持细胞**：[[basilar_papilla_supporting_cell]]（clusters 2/4/7；BP.S3/BP.S4；186 genes enriched vs utricle SC）[r1]
- **Utricle 支持细胞**：[[utricle_supporting_cell]]（cluster 3；U.S1 一般 / U.S2 striolar / U.S3 分化中）[r1]

### sisomicin_ablation_96h（消融后 96 小时；ABR 尚未恢复，恢复约需 5 周）

- **Emergent（再生中间态）**：[[nascent_regenerated_hair_cell_type2_like]]（BP.96hPST，cluster 7）——与 utricle 分化中支持/毛细胞状态共聚，**最接近 extrastriolar type II**；共有的再生汇聚程序见 [[regenerative_nascent_hair_cell_convergence]]；HCR 在 7 d PST 验证到 `NREP`/`CALB2`/`SYN3`/`CRABP1` 复现[r1]
- **Depleted**：成熟 [[bp_hair_cell_mature]] 表型消失（2 d PST 时 `TMEM255B+` 毛细胞全失；3 wk 重现）[r1]
- **早期祖细胞**：一部分新生细胞仍与 BP 支持细胞共聚，提示早期前体保留支持细胞转录特征[r1]

### sisomicin_ablation_3wk（消融后 3 周；前庭）

- **Extrastriola**：`TMEM255B+`/`CALB2+` 毛细胞重现，且 `CABP1+` —— 与 [[utricle_hair_cell_type2_extrastriolar]] 正常分布相符[r1]
- **Striola（系统性偏倚）**：`TMC2`/`OCM` 阳性（**位置特异身份正确获得**），但 `KCNQ5`/`SYT12` 缺席（**type I 分化失败**）；所有 striolar 毛细胞 `SOX2` 阳性（n = 4，p < 0.0001）→ 未见任何 SOX2 阴性/type I 细胞；`MYO1H` 表达域**扩大**，与 striolar-type-II 偏移一致[r1]
- **总评**：位置依赖的身份可复原，**细胞类型多样化不能**——再生前庭毛细胞全部为 type II 表型，与 BrdU/³H-thymidine 更新数据一致；type II→type I 转换仅为长期（20–60 d）假说，作者明确标为未经证实[r1]

### regenerative_turnover（前庭自然更新，未消融）

- **[[nascent_regenerated_hair_cell_type2_like]]（U.S6 分化中）**：与 BP.96hPST 落于**同一簇**，并伴随少数成熟 striolar type II 细胞；簇内两器官间 DE 基因极少（utricle 型 `VIM` vs BP 型 `NR2F2`/`GATA3`/`S100A1`）[r1]

### 群体比例 Delta

- **跨器官定向富集规模**：BP 毛细胞 vs utricle 毛细胞 = **348 genes**；utricle 毛细胞 vs BP 毛细胞 = **163 genes**。BP 支持细胞 vs utricle 支持细胞 = **186 genes**；反向仅 **55 genes**（BP 支持细胞转录上更均一、内部变异更小；utricle 支持细胞 striolar/general 异质性更高）[r1]
- **GO 富集方向**：BP 毛细胞**唯一**富集 GO = `sialyltransferase activity`；utricle 毛细胞 10 个独占 GO 全部为微管/纤毛/细胞突起装配与组织[r1]
- **再生中间态与成熟 BP 的重叠**：与成熟 BP 毛细胞仅共享 **26 genes**；与 utricle HC 富集集重叠 **35 genes**[r1]

## Annotation Pitfalls

- **跨器官共聚类 ≠ 同源细胞类型**：簇 5 同时含坏死再生中的 BP 毛细胞、utricle 分化中细胞与少数成熟 striolar type II；`SCTransform` 后的 t-SNE 邻接是**程序相似性**而非谱系等同，禁止据此把新生毛细胞直接判为成熟 type II[r1]。
- **`SOX2` 是鸟类内耳的阴性判据**：type I 毛细胞 = `SOX2` 阴性、type II = `SOX2` 阳性；但**支持细胞同为 `SOX2` 阳性**，故 `SOX2+` 单独不能区分「type II 毛细胞」与「支持细胞」，须联合 `TMEM255B`/`MYO7A` 门控[r1]。
- **`MYO1H` 的双重身份**：BP 毛细胞中高表达（HCR 验证为 BP 选择性），utricle 中仅 striolar type II 有低水平特异信号；因此 `MYO1H+` 不等于「BP 毛细胞」，位置语境必须先确定[r1]。
- **scRNA-seq 与 HCR 的方向不一致（`NREP`）**：scRNA-seq 显示两区相等，HCR 显示 extrastriolar 偏倚——已登记至工作区 `contradictions.md`，两说并存[r1]。
- **阴性主张的边界**：BP 毛细胞对 `CALB2`/`SYN3`/`RASD2`/`CRABP1`/`NREP`/`VIM` 的「阴性」由 **HCR 原位**支持，而非仅 scRNA dropout；判读时以 HCR 为准[r1]。
- **消融给药路径**：sisomicin 经**外半规管**注入，药物沿内淋巴扩散，BP 与 utricle 的损伤剂量/时序不完全对等；3 wk 时点 BP 听力仍未恢复，故 **BP 的 3 wk 转录状态不能直接对比 utricle 3 wk 的「已再生」状态**[r1]。
- **无 scRNA-seq 的内耳亚器官**：**cristae（半规管壶腹）、saccule、lagena 均未测序**——「前庭ground state」的普适性目前仅由 utricle 单器官支撑[r1]。
- **支持细胞比较深度不足**：细胞数少、判别基因少，186 vs 55 的富集规模差异部分可能源于抽样深度；作者自陈为限制[r1]。
- **禽类遗传工具缺失**：候选 marker 无功能扰动的体内验证（无敲低/过表达），本库所有机制性解读（如 sialylation → 盖膜 tectorial membrane 相互作用）均为**相关性推断**[r1]。

## References

- [r1] Sato, M. P., et al. (2025). Transcriptomic comparison of avian auditory and vestibular sensory epithelia. iScience. 10.1016/j.isci.2025.113780 | year: 2025 | if: 4.6 | weight: 4.1

## Notes

- **建页锚点**：本页是 Sato 2025 全部禽类内耳 `cell_identity` 页的**父级上下文**；各页 `parent` 指向 [[epithelial_cell]] 或 [[avian_sensory_hair_cell]]，**不指向本 context 页**。
- **与既有小鼠耳的边界**：目录内 `otic_*` / [[otocyst_cell]] 全部属于 [[mouse_e10_5_otocyst_development]]（**小鼠 E10.5 胚胎耳泡发育窗口**，prosensory → 毛细胞谱系交界）；本页为**鸡成体/再生感觉上皮**，物种、器官层级与状态轴均不同，故新建禽类身份页而非复用。
- **方法学层级**：板式 Smart-seq2（[[smart_seq2_full_length_scrnaseq]]）→ Seurat `SCTransform` → 合并 512 细胞 → PCA → t-SNE → CellTrails 状态推断（utricle：U.S5/U.S7/U.S8 毛细胞；U.S1/U.S2/U.S3 支持细胞）→ 差异表达与 GO → [[hcr_in_situ_hybridization]] 原位 + 免疫染色验证 → sisomicin 消融 96 h / 3 wk 两臂。
- **相关特征页**：[[pan_hair_cell_core_tmem255b]], [[vestibular_kinocilium_hair_cell_program]], [[auditory_sialyltransferase_hair_cell_signature]], [[regenerative_nascent_hair_cell_convergence]]。
- **待补**：cristae/saccule/lagena 的 scRNA-seq；禽类遗传扰动；长期（20–60 d）type II→type I 转换谱系示踪。