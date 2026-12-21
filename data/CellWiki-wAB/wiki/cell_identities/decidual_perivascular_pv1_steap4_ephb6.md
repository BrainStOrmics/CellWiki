---
id: decidual_perivascular_pv1_steap4_ephb6
type: cell_identity
granularity: cell_state
title: PV1-STEAP4 Perivascular Cell — STEAP4-hi EPHB6-hi LZTS1-hi Spiral-Artery Perivascular State
aliases: [PV1-STEAP4, PV1 STEAP4, Decidual perivascular cell PV1-STEAP4, Perivascular 1 STEAP4 (Arutyunyan 2023)]
cl_id: CL:0000192
parent: smooth_muscle_cell
confused_with: [decidual_perivascular_pv1_aoc3, pericyte, smooth_muscle_cell]
core_signature:
  rna:
    pos: [STEAP4, EPHB6, LZTS1, MYH11, ACTA2]
    neg: [PECAM1, EPCAM, PTPRC]
  protein:
    pos: [ALPHA-SMA]
    neg: [CD31, CD45]
  chromatin:
    motifs: [SRF, MYOCD]
---

# PV1-STEAP4 Perivascular Cell

> 蜕膜螺旋动脉周围**壁细胞**的另一支，门控 `STEAP4-hi EPHB6-hi LZTS1-hi`。与 [[decidual_perivascular_pv1_aoc3]] 并列构成 **PV1** 分支；功能上以其 **`EPHB6` 受体**接收 [[interstitial_evt_invasion_front]] 侧 **`EFNB1`** 的 ephrin 信号，解释 iEVT 的**动脉趋向性（arterial tropism）**[r2]。

## Contexts

### Homo sapiens · Decidua (normal first trimester, 5–13 PCW) — spiral-artery perivascular
- **RNA** (`snRNA-seq`, 10x): hi:STEAP4[r2], hi:EPHB6[r2], hi:LZTS1[r2], +MYH11[r2], +ACTA2[r2], -PECAM1[r2], -EPCAM[r2], -PTPRC[r2]
- **RNA** (`snRNA-seq`, cluster relation): 与 [[decidual_perivascular_pv1_aoc3]] 同属 **PV1**；判别轴为 `STEAP4`/`EPHB6`/`LZTS1` vs `AOC3`/`FNDC1`/`NTRK2`[r2]
- **Protein** (`IHC`/`smFISH`): `EPHB6` 受体端在螺旋动脉周围壁细胞上经 smFISH 定位；配体侧 `EFNB1` 在 iEVT/GC[r2]
- **Spatial** (`Visium` + cell2location): PV1-STEAP4 得分集中于**螺旋动脉周围**带；与 iEVT 前沿（ME3）相邻[r2]

### Homo sapiens · Decidua (normal first trimester) — 与 iEVT 的交互
- **Ligand–receptor** (`CellPhoneDB v4` + smFISH): [[interstitial_evt_invasion_front]] / [[placental_bed_giant_cell_fused_myometrial]] 的 `EFNB1` → 本状态 `EPHB6`（反向亦存在 `EPHB6`–`EFNB` 家族成员的多配对可能）—— 详见 [[spiral_artery_remodeling_crosstalk_axes]] 与 [[giant_cell_fusion_myometrial_migration_efnb1_ephb_axis]][r2]
- **Spatial**: 该轴被读作 iEVT **沿动脉向深处迁移**的导向机制之一；smFISH 层支持空间共现[r2]

### Homo sapiens · Decidua (normal first trimester) — PV2 旁支
- **RNA** (`snRNA-seq`): 同一血管周区室内另有 **`MMP11-hi` PV2**；PV2 与本页的 PV1-STEAP4 在**体外模型比对**中行为不同，故 PV1 的两个亚态不可与 PV2 合并统计[r2]

## Distinguishing

