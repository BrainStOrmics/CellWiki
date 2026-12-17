---
id: decidual_perivascular_pv1_aoc3
type: cell_identity
granularity: cell_state
title: PV1-AOC3 Perivascular Cell — AOC3-hi MYH11-hi FNDC1-hi NTRK2-hi Spiral-Artery Perivascular State
aliases: [PV1-AOC3, PV1 AOC3, Decidual perivascular cell PV1-AOC3, Perivascular 1 AOC3 (Arutyunyan 2023)]
cl_id: CL:0000192
parent: smooth_muscle_cell
confused_with: [decidual_perivascular_pv1_steap4_ephb6, pericyte, smooth_muscle_cell]
core_signature:
  rna:
    pos: [AOC3, MYH11, FNDC1, NTRK2, NTRK3, ACTA2]
    neg: [PECAM1, EPCAM, PTPRC]
  protein:
    pos: [ALPHA-SMA]
    neg: [CD31, CD45]
  chromatin:
    motifs: [SRF, MYOCD]
---

# PV1-AOC3 Perivascular Cell

> 蜕膜螺旋动脉周围**壁细胞（perivascular, PV）**的一个亚态，门控 `AOC3-hi MYH11-hi FNDC1-hi NTRK2-hi`。属于 PV1 分支，与 [[decidual_perivascular_pv1_steap4_ephb6]] 并列；功能上作为 **iEVT 的 `PTPRS`/`NTN4` 的受体端（`NTRK2`/`NTRK3`）**，参与螺旋动脉的**动脉化/重塑转变**[r2]。

## Contexts

### Homo sapiens · Decidua (normal first trimester, 5–13 PCW) — spiral-artery perivascular
- **RNA** (`snRNA-seq`, 10x): hi:AOC3[r2], hi:MYH11[r2], hi:FNDC1[r2], hi:NTRK2[r2], +NTRK3[r2], +ACTA2[r2], -PECAM1[r2], -EPCAM[r2], -PTPRC[r2]
- **RNA** (`snRNA-seq`, cluster relation): 蜕膜血管周区室解析为 **PV1（两个亚态）与 PV2**；PV1-AOC3 为 **`AOC3-hi`** 的一支（另一支见 [[decidual_perivascular_pv1_steap4_ephb6]]）[r2]
- **RNA** (`snRNA-seq`, vs PV1-STEAP4): `AOC3`/`FNDC1`/`NTRK2` 高，`STEAP4`/`EPHB6`/`LZTS1` 不突出 —— 这是两支的**判别轴**[r2]
- **Protein** (`IHC`/`smFISH`): `NTRK2`/`NTRK3` 经 **smFISH 验证**在螺旋动脉周围壁细胞上；与本页的 iEVT 侧配体 `PTPRS`/`NTN4` 构成空间极性[r2]
- **Spatial** (`Visium` + cell2location): PV1-AOC3 得分集中在**螺旋动脉周围**的微环境（ME3/ME5 的血管周带）[r2]

### Homo sapiens · Decidua (normal first trimester) — 与 iEVT 的交互
- **Ligand–receptor** (`CellPhoneDB v4` + smFISH): [[interstitial_evt_invasion_front]] 的 **`PTPRS`** 与 **`NTN4`** → 本状态 `NTRK2`/`NTRK3`；提示 iEVT 以**神经营养因子型**信号驱动动脉周围壁细胞转变 —— 详见 [[spiral_artery_remodeling_crosstalk_axes]][r2]
- **Spatial**: 受体验证为 smFISH 层，配体端（iEVT）与受体端（PV）在**同一动脉横截面**上相邻[r2]

## Distinguishing

- **vs [[decidual_perivascular_pv1_steap4_ephb6]]**: 同一 PV1 分支的另一亚态为 `STEAP4-hi EPHB6-hi LZTS1-hi`；**两群共享 `MYH11+ ACTA2+` 血管周身份**，判别只能用 `AOC3`/`FNDC1`/`NTRK2` vs `STEAP4`/`EPHB6`/`LZTS1` 这一对面板[r2]。
- **vs [[smooth_muscle_cell]]**: 本状态沿用 `MYH11`/`ACTA2` 收缩模块（`parent` 挂接于 SMC 谱系），但为**蜕膜螺旋动脉周围的组织特异亚态**；`FNDC1`/`AOC3`/`NTRK2` 是该亚态的附加标识[r2]。
- **vs [[pericyte]]**: 经典 pericyte 以 `RGS5`/`PDGFRB`/`ABCC9`/`KCNJ8` 定义、包绕毛细血管；本状态以 `MYH11-hi` 为特征、包绕**螺旋动脉**（口径更大的血管），故不可与 pericyte 混注[r1,r2]。
- **`AOC3`（VAP-1）的陷阱**: `AOC3` 是**内皮与脂肪/平滑肌**均表达的黏附分子，在炎症时上调；**单独 `AOC3+` 不能判 PV1-AOC3**，须配 `MYH11-hi` + 血管周位置 + `-PECAM1`[r2]。
- **`NTRK2`/`NTRK3` 的跨组织歧义**: 二者在神经组织大量表达；在蜕膜中它们标记**动脉周壁细胞**。跨组织合并分析时 `NTRK2+` 需以 `MYH11`/`ACTA2` 共表达限定[r2]。

## References

- [r1] Vento-Tormo, R., Efremova, M., Botting, R. A., Turco, M. Y., Vento-Tormo, M., Meyer, K. B., ... & Teichmann, S. A. (2018). Single-cell reconstruction of the early maternal–fetal interface in humans. Nature, 563(7731), 347-353. 10.1038/s41586-018-0698-6 | year: 2018 | if: 50.5 | weight: 46.5
- [r2] Arutyunyan, A., Roberts, K., Troulé, K., Wong, F. C. K., Prigmore, E., Teissandier, A., ... & Vento-Tormo, R. (2023). Spatial multiomics map of trophoblast development in early pregnancy. Nature, 616(7955), 143-151. 10.1038/s41586-023-05869-0 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **粒度与谱系**: `cell_state`，`parent: smooth_muscle_cell`（血管周壁细胞、非内皮、非 pericyte）。CL 号 `CL:0000192`（smooth muscle cell）为**共享锚点**，不具亚态区分力。
- **与 [r1] 的关系**: `[r1]`（Vento-Tormo 2018）在蜕膜中描述的是泛基质/血管周群，**未**把 PV 拆为 PV1-AOC3/PV1-STEAP4；本页是对该区室的**细化**。引用旧文献的“decidual stromal/perivascular”时不得直接等同于本页任一亚态[r1,r2]。
- **证据层级**: `PTPRS`/`NTN4` → `NTRK2`/`NTRK3` 的配对来自 **CellPhoneDB v4 + smFISH 共定位**；**无**功能扰动（无 NTRK 抑制/敲低），“驱动动脉化转变”读作**一致性模型**而非因果结论[r2]。
- **“动脉化（arterial transformation）”的含义**: 本页所指是**壁细胞对 iEVT 信号的响应态**，不是把静脉改造成动脉的发育过程；两者语义不可混用。
- **PV2 的旁注**: 同一区室还有 **`MMP11-hi` PV2**（基质金属蛋白酶型），在体内/体外对比中表现不同 —— 见 [[decidual_perivascular_pv1_steap4_ephb6]] 的 Notes；本页不覆盖 PV2[r2]。