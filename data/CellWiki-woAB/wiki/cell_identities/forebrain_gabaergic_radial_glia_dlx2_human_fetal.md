---
id: forebrain_gabaergic_radial_glia_dlx2_human_fetal
type: cell_identity
granularity: lineage
title: Human Fetal DLX2+ Ganglionic-Eminence GABAergic Progenitor/Lineage (FOXG1+/EMX1−; MGE→cortex/hippocampus from 6 p.c.w., CGE from 9 p.c.w.; NHLH1-negative)
aliases: [DLX2+ GABAergic lineage (human fetal), Ganglionic eminence GABAergic lineage, Human fetal GE lineage, MGE/CGE interneuron lineage]
cl_id: CL:0000118
parent: forebrain_gabaergic_lineage
confused_with: [cortical_excitatory_pallial_lineage_emx1_human_fetal, forebrain_gabaergic_lineage, neuroblast_nhlh1_human_developing]
core_signature:
  rna:
    pos: [DLX2, FOXG1, GAD1, GAD2, NRXN3]
    lo: [NHLH2]
    neg: [EMX1, NHLH1, EOMES]
---

# Human Fetal DLX2+ Ganglionic-Eminence GABAergic Progenitor / Lineage

> 人类胎儿端脑抑制性谱系：**`FOXG1+`/`EMX1−`** 的端脑簇群，起自神经节隆起（GE）的 `DLX2+` radial glia 与 glioblasts，汇入 GE-marker 定义的神经元分支。**`NHLH1` 未检出**（与泛神经母细胞程序相反）。MGE 来源自 **6 p.c.w.** 到达皮层/海马，CGE 来源自 **9 p.c.w.**。

## Contexts

### Homo sapiens · Telencephalon / Ganglionic eminence (fetal 5.5–14 p.c.w.)
- **RNA** (`10x Chromium 3' scRNA-seq`, 26 embryos / 1.67M cells): +DLX2[r1], +FOXG1[r1], +GAD1[r1], +GAD2[r1], -EMX1[r1], -NHLH1[r1], -EOMES[r1]
- **轨迹拓扑（branched）**：从 **radial glia**、**glioblasts** 以及**两类 IPC** 分别分支出多条轨迹，汇入 GE-marker 定义的神经元分支 —— 即轨迹**并非单一线性**，而是多源汇聚[r1]
- **`NHLH1` 缺失（谱系判别点）**：本谱系**未检出** `NHLH1` —— 与兴奋性谱系的 `NHLH1+` 神经母细胞（见 [[neuroblast_nhlh1_human_developing]]）形成硬分界；不可因缺 `NHLH1` 而误判为胶质[r1]
- **泛神经母细胞程序缺 `NHLH1` 一侧**：与小鼠端脑 GABAergic 谱系一致（`-Nhlh1` / `lo:Nhlh2`），即 `NHLH2` 亦为**低而非零**（见 [[forebrain_gabaergic_lineage]]）[r1]
- **到达时序（migration arrival timing）**[r1]：
  - **MGE 来源**：自 **6 p.c.w.** 起到达**皮层与海马**
  - **CGE 来源**：自 **9 p.c.w.** 起（较 MGE 晚）
  - **LGE 来源的「皮层内」中间神经元分配 = 解剖取材错误（misdissection）**——非真实皮层群体
  - 详见 [[cortical_interneuron_ganglionic_eminence_arrival_timing]]
- **早期可用标记**：`NRXN3` 标记 **5 p.c.w. 的晚期 GABAergic 神经母细胞**[r1]
- **`FOXG1` 作为端脑门控（关键排除规则）**[r1]：非端脑的 `DLX2+` 细胞（丘脑/下丘脑）与本谱系**共聚类**但 **`FOXG1` 阴性** —— 须以 `FOXG1` 而非 `DLX2` 作端脑归属判据
  - 丘脑 `FOXD1+` 细胞（**6 p.c.w.**）：`DLX2+`、`FOXG1−`
  - `CALB2+` 细胞（**8 p.c.w.**）：`DLX2+`、`FOXG1−`
  - **14 p.c.w. 丘脑**中有一条 **MGE-marker+ / `FOXG1+`** 的 `CRABP1+` 神经元小轨迹 —— 支持 **MGE→丘脑迁移**（而非反向误注）[r1]
- **区域身份保留**：GE 亚区（MGE/CGE）身份沿轨迹部分保留（见 [[regional_glial_identity_retention_human_fetal]]）
- **Spatial** (`EEL FISH` 440-gene; `10x Visium` 8 sections): 切向迁移路径与解剖域映射一致[r1]（见 [[eel_fish_spatial]]）

