---
id: evt_hlag_hla_nonclassical_immune_evasion_profile
type: feature
feature_kind: program
title: EVT Non-Classical HLA Profile — HLA-A/B Absent, MHC-II Absent, Retains HLA-G + HLA-E + Polymorphic HLA-C
modalities: [rna, protein]
aliases: [EVT HLA profile, HLA-G+ HLA-C+ HLA-E+ extravillous trophoblast, trophoblast non-classical HLA evasion, HLA-A/B-negative EVT]
key_cells: [decidual_extravillous_trophoblast_hlag_pdl1, villous_cytotrophoblast_egfr_nrp2_met, decidual_nk_cell_dnk1_kir_lilrb1]
---

# EVT Non-Classical HLA Profile

> 浸润性绒毛外滋养层（EVT）的**经典免疫逃逸配置**：`HLA-A` 与 `HLA-B` **缺失**、**MHC Ⅱ 类缺失**，仅**保留 `HLA-G` + `HLA-E` + 多态 `HLA-C`**。这一组合恰好是蜕膜 NK 受体（`LILRB1`、`KIR2DL1/2DL3`、`KLRC1/2/3`）的配体集合 —— 即「**不触发经典同种异体识别、同时供 NK 受体读出的主动配体面板**」[r1]。
> 本页是 `program` 类条目：它是**一组协同共变的基因集合与门控逻辑**，非单一 marker。

## Composition / Mapping

- **缺失端（阴性门控）**：`HLA-A−`、`HLA-B−`、**MHC Ⅱ 类（`HLA-DR`/`HLA-DP`/`HLA-DQ`）−**；经典 MHC-Ⅰ 抗原呈递通道关闭，CD8 T 细胞无法经经典途径识别 EVT[r1]。
- **保留端（阳性门控）**，三点缺一不可：
  1. **`HLA-G`**（非经典 MHC-Ⅰb）—— 高表达于**蜕膜 EVT（dEVT）** 轨迹末端，与 `LILRB1`（`ILT2`）结合；`LILRB1` 在本图谱中为 **dNK1 独有**表达[r1]（见 [[decidual_nk_cell_dnk1_kir_lilrb1]]）
  2. **`HLA-E`** —— 配 **`KLRC1 (NKG2A)` / `KLRC2 (NKG2C)` / `KLRC3 (NKG2E)`**；这三个 HLA-E 受体表达于 **dNK1 与 dNK2 但不见于 dNK3**（受体不对称）[r1]（见 [[decidual_nk_cell_dnk2_anxa1_xcl1]]、[[decidual_nk_cell_dnk3_cd160_klrb1_ccl5]]）
  3. **多态 `HLA-C`** —— 配 **`KIR2DL1` / `KIR2DL2` / `KIR2DL3`** 等抑制型 KIR；KIR 谱在 **dNK1 最高**，故该轴的主要读出端也是 dNK1[r1]
- **受体端汇总**：`KIR2DL1/2DL3`（HLA-C）· `LILRB1`（HLA-G）· `NKG2A/C/E`（HLA-E）。三者共同构成对 dNK 的「**读出而不攻击**」接口[r1]。
- **平行抑制输出**：EVT 同时为 **`PD-L1 (CD274)`-hi**（decidua basalis 原位 IHC 确认）与 **`CD73 (NT5E)`-hi**，构成与 HLA 面板并行的 checkpoints（`PD-L1→PD-1`；见 [[dnk_cd39_cd73_adenosine_atp_axis]]）[r1]。
- **遗传学前置**：EVT 为**胎儿基因型**（配对母/胎 SNP 拆分确认）；因此 HLA-C 亦为**父源等位**表达 —— 这是母体 KIR 与父源 HLA-C 配对的免疫学基础[r1]。

## Cross-modal Behavior

- **RNA（`10x 3′ scRNA`）**：`HLA-G` 转录本在 EVT 簇可检出但**绝对计数偏低**、零膨胀显著，而经典 `HLA-A/B` 的低计数与「缺失」难以仅靠计数区分（dropout 与真缺失混淆） → 单看 scRNA 计数**不可**直接判 `HLA-A/B−`[r1]。
- **RNA（`Smart-seq2` 全长）**：本图谱的 EVT KIR/HLA 相关更替与 HLA-C 等位多态映射依赖全长通道；`HLA-G` 全长定量更稳健[r1]。
- **Protein（`IHC` / 多重 `smFISH`）**：`PD-L1 (CD274)` 在 **decidua basalis** 切片上**原位 IHC 阳性**；`KIR2DL1+` dNK1 与 `HLA-G+` EVT 在组织内呈**物理接触**（原位成像）[r1]。
- **Flow（`flow cytometry`，6 例蜕膜）**：`KIR2DL1` 富集于 dNK1（蛋白层确认），并有 `CD49a` 与 `CD39/ITGB2/CD103/KIR2DL1` 的共染[r1]。
- **配体–受体打分（[[cellphonedb_ligand_receptor_interaction]]）**：`HLA-C→KIR2DL1/2DL3`、`HLA-G→LILRB1`、`HLA-E→KLRC1/2/3` 作为显著的细胞类型对条目进入网络；**正对照检验见该页 QC 节**[r1]。

