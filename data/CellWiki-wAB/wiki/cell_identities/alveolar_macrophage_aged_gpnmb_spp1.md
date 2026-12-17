---
id: alveolar_macrophage_aged_gpnmb_spp1
type: cell_identity
granularity: cell_state
title: Aged Alveolar Macrophage State (Ear1/Ear2-low, Cebpb-high, Spp1+/Gpnmb+/Mfge8+ repair-efferocytosis state; 125 DE genes)
aliases: [Aged AM, Aging AM, Old alveolar macrophage, Aging alveolar macrophage, AM (aged 24 mo), Ear1-low alveolar macrophage, Ear2-low alveolar macrophage, GPNMB+ SPP1+ aged AM, GPNMB/SPP1/EAR-regression state, 衰老肺泡巨噬细胞]
cl_id: CL:0000583
parent: alveolar_macrophage_cd69_resident
confused_with: [alveolar_macrophage_cd69_resident, lam_bile_duct_gpnmb_trem2_spp1, samphi_scar_associated_macrophage_trem2_cd9, macro_spp1_trem2_suppressive_tnbc, spp1_macrophage]
core_signature:
  rna:
    pos: [Spp1, Gpnmb, Mfge8, Cebpb]
    lo: [Ear1, Ear2]
    neg: [Sftpc, Epcam]
  protein:
    pos: [CD68, Siglecf, Itgax]
    neg: [CD3E, Epcam]
---

# Aged Alveolar Macrophage State (Ear1/Ear2-low, Cebpb-high, Spp1+/Gpnmb+/Mfge8+)

> **小鼠 24 月龄肺泡巨噬细胞（AM）的年龄获得态**：在 AM 身份内核之上，发生一组**双向**切换 —— **`Ear1`/`Ear2`（嗜酸性粒细胞相关核糖核酸酶）丢失**（先天**抗病毒储备丧失**）× **损伤/修复三联 `Spp1`/`Gpnmb`/`Mfge8` 上调**（其中 `Mfge8` 为**胞葬/efferocytosis** 分子），伴随 **`Cebpb`**（髓系急性期/inflammaging 主控 TF）升高[r1]。AM 簇共 **125 个 DE 基因**（24 mo vs 3 mo，Drop-seq）[r1]。该态是**肺炎症性衰老（inflammaging）的髓系承载者**（见 [[lung_inflammaging_il6_il1b_tnf_ifng_axis]]），并**先于**肝 LAM / 瘢痕巨噬细胞的 `GPNMB+ SPP1+` 程序被记录 —— **同一程序在「衰老」与「纤维化」两个情境下各自被回收**[r1]。

## Contexts

### Mus musculus · Lung (aging 24 mo vs 3 mo)
- **RNA** (`Drop-seq`, whole-lung suspension, 8 young 3-mo vs 7 old 24-mo C57BL/6 mice; 14,813 cells → 36 clusters → 30 cell types)：AM 簇 **125 个 DE 基因**[r1]
- **下降臂（抗病毒储备）**：`lo:Ear1`、`lo:Ear2`[r1] —— 嗜酸性粒细胞相关核糖核酸酶（eosinophil-associated ribonuclease）家族，AM 是小鼠肺内该家族的主要载体；作者据此把其随龄下降读作**先天抗病毒防御储备的丧失**[r1]
- **上升臂（损伤/修复）**：`+Spp1`、`+Gpnmb`、`+Mfge8`[r1] —— 三者共现构成「**GPNMB/SPP1/EAR-regression**」状态；`Mfge8` 为**胞葬**核心分子，`Gpnmb` 为脂质相关巨噬细胞（LAM）通用标记，`Spp1` 为损伤修复相关分泌磷蛋白[r1]
- **候选驱动 TF**：`+Cebpb`（C/EBPβ）[r1]；上游调控仅由 **IPA** 预测（|z|>2, overlap p>7），**无扰动实验**[r1]
- **作者核心解读**：**同一批老化 AM 同时开启修复程序并退出抗病毒防御** —— 是**双向切换**（repair gain / antiviral loss），而非单向「激活」[r1]
- **独立确认臂**：**流式分选 AM 的 bulk RNA-seq（n=4/age）**复现 scRNA-seq 的年龄 DE 方向[r1]
- **增殖方向相反**：增殖簇在 **young 中更频繁（p<0.001）**并落到 T 细胞、type-2 pneumocytes 与 AM —— 即**年轻肺的 AM 更新/周转更高**；不可把「老龄 AM 程序更活跃」读成「老龄 AM 增殖更强」（细胞周期基因已回归）[r1]
- **同轴的跨细胞类型程序**：`Ifng`↑ / `Il10`↓ / MHC-I↑ 的泛炎症性衰老签名（见 [[lung_inflammaging_il6_il1b_tnf_ifng_axis]]）；`Stat1` 靶基因**仅在经典单核 `Ly6c2+`** 上升而**非经典 `Ly6c2−`** 不升（本页 AM 不参与该分层）[r1]