## Distinguishing

- **vs [[cortical_excitatory_pallial_lineage_emx1_human_fetal]]**：兴奋性谱系 `+EMX1`、`-DLX2/-GAD1/-GAD2`、`+NHLH1`；本页 `+DLX2/+FOXG1/+GAD1/+GAD2`、`-EMX1`、`-NHLH1`。两者互为端脑内最硬的分界[r1]。
- **vs [[forebrain_gabaergic_lineage]]（小鼠胚胎）**：小鼠该谱系同样 `-Nhlh1`（物种一致）；但小鼠侧无 MGE→皮层/海马 **6 p.c.w.** 与 CGE **9 p.c.w.** 的**分期到达**定量陈述，也未做 GE 亚区拆分[r1]。
- **vs [[neuroblast_nhlh1_human_developing]]**：`NHLH1+` 神经母细胞是本页的**排除对象**；`-NHLH1` 是判别特征而非 dropout[r1]。
- **vs 非端脑 `DLX2+` 内源细胞（丘脑/下丘脑）**：以 **`FOXG1`−** 区分；`DLX2+` 单独不构成端脑归属[r1]。
- **vs 端脑外 `FOXD1+` 谷氨酸能丘脑神经元**：`FOXD1+`（6 p.c.w.）为 `FOXG1−`；本页端脑簇 `FOXG1+`[r1]。

## Annotation Pitfalls

- **`DLX2+` 不能单独判定端脑来源**：丘脑/下丘脑有 `DLX2+` 但 `FOXG1−` 的细胞会与 GE 簇共聚类；**必以 `FOXG1` 加冠**，否则会把间脑抑制性样细胞误注为 GE 产物[r1]。
- **`-NHLH1` 是谱系特征，不是 QC 失败**：把 `NHLH1` 当泛神经母细胞必需门控，会把整个 GABAergic 谱系误判为胶质或非神经[r1]。
- **LGE→皮层的「皮层中间神经元」多为取材污染**：作者用**探针来源分类器（dissection-provenance classifier）**判定这些为 misdissection；不得据此提出「LGE 也贡献皮层中间神经元」的结论[r1]。
- **轨迹多源 ≠ 多谱系**：从 RG、glioblast 与两类 IPC 分出的轨迹属**同一谱系的不同入口**，不得各建 `cell_type`[r1]。
- **`NRXN3` 是时相/TM 标记不是本谱系专属**：`NRXN3` 亦见于 mantle zone 的 5 p.c.w. 神经元群；单用会混入 [[immature_neuron_migrating_human_fetal]][r1]。
- **14 p.c.w. 丘脑仅 1 例标本**：`MGE→丘脑` 迁移的证据基于单例样本，须标为初证；13–14 p.c.w. 整体覆盖不全[r1]。
- **`CALB2+`/`FOXD1+` 非端脑簇的时间点差异**（6 vs 8 p.c.w.）不可读作时间程序 —— 为**取样可用性**差异[r1]。
- **解剖 caveat**：粗解剖跨神经解剖边界（作者自陈）；GE 与相邻丘脑/下丘脑边界区的簇混合风险高[r1]。

## References

- [r1] Braun, E., Schmitz-Abe, K., Hanchard, R., Cha, E. H., Lee, E., Kang, H., ... & Walsh, C. A. (2023). Comprehensive cell atlas of the first-trimester developing human brain. Science, 382(6667), eadf1226. 10.1126/science.adf1226 | year: 2023 | if: 44.7 | weight: 41.7

## Notes

- 主 context 页：[[braun2023_first_trimester_human_brain_atlas]]；到达时序 feature：[[cortical_interneuron_ganglionic_eminence_arrival_timing]]。
- **`parent = forebrain_gabaergic_lineage`**（小鼠 `Dlx2+` 谱系）作跨物种谱系锚定；**不表示分子等价**（人侧新增 `FOXG1` 门控与 MGE/CGE 分期到达）。
- **粒度**：本页 `granularity: lineage` —— 上游为 `DLX2+` 前体（RG/glioblast + 两类 IPC），下游为 GE-marker 定义与神经元分支；下游亚型（`PVALB`/`SST`/`VIP`）尚未在此窗口拆分。
- **与 [[forebrain_gabaergic_lineage]] 的一致性**：两页均以 `-NHLH1` 为泛神经母细胞程序例外 —— 物种间一致，可作跨物种锚点。
- 待补：MGE/CGE 亚区 marker 面板的定量；`FOXG1−` 间脑细胞的双向迁移（MGE→丘脑 vs 丘脑内源）的谱系追踪验证；`CRABP1+` 丘脑轨迹的多标本复核。