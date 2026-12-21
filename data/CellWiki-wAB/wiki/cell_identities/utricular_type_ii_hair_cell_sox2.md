---
id: utricular_type_ii_hair_cell_sox2
type: cell_identity
granularity: cell_type
title: Utricular Type II Hair Cell HC1 (Bmp6+ Sox2+ Gpc5+; Extrastriolar, Supporting-Cell-Like Intermediate)
aliases:
- Type II HC1 (utricle)
- utricular type II hair cell Sox2+
- HC1 type II
- Bmp6+ Sox2+ Gpc5+ hair cell
- Gpc5+ hair cell
cl_id: CL:0000424
parent: avian_sensory_hair_cell
confused_with:
- utricular_type_ii_hair_cell_cdk15
- utricle_supporting_cell
- utricular_type_i_hair_cell_agbl1
- utricular_roof_epithelial_cell
core_signature:
  rna:
    pos:
    - SOX2
    - GPC5
    - BMP6
    - NALCN
    - PTPRQ
    neg:
    - KCNJ16
    - CDK15
    - AGBL1
  protein:
    pos:
    - MYO7A
    - SOX2
---

# Utricular Type II Hair Cell HC1 (Bmp6+ Sox2+ Gpc5+; Extrastriolar, Supporting-Cell-Like Intermediate)

> 小鼠椭圆囊的 II 型毛细胞子集 **HC1**：`SOX2+` 且 `Gpc5+`，被作者提出为**支持细胞样中间态 / 过渡态（supporting-cell-like intermediate state）**——这是本数据集最具"再生能力"暗示的亚群。
> 核心门控：`Bmp6+ Sox2+ Gpc5+`（含 *Nalcn* Na⁺ 通道富集），蛋白层 `MYO7A+ SOX2+`；以 `-Cdk15/-Kcnh7` 排除 II 型 HC2。
> 依据 3/12/24 月龄雄性 C57BL/6J 小鼠椭圆囊 10x snRNA-seq + 免疫荧光 + RNAscope[r1]。

## Contexts

### Mus musculus · Utricle (normal, 3 mo)
- **RNA** (`10x snRNA-seq`): +Sox2[r1], +Gpc5[r1], +Bmp6[r1]（判别基因；*Bmp6* mRNA **extrastriolar 定位**）[r1]; +Nalcn[r1]（Na⁺ 通道，相对富集）; +Ptprq[r1]; -Cdk15[r1], -Thsd7b[r1], -Kcnh7[r1]（排除 II 型 HC2）, -Kcnj16[r1]（排除 HC2/I 型）
- **Protein** (`immunofluorescence` / co-label): **SOX2+**（与支持细胞同阳，但本群同时 MYO7A⁺）[r1]; **GPC5 共染 SOX2 与 PTPRQ/MYO7A** → Gpc5 标记的是"SOX2⁺ 且毛细胞身份（PTPRQ/MYO7A）阳性"这一**双性群体**[r1]
- **Spatial** (`RNAscope`): extrastriolar 区的部分 II 型毛细胞；**纹状区不见此群**[r1]
- **状态解读（作者假设）**: 作者提出该群是**过渡/中间态**（同时携带支持细胞程序 SOX2 与毛细胞程序），并**明确提出其可能对应一个保留部分支持细胞程序的前庭毛细胞"再生胜任（regeneration-competent）"亚群假说** —— 明确标注为**相关性推断**，无谱系示踪或功能验证[r1]

