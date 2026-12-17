---
id: radial_glia_outer_org_ps6_mtor
type: cell_identity
granularity: cell_state
title: Outer Radial Glia (oRG) — DAB1+ GLI2+ pS6-high, mTOR-Pathway-Enriched, OSVZ-Delaminated
aliases: [oRG, Outer radial glia, Outer subventricular zone radial glia, OSVZ radial glia, bRG (basal radial glia), OSRG]
cl_id: CL:0000681
parent: radial_glia_neurogenic
confused_with: [radial_glia_ventricular_vrg_nfatc2, radial_glia_truncated_trg_dab1_neg, neuronal_ipc_human_developing, radial_glia_neurogenic]
core_signature:
  rna:
    pos: [DAB1, GLI2, HOPX, TNC, PTPRZ1, FAM107A]
  protein:
    pos: [pS6]
  program:
    pos: [mTOR pathway modulators]
---

# Outer Radial Glia (oRG) — DAB1+ GLI2+ pS6-high, mTOR-Pathway-Enriched

> 人类胎儿新皮层的 **OSVZ 脱离（delaminated）radial glia**：胞体已离开脑室面、坐落于外脑室下区（OSVZ），但**保留接触软膜（pial）的基底纤维**。核心门控：`DAB1+ GLI2+ pS6-high`，**mTOR 通路模块（含 mTOR 调节因子）选择性富集**，相对 vRG/tRG/IPC 呈 **pS6-high**[r1]。作者据 pS6 极性提出 oRG 是**选择性 mTOR 易感的人群** —— 把该状态与自闭症、巨脑回畸形（megalencephaly）的 mTOR 通路突变联系起来[r1]。

## Contexts

### Homo sapiens · Telencephalon, PFC/V1 neocortex (fetal ~7–24 p.c.w., peak neurogenesis)
- **RNA** (`plate-based scRNA-seq`, microdissected VZ+OSVZ germinal zone and cortical plate; 4,261 cells, 13 paired PFC–V1 specimens + MGE): +DAB1[r1], +GLI2[r1], +HOPX[r1], +TNC[r1], +PTPRZ1[r1], +FAM107A[r1]
- **解剖判别（本页的定义性特征）**：胞体 **delaminated**（游离于脑室面之外）并定位于 **OSVZ**，但**基底纤维仍抵达软膜** —— 这与 vRG（脑室接触）与 tRG（纤维截断）在**亚细胞解剖**上三者互斥[r1]
- **`DAB1+`**：区分 oRG/vRG（`DAB1+`，纤维抵达软膜）与 tRG（`DAB1−`，纤维截断）[r1]
- **`GLI2+`（年轻 oRG，Shh-linked）**：标记 **young oRG**，即 OSVZ 脱离后的早期阶段，提示 Shh 通路参与其状态定义[r1]
- **mTOR 通路富集（核心）**：oRG 富集 **mTOR 通路调节因子**并从特征上区别于 vRG、tRG 与 IPC；**pS6-high** 是其在**蛋白层**的操作性读数（`pS6 IHC`）[r1]
- **蛋白** (`pS6 immunohistochemistry`): +pS6[r1] —— 见 [[ps6_mtor_readout_org_selective_vulnerability]]
- **区域（PFC vs V1）**：PFC 与 V1 的**背侧 radial glia 在表达空间上完全混叠**，oRG 状态不存在区域专属转录分离；区域身份沿分化**递增**（见 [[protomap_cascade_area_deg_amplification_along_differentiation]]）[r1]
- **时间轴**：oRG 属 WGCNA 网络的伪年龄/伪层（pseudoage / pseudolamina）坐标内状态；PFC radial glia 的 pseudoage **领先 V1 约 3 周**（见 [[pfc_radial_glia_accelerated_maturation_pseudoage_lead]]）[r1]
- **谱系上游**：`EMX1+ NKX2-1−` 背侧端脑 radial glia；本页 `parent = radial_glia_neurogenic`

## Distinguishing