### Mus musculus · Lung (aging 3 mo — baseline)
- **RNA** (`Drop-seq`)：`hi:Ear1`、`hi:Ear2`[r1]（抗病毒核糖核酸酶**基线高**）；`lo:Cebpb`、`lo:Spp1`、`lo:Gpnmb`[r1] —— 即本页 anchor 集的**基线反向极性**[r1]
- **读法**：本页不是「老年新出现的细胞」，而是**同一 AM 簇在 3→24 mo 之间 DE 极性的翻转端点**；判型时**必须**给出年龄轴对照，不能仅凭 `+Spp1/+Gpnmb` 命名[r1]

### Mus musculus · Lung (aging — protein / solubility layers)
- **Protein** (`Q-Exactive` shotgun MS, 4/age; 5,212–5,138 proteins; 213 regulated, FDR<10%)：**无 AM 特异的蛋白层验证** —— 蛋白组臂重点在 matrisome（见 [[aged_lung_matrisome_remodeling_32_proteins]]、[[collagen_iv_mrna_protein_decoupling_aging]]）[r1]
- **Solubility** (`QDSP`, sequential detergent extraction; 74 蛋白 / 8 ECM 溶解度改变)：**无 AM 特异读数**（见 [[qdsp_detergent_solubility_proteomics]]）[r1]
- **Spatial**：**无 AM 原位验证** —— 本图谱的免疫染色/流式蛋白验证仅覆盖 AT2 的 MHC-I（`Epcam+` 流式，见 [[aging_mhc1_upregulation_epithelial_flow_validated]]）、中性脂（`proSP-C+` LipidTox / `CD45−` Nile-red）与气道纤毛:club 比例（Foxj1/CC10，见 [[aged_airway_ciliated_club_ratio_shift]]）[r1]
- **模态缺口（modality gap）**：本页是**转录组单层证据**（作者自陈：121–125 个 DE 基因中只有极少数拿到蛋白验证，**AM 侧为零**）[r1]

### Mus musculus · Lung (cell-type specificity of the shared program)
- **`GPNMB`/`SPP1` 程序的跨情境共享**：同一 `GPNMB+ SPP1+` 程序在肝 LAM（[[lam_bile_duct_gpnmb_trem2_spp1]]，明确 `Trem2+`、脂质/ac-LDL 驱动）、肝硬化瘢痕 SAMΦ（[[samphi_scar_associated_macrophage_trem2_cd9]]）与肿瘤 TAM（[[macro_spp1_trem2_suppressive_tnbc]]、[[spp1_macrophage]]）中被独立回收 —— 提示为**泛组织的脂质/瘢痕巨噬程序**，本页是其在**生理性衰老**语境下的版本[r1]
- **`Trem2` 极性不可搬运**：本图谱**未把 `Trem2` 列为 AM 的年龄 DE 锚点**；不得把肝 LAM 的 `TREM2+` 读入衰老 AM[r1]
- **同图谱的衰老同伴态**：AT2 侧为 [[at2_aged_high_cholesterol_lipid_loaded]]（121 DE genes，主轴为胆固醇/mTOR/Nrf2）；两者的共享轴**仅**为 inflammaging 背景（IFN-γ↑ / MHC-I↑ / OXPHOS↓）[r1]

## Distinguishing