## Specificity & Pitfalls

- **`HLA-G+` 单指标 ≠ EVT**：本面板需**四个条件同时成立**（`HLA-A−/HLA-B−` + `MHC-II−` + `HLA-G+` + `HLA-C+`）。单独以 `HLA-G+` 判 EVT，会把合体/其他滋养层与其他组织来源 `HLA-G+` 细胞误纳；单独以 `HLA-A−` 判 EVT 亦不成立（缺 `-HLA-B`、`-MHC-II` 组合多）[r1]。
- **`HLA-G` 转录本低计数的双向误读**：在 10x droplet 中低计数既有 dropout 成分也有真实转录特征成分。**禁止**用 scRNA 计数直接作「HLA-G 阴性 = 非 EVT」或「HLA-A 阳性 = 非 EVT」的判别；须以 `smFISH`/IHC 蛋白层或全长通道确认[r1]。
- **`CK` 与 `ACTA2` 不可用**：EVT 在上皮–间质转化轴上兼具滋养层与间质样特征；`PAPPA`/`PAPPA2` 的 EMT 程序与 `ACTA2` 阳性蜕膜基质/周血管在图上相邻，**不可**用 `ACTA2` 单独排除或纳入（见 [[decidual_stromal_ds1_acta2_dkk1_spongiosa]]、[[perivascular_pv1_mcam_acta2]]）[r1]。
- **与 [[syncytiotrophoblast]] 的辨别**：SCT 是合体且**不被**以 HLA-G-hi + 无细胞周期作为门控；dEVT 的特征是 **`HLA-G`-high + 细胞周期基因熄灭**，SCT 则位于绒毛轨迹末端。**禁止**在 VCT→SCT 与 VCT→EVT 两条分叉之间混用门控（见 [[villous_cytotrophoblast_egfr_nrp2_met]]）[r1]。
- **`HLA-E` 并非 EVT 加 `NKG2C` 就阳性**：`KLRC1/2/3` 的表达在 dNK3 **缺失**；把任一 dNK 都判为 HLA-E 受体阳性会误判该轴（见 [[decidual_nk_cell_dnk3_cd160_klrb1_ccl5]]）[r1]。
- **多态性不可省**：HLA-C / KIR 是**超多态**系统，KIR 定量须用供体特异等位参考（**KIRid**）与 Smart-seq2 全长；用通用基因级计数读「KIR2DL1 高」是不可复现的[r1]。
- **`HLA-C` 的等位归属（亲本）不可推**：本图谱虽以 SNP 拆分锁定细胞来自胎儿，但**不**给出每个 HLA-C 等位属父源还是母源的逐细胞分配 —— 把 `HLA-C` 阳性读成「已证明父源等位表达」是外推[r1]。

## References

- [r1] Vento-Tormo, R., Efremova, M., Botting, R. A., Turco, M. Y., Vento-Tormo, M., Meyer, K. B., ... & Teichmann, S. A. (2018). Single-cell reconstruction of the early maternal–fetal interface in humans. Nature, 563(7731), 347-353. 10.1038/s41586-018-0698-6 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **为什么这是 `feature` 而不是 `cell_identity`**：该 HLA 组合是**可搬到其他滋养层/肿瘤场景**的协同程序（`program`），其宿主细胞身份由 [[decidual_extravillous_trophoblast_hlag_pdl1]] 承载；本页只登记程序本体、门控逻辑与混淆点。
- **与肿瘤微环境的平行**：`HLA-A/B-loss + HLA-G/HLA-E-retained` 是许多肿瘤的经典免疫逃逸变异；本页与 [[dnk_cd39_cd73_adenosine_atp_axis]] 一并构成「母胎界面 ↔ TME」的对照轴（并在 [[cellphonedb_ligand_receptor_interaction]] 的交互网络中以受体对形式出现）[r1]。
- **已登记冲突**：该程序所涉的胎盘髓系/胚外来源归属在文中存在不一致 —— 见 `contradictions.md`（Hofbauer vs 母体单核来源 M3）。本页不裁决，引用时须声明所用遗传学归属[r1]。
- **可验证的下一步**：① EVT 切片上做 `HLA-G`/`HLA-C`/`HLA-E` 与 `KIR2DL1`/`LILRB1`/`KLRC1` 多重 smFISH，给出**同一细胞对**的定量共现；② 用等位特异 `HLA-C` 探针区分父/母源等位；③ 在独立队列以蛋白层复核 `HLA-A/B` 的表达缺失（IHC）而非仅限于转录本。