- **vs [[radial_glia_ventricular_vrg_nfatc2]]**（vRG）：两者皆 `DAB1+`（均保留软膜纤维），但 **vRG 胞体在 VZ 且接触脑室**、`NFATC2+`、**pS6-low**；oRG 胞体 **delaminated 于 OSVZ**、`GLI2+`、**pS6-high**。**定位（soma position）+ pS6 极性**是二元判别[r1]。
- **vs [[radial_glia_truncated_trg_dab1_neg]]**（tRG）：tRG `DAB1−`（纤维截断）、胞体在 VZ、pS6-low；oRG `DAB1+` 保留软膜纤维[r1]。
- **vs [[neuronal_ipc_human_developing]]**（IPC）：IPC 为 germinal-zone 非纤维（non-fiber）簇，**pS6 < oRG**；无 radial-glia 纤维解剖[r1]。
- **vs [[radial_glia_neurogenic]]**（parent，小鼠 E12–E16）：本页为**人胎儿特异性状态**，以亚细胞解剖（delaminated 胞体 + 软膜纤维）与 **pS6/mTOR** 定义，不能以小鼠 `Neurog2+ Dlx2+` 区域化 RG 门控替代[r1]。
- **与经典 bRG 命名的关系**：本页 `aliases` 收 `bRG`；但**人胎脑第一孕期图谱**已用 728-DEG late-RG/glioblast 程序重新解释经典 bRG marker（`TNC`/`HOPX`/`FAM107A`），即 bRG 的「独立类型」定位在该数据中不成立 —— 见 [[cortical_excitatory_pallial_lineage_emx1_human_fetal]][r2]。**冲突已登记，两说并存**：本页（[r1]，7–24 p.c.w.、显微解剖 OSVZ）保留 oRG 为独立 state；[r2]（5–14 p.c.w.、粗解剖）保留「bRG 非独立类型」。详见 `contradictions.md` 条目 17。

## Annotation Pitfalls

- **pS6 是蛋白层读数，不能由 scRNA 推断**：`pS6` 是磷酸化蛋白表位，scRNA-seq 无法读出；在纯转录组数据里判 oRG 须回退到 `DAB1/GLI2/HOPX/TNC/PTPRZ1` + **解剖定位**，并显式标注该限制[r1]。
- **`HOPX`/`TNC`/`FAM107A` 不是 oRG 专属**：这些是更宽的 **late radial glia / glioblast 程序**；单以 `HOPX+` 挑 oRG 会误收大量晚期 radial glia 与 glioblast[r2]。
- **`DAB1+` 只分「纤维是否抵达软膜」，不分 VZ/OSVZ**：判 oRG 必须联合**胞体位置**（delaminated vs ventricle-contacting）；仅凭 `DAB1+` 会把 vRG 误并入 oRG[r1]。
- **scRNA dropout 严重**：作者以 **WGCNA 网络**而非单基因证据做轨迹与状态定义；单基因阴性（如 `GLI2` 低）不足以否定 oRG 身份[r1]。
- **「人特异」是作者提出的假说**：oRG 的「人群特异」地位基于其 OSVZ 扩张与 mTOR 富集，**属论证性推断**，不是跨物种比较实验[r1]。
- **区域混叠**：PFC vs V1 的 oRG 在转录组上无法区分 —— 不得以 oRG 簇做区域归属[r1]。
- **轨迹非谱系追踪**：pseudoage/pseudolamina 为计算推断（见 [[pseudoage_pseudolamina_pseudodifferentiation_axes]]），非 lineage tracing[r1]。

## References

- [r1] Nowakowski, T. J., Bhaduri, A., Pollen, A. A., Alvarado, B., Mostajo-Radji, M. A., Di Lullo, E., Haeussler, M., Sandoval-Espinosa, C., Liu, S. J., Velasco, S., Özemek, B., Wang, Y., Shuga, J., Kriegstein, A. R. (2017). Spatiotemporal gene expression trajectories reveal developmental hierarchies of the human cortex. Science, 358(6368), 1318-1323. 10.1126/science.aap8809 | year: 2017 | if: na | weight: 1
- [r2] Braun, E., Schmitz-Abe, K., Hanchard, R., Cha, E. H., Lee, E., Kang, H., ... & Walsh, C. A. (2023). Comprehensive cell atlas of the first-trimester developing human brain. Science, 382(6667), eadf1226. 10.1126/science.adf1226 | year: 2023 | if: 44.7 | weight: 41.7

## Notes

- 主 context 页：[[human_fetal_cortex_pfc_v1_mge_scrna_nowakowski2017]]。
- **三元组**：本页与 [[radial_glia_ventricular_vrg_nfatc2]]（vRG）、[[radial_glia_truncated_trg_dab1_neg]]（tRG）组成 Nowakowski 2017 定义的 **vRG / tRG / oRG** radial glia 三分；三者以**亚细胞/位置解剖**而非经典 marker 区分[r1]。
- **`cl_id = CL:0000681`**（radial glia 类目借用）；本体上 radial glia 只有一个 CL 条目，故三状态页共用它作**上位类锚定**，不表示三者分子等价。
- **`granularity: cell_state`**：oRG 是同一 radial-glia 谱系内按解剖与 pS6 极性划出的**状态**，非独立 cell_type。
- 待补：oRG → 上层/深层神经元的输出分配；mTOR 突变（TSC1/2、PTEN、AKT3）下 oRG 的扰动实验；跨物种（猕猴/雪貂）oRG 的 pS6 定量对照。