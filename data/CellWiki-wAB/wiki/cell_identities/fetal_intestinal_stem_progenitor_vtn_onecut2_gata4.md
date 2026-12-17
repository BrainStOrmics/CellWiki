---
id: fetal_intestinal_stem_progenitor_vtn_onecut2_gata4
type: cell_identity
granularity: cell_type
title: Fetal Small-Intestinal Stem-Like Progenitor (VTN-hi, LGR5-low, ONECUT2+ GATA4+)
aliases: [proximal ISC, fetal SI stem cell, VTN-hi stem-like progenitor, fetal stem-like progenitor (proximal), c_ISC_proximal, ONECUT2+ GATA4+ stem-like progenitor]
cl_id: CL:0002250
parent: intestinal_stem_cell_lgr5
confused_with: [intestinal_stem_cell_lgr5, fetal_intestinal_stem_progenitor_distal, intestinal_transit_amplifying_cell, fetal_early_enterocyte]
core_signature:
  rna:
    pos: [VTN, ONECUT2, GATA4, ASCL2, LGR5]
    lo: [LGR5]
    neg: [MUC2, CHGA, NEUROG3]
  chromatin:
    motifs: [ONECUT2, GATA4, ASCL2]
---

# Fetal Small-Intestinal Stem-Like Progenitor (VTN-hi, LGR5-low, ONECUT2+ GATA4+)

> 人胎儿小肠（8–22 PCW）**未分化/干样**上皮祖细胞：`VTN-hi`，`LGR5` 低且弥漫，SI 限制性 `ONECUT2+ GATA4+` 高表达转录因子程序；**ASCL2 模块随时间递增**。位于**隐窝形成之前**的未分化谱系顶端，向 early enterocyte 推进。

## Contexts

### Homo sapiens · Small intestine (fetal, <12 PCW)
- **RNA** (`10x 3' droplet`, full-thickness fetal gut): +VTN[r1], hi:VTN[r1], +ONECUT2[r1], +GATA4[r1], +ASCL2[r1], lo:LGR5[r1] — `LGR5` 在 12 PCW 前**弥漫低表达**，尚未形成隐窝基底富集[r1]
- **RNA** (`10x 3' droplet`, 区域限制): `ONECUT2`/`GATA4` 程序为**小肠（近端）限制**；`GATA4` 在 **12 PCW 之后丢失**[r1]
- **RNA** (`10x 3' droplet`, 时间序列): `ASCL2` 模块随孕周**递增**；ISC 在 19 PCW 之后仍占上皮 **18–22%**，而成人仅 **3–4%**[r1]
- **Spatial** (`in situ hybridization`, ISH): `LGR5` 信号在 12 PCW 前**弥漫分布**，之后才**局限到隐窝基底**（ISH 确认）[r1] — 见 [[fawknercorbett2021_human_fetal_intestine_atlas]]
- **Lineage** (`Monocle + RNA velocity`): 未分化顶端 → **early enterocyte** 推进；与 [[intestinal_enterocyte]] 之间为连续未分化→吸收谱系[r1]
- **Program** (`TF module AUC`): 高 TF 模块活性（`ONECUT2`, `GATA4`, `ASCL2`），对应文中 306 个时间变化 TF 模块的一支[r1]

### Homo sapiens · Small intestine (fetal, >12 PCW)
- **RNA** (`10x 3' droplet`): *inherits Small intestine (fetal, <12 PCW)* + 丢失 `GATA4`、`LGR5` 转而在隐窝基底部富集、`ASCL2` 模块活性升高[r1]
- **RNA** (`10x 3' droplet`, 组成): 上皮组成在 12 PCW 后转为**成人样**（成熟吸收/分泌细胞比例上升），但 ISC 占比仍**远高于成人**（18–22% vs 3–4% at ≥19 PCW）[r1]

## Distinguishing

- **vs [[intestinal_stem_cell_lgr5]]（成人 ISC）**: 成人 ISC 为**成熟隐窝**基底 `LGR5-hi`、`ASCL2-hi` 且 `-GATA4`；本群为**隐窝前**胎儿态，`LGR5` 低且弥漫、`+GATA4`、`+VTN`，`ASCL2` 模块尚未完全建立[r1]。**不可直接把成人的 LGR5-hi 门控套用到 <12 PCW 胎儿上皮**。
- **vs 远端（结肠）ISC 程序**: 远端/结肠程序以 `LEFTY1` 为代表，与近端 `FOXD1`/`GATA4` 程序分流；区域身份在**隐窝与绒毛形成之前**已经建立 → 见 [[fetal_gut_proximodistal_identity_precrypt_formation]]。
- **vs [[intestinal_transit_amplifying_cell]]**: TA 细胞为 `MKI67+` 高增殖群；本群为未分化干样顶端，非 transit-amplifying 主体[r1]。
- **vs 分泌谱系**: `-MUC2`, `-CHGA`, `-NEUROG3`；分泌谱系自 12 PCW 起出现（11 个分泌簇），与本群分属不同分支[r1]。

## References

- [r1] Fawkner-Corbett, D., Antanaviciute, A., Parikh, K., Jagielowicz, M., Gerós, A. S., Gupta, T., Ashley, N., Khamis, D., Fowler, J., Morrissey, E., Cunningham, C., Johnson, P. R. V., Koohy, H., & Simmons, A. (2021). Spatiotemporal analysis of human intestinal development at single-cell resolution. Cell, 184(3), 810-826.e23. 10.1016/j.cell.2020.12.016 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **`cl_id` 说明**：`CL:0002250`（intestinal crypt stem cell）为本体借用；本页为**胎儿小肠未分化干样祖细胞**态，`parent: intestinal_stem_cell_lgr5`。
- **LGR5 陷阱（最重要）**：<12 PCW 时 `LGR5` **低且弥漫**，是**发育阶段**而非细胞质量问题；ISH 证实其定位随孕周从弥漫转为**隐窝基底**。用成人 LGR5-hi 阈值筛选胎儿上皮会**系统性丢失**该群[r1]。
- **`GATA4` 的时间极性**：`GATA4` 为**胎儿期（<12 PCW）近端程序**，12 PCW 后丢失；不要把 `GATA4+` 当作不变成熟标志。
- **频率 Caveat**：ISC 占比 18–22%（≥19 PCW）vs 成人 3–4% 为**跨数据集**比较；胎儿组织为**全层**取材而成人多源自活检，绝对比例须谨慎使用[r1]。
- **轨迹层级**：Monocle + RNA velocity 为**计算推断**，无体内谱系示踪。
- **相关**：[[fawknercorbett2021_human_fetal_intestine_atlas]]、[[fetal_gut_moving_morphogen_gradient_rspo3_wnt2b]]（RSPO3 在 12 PCW 前高、随深度衰减，为 LGR5 ISC 配体来源）。