- **vs [[alveolar_macrophage_cd69_resident]]（母页 / 稳态 AM）**：同一细胞（`CL:0000583`），本页为其**年龄获得态**。判别锚点**不是** `CD69`-high 驻留签名（两者共有，且该签名来自**人**肺图谱，未在本小鼠图谱中作为年龄轴判据），而是 **`lo:Ear1`/`lo:Ear2` + `+Cebpb` + `+Spp1/+Gpnmb/+Mfge8`** 这一组年龄 DE 极性[r1]。**禁止**用本页的衰老 DE 去改写母页的 `core_signature`。
- **vs [[lam_bile_duct_gpnmb_trem2_spp1]]（肝 LAM）**：共享 `GPNMB`/`Spp1`，但**器官**（肺 vs 肝）、**语境**（生理性衰老 3→24 mo vs NASH/脂肪变的 Western diet）、**诱导机制**（衰老 vs 乙酰化 LDL 可体外诱导）、**`Trem2` 极性**（LAM `TREM2+`；本页 `Trem2` 非年龄 DE 锚点）、**组织地址**（肺泡腔 vs 胆管周围/门管→peri-central）**五轴皆不同**。**`Gpnmb+Spp1+` 不具判别力**；两页**不得合并**（见 `contradictions.md` 条目「`GPNMB+ SPP1+` 巨噬程序：衰老 AM vs 肝 LAM / 瘢痕 SAMΦ」）。
- **vs [[samphi_scar_associated_macrophage_trem2_cd9]]（肝硬化 SAMΦ）**：SAMΦ 为**瘢痕区限制**的 `TREM2+ CD9+ CD163+ TIMD4−` 单核来源细胞（Human，cirrhosis）；本页为**肺泡腔**驻留 AM 的年龄态（Mouse，aging），无 `Cd9`/`Timd4` 判别轴、无瘢痕定位、无人源语境[r1]。
- **vs [[macro_spp1_trem2_suppressive_tnbc]] / [[spp1_macrophage]]（肿瘤 `SPP1+` TAM）**：肿瘤微环境实体，以 `SPP1/TREM2/FN1/C3` + 免疫抑制读数（非响应者富集 / Pi 方向）定义；本页的 `Spp1` 是**衰老性修复程序**的一臂，**无**任何免疫抑制功能读数[r1]。
- **vs [[at2_aged_high_cholesterol_lipid_loaded]]**：同批文献的**上皮侧**衰老态；本页为主轴 `Ear`↓/`Spp1↑` 的**髓系侧**衰老态，两者分属不同谱系、不同 program 主轴[r1]。
- **vs 未加年龄限定的 AM 泛标注**：见到 `Spp1`/`Gpnmb` 高的 AM 不应直接改判为新的 `cell_type` —— 本页 `granularity: cell_state`，`cl_id` 沿用 `CL:0000583`[r1]。

## Annotation Pitfalls

- **`Ear1`/`Ear2` 的「抗病毒」是解释性推断，非功能证据**：本图谱**未做**病毒攻击实验、**未检出** `Ear` 蛋白、**无**敲除验证；写作时必须标注为**作者的解释**，不得写成结论[r1]。
- **`Mfge8` 的双向读法**：胞葬分子上调既可读作「清除能力增强」，也可读作「凋亡细胞负荷增大下的代偿」；本文**未做区分实验**，两种读法须并行保留[r1]。
- **`Spp1`/`Gpnmb` 非本态特异 marker**：肺上皮与基质均可贡献 `Spp1` 信号，`Gpnmb` 亦为肝 LAM / SAMΦ 通用标记（见上）。**单用 `+Spp1` 判型会系统性误判**；须联合 `+Cd68/+Siglecf/+Itgax` 门控[r1]。
- **ambient soup 是实质性威胁**：本图谱以空液滴条形码标定 **153 个 ambient 基因**（~10 UMI 尾部）；`Scgb1a1` 在**约 100% 细胞**中检出，为经典 soup 转录本；过滤后 **112 个基因**保留进入差异检验 —— 见 [[ambient_scgb1a1_soup_filtering_protocol]]、[[ambient_rna_contamination]][r1]。**`Spp1` 属肺内高频分泌转录本，未做该过滤时会把上皮/基质来源的 `Spp1` soup 读成 AM 自身表达**；在把任何「跨谱系共上调」当作 AM 内在程序前，必须先核对过滤流程。
- **本图谱未做簇内亚聚类（作者自陈）**：跨小鼠 silhouette 仅 **−0.074** → 簇边界基本 **age-neutral**（对细胞**类型**身份有利，但**限制**同类型内亚聚类）。故本页是**同一 AM 簇内的年龄差异程序**，**不是一个被独立分出的簇**；任何「AM 分成两个簇」的写法与本图谱不符[r1]。
- **年龄轴只有两个时间点（3 mo vs 24 mo）**：无中间点 → 无法判定 `Ear`↓/`Spp1`↑ 是**线性渐退**还是**阈值切换**；亦无法区分**细胞内在老化**与**老龄微环境（inflammaging）诱导**[r1]。
- **组成学混杂（作者自陈）**：bulk 年龄 DE 会被**细胞组成变化**混杂 —— `DirichletReg` 比例 + isoMDS 在 **p<0.005** 分离 3 mo 与 22 mo（见 [[bulk_deconvolution_dirichlet_mds]]）。本页 AM DE 来自 Drop-seq **簇内**比较（规避组成混杂），但仍受**每簇细胞数不均衡**影响；若改用 bulk 解读本页，须先核对细胞比例[r1]。
- **聚类伪影剔除**：**两个仅含单只小鼠的簇被作者作为批次伪影移除**；细胞周期基因已回归[r1]。
- **标注校验工具的适用范围**：`matchSCore` 对 Mouse Cell Atlas 在**肺**判别好、在**血**判别弱（以红细胞作阳性对照）；ImmGen/xCell Fisher 富集用于注释。AM 属注释可靠簇之一，但**血↔组织**的谱系判别力有限[r1]。
- **蛋白层完全缺位**：本图谱对 AM 的年龄 DE **无任何流式/蛋白验证**（对照教训：见 [[collagen_iv_mrna_protein_decoupling_aging]] 的 mRNA–蛋白反向解耦）[r1]。
- **`Cebpb` 无因果证据**：仅 IPA 上游调控预测（|z|>2, overlap p>7），无扰动/敲除[r1]。
- **跨物种同源陷阱**：`Ear` 家族**在小鼠到人之间缺乏一一对应的直系同源**（人 `RNASE2`/`RNASE3` 为同家族成员但**非同源一一对应**）；不得把人 `RNASE2/3` 直接写作小鼠 `Ear1/Ear2` 的等价物[r1]。