- **vs [[decidual_perivascular_pv1_aoc3]]**: 本状态 `STEAP4`/`EPHB6`/`LZTS1`-hi；PV1-AOC3 为 `AOC3`/`FNDC1`/`NTRK2`-hi。**两支共享 `MYH11+ ACTA2+`**，故单用收缩模块无法区分[r2]。
- **vs [[smooth_muscle_cell]]**: 共享收缩模块（`parent` 挂接），但 PV1-STEAP4 是蜕膜螺旋动脉周围的组织特异亚态，附加标识为 `STEAP4`/`EPHB6`/`LZTS1`[r2]。
- **vs [[pericyte]]**: pericyte 定义在 `RGS5`/`PDGFRB`/`ABCC9`/`KCNJ8` 且包绕毛细血管；本状态 `MYH11-hi` 且包绕螺旋动脉[r1,r2]。
- **`EPHB6` 的“反向”性质**: EPHB6 是**激酶死亡（kinase-dead）**的 EPH 家族受体，主要以**黏附/信号支架**方式工作，不产生经典 EPH 激酶磷酸化输出；因此“`EPHB6` 接收 `EFNB1` → 下游激酶级联”的说法**不可**照搬经典 EPHB2/EPHB3 通路语言[r2]。
- **`STEAP4` 的多义性**: `STEAP4`（六跨膜前列腺上皮抗原 4 / STAMP2）在**脂肪、前列腺与炎症代谢**语境中广泛使用，**单独 `STEAP4+` 不判壁细胞**，须配 `MYH11`/`ACTA2` 与血管周位置[r2]。
- **`LZTS1` 的抑癌基因背景**: `LZTS1`（FEZ1 同源）在肿瘤学文献中作为抑癌基因出现；在蜕膜其意义未定，仅作**组合判别基因**使用，不作功能推断[r2]。

## References

- [r1] Vento-Tormo, R., Efremova, M., Botting, R. A., Turco, M. Y., Vento-Tormo, M., Meyer, K. B., ... & Teichmann, S. A. (2018). Single-cell reconstruction of the early maternal–fetal interface in humans. Nature, 563(7731), 347-353. 10.1038/s41586-018-0698-6 | year: 2018 | if: 50.5 | weight: 46.5
- [r2] Arutyunyan, A., Roberts, K., Troulé, K., Wong, F. C. K., Prigmore, E., Teissandier, A., ... & Vento-Tormo, R. (2023). Spatial multiomics map of trophoblast development in early pregnancy. Nature, 616(7955), 143-151. 10.1038/s41586-023-05869-0 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **粒度与谱系**: `cell_state`，`parent: smooth_muscle_cell`。CL 号 `CL:0000192` 为共享锚点，不具亚态区分力。
- **PV2-MMP11 未建页**: 同一区室的 `MMP11-hi` PV2 在本批次**未单建页**（无独立证据面支撑），凡涉及 PV2 须写作 `PV2 (MMP11-hi, Arutyunyan 2023)`，不得与 PV1 两支合并成“decidual perivascular”单一标签[r2]。
- **证据层级**: `EFNB1 → EPHB6` 是 **CellPhoneDB v4 预测 + smFISH 空间共现**；**无**功能阻断（无 EPHB6/EFNB1 阻断或敲除），因此“动脉趋向性由该轴决定”应读作**一致性模型**[r2]。
- **EPHB 家族配对的不可分辨性**: 同一组织内 iEVT/GC 的 `EFNB1` 可与肌层侧 `EPHB1`/`EPHB4`（μSMC）以及血管周 `EPHB6`（本页）配对；CellPhoneDB 的显著性是**统计关联**，不能在无表达量/亲和力定量时判定哪一对主导[r2]。
- **与 [r1] 的口径差**: `[r1]` 只给出泛蜕膜血管周群，未解析 PV1/PV2 亚态；引用 [r1] 的血管周结论时不与 PV1-STEAP4 等同[r1,r2]。