### Mus musculus · Utricle (aging, 12 / 24 mo)
- **RNA** (`snRNA-seq`): **1,116 个衰老 DEG（24 mo vs 3 mo）——全部内耳毛细胞类型中最高**[r1]
- **Delta — 模块 1（连续上调，401 基因）**: 胞质核糖体（**p = 6.35e-70**）、RNA 结合、蛋白折叠、染色质重塑、mRNA 加工、RNA 剪接、未折叠蛋白结合 → **在 12→24 mo 之间骤升并持续**[r1]
- **Delta — 模块 2（12 mo 升后回落，133 基因）**: RNA 剪接、mRNA 结合、含胶原 ECM、mRNA 剪接位点识别[r1]
- **Delta — 模块 3（功能丢失，进行性下降）**: 谷氨酸能突触（**p = 2.33e-15**）、突触后致密区（postsynaptic density）、静纤毛、cadherin 结合、同种亲和黏附[r1]
- **Delta — 模块 4**: 纤毛装配、非运动性纤毛、逆行转运[r1]
- **Delta — 异质性**: 24 月龄椭圆囊**异质性升高最显著的两个群体之一**（与 [[utricular_type_i_hair_cell_kcnj16]] 并列）[r1]
- **Delta — 器官差异**: 核糖体/RNA 剪接/蛋白折叠在**前庭 HC 中连续上升**，而在耳蜗 HC 中仅**短时程激活**（12 mo 升、随后回落）[r1]
- **Delta — 共享衰老基因**: 唯一在**全部六个毛细胞类型**中随龄上调的是 ***Otos***；*Apod* 只见于早龄[r1]
- **Delta — 唯一性**: 全内耳 DEG 中最大 UpSet 交集为 **456 基因（单一细胞类型）**，很可能是本群（Type II HC1）[r1]
- **Delta — 数量**: 椭圆囊毛细胞总数**无显著年龄相关丢失**（对照耳蜗毛细胞丢失基底→顶加重）[r1]

### Mus musculus · Utricle (inflammaging niche context)
- **共享跨细胞衰老上调（≥3 类细胞）**: *Tnfsf8, Ly86, Il33, Il2rb, Hspb1, Hsp1a1, H2aa, Cxcl13, Cxcr1, Cd74, Ccl5, C1qa*（炎症衰老模块）；本群与巨噬细胞（[[inner_ear_macrophage_iba1]]）处于同一炎症微环境轴[r1]
- **RBM25 轴**: 304 个 RBM25 结合基因 ∩ 198 个耳蜗 IHC 衰老 DEG ∩ **908 个椭圆囊 Type II HC1 衰老 DEG** → **15 个共享基因**（*Ptgds, Mybpc1, Cntfr, Srsf5, Calm1, Igf2bp2, Brd9, Rgs11, Apoe, Eef2, Rpl37a, Ncl, Clu, Rpl18a, Fau*）；见 [[rbm25_splicing_hair_cell_aging_axis]][r1]

## Distinguishing

- **vs [[utricular_type_ii_hair_cell_cdk15]]（II 型 HC2）**: HC2 = `+Cdk15 +Thsd7b +Kcnh7 +Kcnh8 +Kcnb2`、`Sox2` 非判别；且 HC2 的 K⁺ 通道程序**随龄衰减**。HC1 = `+Sox2 +Gpc5 +Bmp6 +Nalcn`，衰老以**核糖体/剪接模块骤升**为特征[r1]。
- **vs [[utricle_supporting_cell]]（支持细胞 ESC/SSC）**: 支持细胞 `Tectb+ Cyp26b1+`（ESC）/`Isl1+`（SSC），**MYO7A 阴性、PTPRQ 阴性**；本群 `MYO7A+ PTPRQ+` 且 `Gpc5+` → **Gpc5 共染 SOX2 与 PTPRQ/MYO7A 是判定"这是毛细胞而非支持细胞"的唯一在本数据集中被验证的路径**[r1]。
- **vs [[utricular_type_i_hair_cell_agbl1]] / [[utricular_type_i_hair_cell_kcnj16]]（I 型）**: I 型 = `Agbl1+`（纹周）或 `Kcnj16+`（纹状）+ 杯状突触形态；本群 `Sox2+ Gpc5+ Nalcn+`、`-Kcnj16/-Agbl1`[r1]。
- **vs [[utricular_roof_epithelial_cell]] 与 [[cochlear_hensen_phalangeal_sulcus_cell]]**: 二者均为 `Bmp6+` 非感觉上皮但 **MYO7A 阴性**；注意 ***Bmp6* 不是毛细胞排除标记的反面**——本群即 `Bmp6+` 毛细胞，故 `Bmp6+` 单独**不能**排除毛细胞身份（耳蜗 HC 则全为 Bmp6 阴性）[r1]。