## References

- [r1] Angelidis, I., Simon, L. M., Fernandez, I. E., Strunz, M., Mayr, C. H., Greiffo, F. R., ... & Schiller, H. B. (2019). An atlas of the aging lung mapped by single cell transcriptomics and deep tissue proteomics. Nature Communications, 10(1), 963. 10.1038/s41467-019-08831-9 | year: 2019 | if: 14.7 | weight: 11.2

## Notes

- **主图谱 context**：[[angelidis2019_aging_mouse_lung_dropseq_proteomics]]（Drop-seq 3 mo n=8 vs 24 mo n=7；14,813 cells / 36 clusters / 30 cell types；bulk RNA-seq 3 vs 22 mo；flow-sorted **AM + AT2** bulk n=4/age；Q-Exactive MS proteomics + QDSP）。
- **配套 assay 页**：[[dropseq_scrna_whole_lung_angelidis2019]]（共识 HVG >4 mice → ICA 30 comps → tSNE+Louvain；ambient 条形码过滤）、[[qdsp_detergent_solubility_proteomics]]、[[bulk_deconvolution_dirichlet_mds]]。
- **配套 feature 页**：[[aged_alveolar_macrophage_gpnmb_spp1_ear_loss]]（本态 program 级描述：125 DE genes、`Ear` 撤退 × 修复获得的双向性、`Cebpb` 候选驱动）、[[lung_inflammaging_il6_il1b_tnf_ifng_axis]]、[[aging_transcriptional_noise_increase]]、[[ambient_scgb1a1_soup_filtering_protocol]]。
- **同批衰老态页**：[[at2_aged_high_cholesterol_lipid_loaded]]（AT2）、[[at2_lipofibroblast_cholesterol_coaging_axis]]（AT2–lipofibroblast 共衰）、[[aged_airway_ciliated_club_ratio_shift]]、[[aging_mhc1_upregulation_epithelial_flow_validated]]、[[aged_lung_matrisome_remodeling_32_proteins]]、[[collagen_iv_mrna_protein_decoupling_aging]]。
- **粒度与 `parent` 说明**：`granularity: cell_state`，`parent: alveolar_macrophage_cd69_resident` —— 该母页为**肺驻留 AM 的定义页**，本页是其**年龄获得态**子页（**借用**母页表达「AM 身份的年龄变异版本」，`parent` 指向 `cell_identity` 而非 context，符合契约）。`cl_id: CL:0000583`（alveolar macrophage）作**宽带本体锚点**，**不表示本态有独立本体项**。
- **跨物种 parent 借用声明**：母页 [[alveolar_macrophage_cd69_resident]] 建自**人**肺图谱（Travaglini 2020）；本页证据来自**小鼠**。借用以表达「AM 身份的年龄变异版本」，**不表示已建立人–鼠状态对应**；人鼠同源 marker 差异见 [[human_lung_types_mouse_evolution_divergence]]。
- **跨文献张力（已登记）**：本页与肝 LAM / 瘢痕 SAMΦ / 肿瘤 TAM 共享 `GPNMB`/`SPP1` 程序但**分属不同器官与语境**；已按「两说并存、按器官+语境锚定」写入 `contradictions.md`（条目「`GPNMB+ SPP1+` 巨噬程序：衰老 AM vs 肝 LAM / 瘢痕 SAMΦ」）。**禁止**跨器官合并为同一 `cell_state`，亦**禁止**以 `GPNMB/SPP1` 单程序判型。
- **数据与代码**：`theislab.github.io/LungAgingAtlas`；蛋白组数据 PRIDE **PXD012307**（MaxQuant 1.4.3.20）。
- **待补**：① `Ear1`/`Ear2` 与 `Mfge8` 的蛋白层定量（IHC/流式）；② **流感/病毒攻击下的老龄 AM 功能实验**（这是「抗病毒储备丧失」的唯一直接检验）；③ `Cebpb` 髓系特异敲除的年龄 AM 表型；④ 第三时间点（如 12 mo / 30 mo）以判定阈值性；⑤ 性别分层（当前无性别轴读数）；⑥ 人肺衰老 AM 的对应验证（本页不得外推）。