## Annotation Pitfalls

- **`SOX2+` 三重陷阱**：在椭圆囊中，`SOX2` 同时标记支持细胞（[[utricle_supporting_cell]]）与部分 II 型毛细胞（本群）→ `SOX2+` 单独绝不可判为支持细胞，也不可判为毛细胞；必须加 `MYO7A/PTPRQ` 蛋白或 `Gpc5` 共染[r1]。
- **`Bmp6` 的器官语义翻转**：耳蜗中 `Bmp6+` 是**非感觉上皮泛标记、MYO7A⁺ HC 全阴性**（可用作 HC 排除门控）；前庭中 `Bmp6` mRNA 为**纹周区定位**且本群（毛细胞）亦阳性 → **Bmp6 不可跨器官当同一门控**（见 [[inner_ear_inflammaging_shared_signature]] 的跨器官共享基因讨论一并参照）[r1]。
- **"中间态/再生胜任"是假说而非结论**：作者自陈 `Gpc5⁺` 中间态为**相关性推断**，无谱系示踪、无体外/体内功能验证；不得据此宣称前庭存在已证实的再生储备[r1]。
- **1,116 DEG 的"数量冠军"需谨慎**：该群细胞数少、检出深度与方差结构不同，且其连续上调模块在 12→24 mo 间**骤升**（"abruptly rising"），存在批次/时间点不均衡风险；作者未做细胞数校正的比较[r1]。
- **`Myo7a`/`Sox2`/`Gpc5` 蛋白层证据的抗体特异性**：GPC5 共染为双标推断，未做敲除对照。
- **核内 RNA 偏倚**：snRNA-seq 捕获核内 pre-mRNA，本群"核糖体/剪接模块上升"部分可能是**核内 RNA 动态**的反映（作者在 caveats 中自陈）[r1]。
- **`Nalcn` 作为 Na⁺ 通道富集**为转录层观察，无电生理验证。

## References

- [r1] Xia, M., et al. (2025). Single-nucleus profiling of mouse inner ear aging uncovers cell type heterogeneity and hair cell subtype-specific age-related signatures. Cell Reports. 10.1016/j.celrep.2025.115781 | year: 2025 | if: 7.5 | weight: 7

## Notes

- **`parent` 说明**: 依 manifest 挂于 [[avian_sensory_hair_cell]]（`CL:0000424` 泛毛细胞节点）；父级页面证据为鸡（Gallus gallus）上皮，物种/平台不同，仅作本体层级借用。
- **最高价值定位**: 本页是 Xia 2025 中**衰老 DEG 负担最高（1,116）**的内耳毛细胞类型，也是 [[rbm25_splicing_hair_cell_aging_axis]] 15 基因轴的**前庭侧锚点**（908 个 DEG 参与该 Venn）[r1]。
- **相关特征页**: [[inner_ear_hair_cell_aging_gene_modules]]（本群四模块）· [[rbm25_splicing_hair_cell_aging_axis]] · [[inner_ear_inflammaging_shared_signature]]。
- **相关 assay 页**: [[rbm25_rip_seq]] · [[inner_ear_organoid_shrna_perturbation]]。
- **相关上下文页**: [[mouse_inner_ear_aging_snrna_xia2025]]。
- **待补**: 谱系示踪验证"支持细胞→HC1"过渡；Gpc5 敲除/过表达对毛细胞身份与再生能力的影响；MAPT⁺ 细胞与本群的对应关系（本文 MAPT⁺ 见于纹周 II 型形态的 MYO7A⁺ 细胞，**纹状区缺席**）[r1]。