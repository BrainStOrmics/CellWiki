# CellWiki 页面契约（v3）

> 本文件是工作区唯一的页面契约与模板规范（用户拥有，Agent 只读）。
> `lint` 只解析下方的 `yaml cellwiki-schema` 块，并对 Frontmatter、路径一致性与 `[rN]` 引用完整性执行极简 L0 门禁。
> 正文模板为所见即所得的范例（**无任何隐藏指令注释**）：允许自由追加自定义小节（如 `## Annotation Pitfalls`），允许软 `[[wikilink]]`（目标页尚未建立仅报 L1 提示）。
>
> CellWiki 初始化新知识库工作区时会自动在根目录生成本默认契约（已有 `schema.md` 时不覆盖）；你可按需自定义。缺少或无效时门禁会拦截新页面发布，只读查询不受影响。

```yaml cellwiki-schema
schema_version: 3
pages:
  cell_identity:
    path: wiki/cell_identities/{id}.md
    identity: id
    recommended_sections: [Contexts, Distinguishing, References, Notes]
    frontmatter:
      required:
        id:
          type: string
          pattern: '^[a-z0-9_]+$'
        type:
          type: string
          const: cell_identity
        granularity:
          type: string
          enum: [lineage, cell_type, cell_state]
        title:
          type: string
      optional:
        aliases:
          type: list
        cl_id:
          type: string
          nullable: true
        parent:
          type: string
          nullable: true
        confused_with:
          type: list
        core_signature:
          type: mapping

  context:
    path: wiki/contexts/{id}.md
    identity: id
    recommended_sections: [Spatial Compartments, Cell Roster, Annotation Pitfalls, References, Notes]
    frontmatter:
      required:
        id:
          type: string
          pattern: '^[a-z0-9_]+$'
        type:
          type: string
          const: context
        title:
          type: string
        species:
          type: string
        tissue:
          type: string
      optional:
        uberon_id:
          type: string
          nullable: true
        aliases:
          type: list
        conditions:
          type: list

  feature:
    path: wiki/features/{id}.md
    identity: id
    recommended_sections: [Composition / Mapping, Cross-modal Behavior, Specificity & Pitfalls, References, Notes]
    frontmatter:
      required:
        id:
          type: string
          pattern: '^[a-z0-9_]+$'
        type:
          type: string
          const: feature
        feature_kind:
          type: string
          enum: [gene, protein, motif_region, program, spatial_niche]
        title:
          type: string
        modalities:
          type: list
          min_length: 1
      optional:
        aliases:
          type: list
        key_cells:
          type: list

  assay:
    path: wiki/assays/{id}.md
    identity: id
    recommended_sections: [Detection Biases, QC & Artifact Signals, Cross-modal Alignment, References, Notes]
    frontmatter:
      required:
        id:
          type: string
          pattern: '^[a-z0-9_]+$'
        type:
          type: string
          const: assay
        title:
          type: string
        modality:
          type: string
          enum: [rna, protein, chromatin, spatial, multiome, repertoire]
      optional:
        aliases:
          type: list
```

## 公共规范（四类页面共用）

1. **单一真相源与建页铁律**
   - `cell_identity`：细胞身份与多组学特征/鉴别逻辑的唯一真相源；大谱系只写共性门控 + 子类索引，组织特化亚型与独立状态单建页。`id` 须用跨论文通用的生物学规范名（去除单篇论文的聚类编号前缀如 `s02_`/`m08_`/`t14_`，原论文聚类标签收入 `aliases`）。
   - `context`：按 `{species}_{tissue}` 单文件粒度整合组织与生理/疾病/发育态，只写空间分区、候选细胞先验池（Prior Roster）与群体变化 Delta，**绝不抄写单细胞 marker 表**；`## Cell Roster` 与 `## Spatial Compartments` 中的细胞实体须使用 `[[cell_identity_id]]` 双链。
   - `feature`：**按需建页**，仅用于 ① 多基因/多特征 Program 或空间生态位，② 存在跨模态解耦、异构体/抗体对应或高混淆坑点的分子；普通单基因 marker 一律不建页。
   - `assay`：多组学平台/Panel 系统偏差与 QC 伪影手册（全库约 10–15 篇高复用静态卡）。
2. **`core_signature` 忠实度与排序铁律**：仅收录 3–8 个核心门控，**高特异性亚型/状态标志排前、泛谱系门控排后**，且**必须在本页正文 `## Contexts` 中有明确引用支撑，严禁脱离文献常识外推补全**（未出现在正文中的项将触发 L1 `ungrounded_core_signature` 警告）。
3. **行内特征微语法**：
   - 极性前缀：`+`（阳性）、`-`（阴性排除）、`hi:`（高表达）、`lo:`（低表达）；
   - 非基因前缀（普通基因/蛋白不加前缀）：`motif:`、`open:`、`prog:`、`niche:`、`near:`（如 `near:[[cell_id]]`）、`tcr:` / `bcr:`；
   - 物种大小写：在各自 `### Species · Tissue (Condition)  <!-- 细分亚状态用 Primary / Substate，如 PDAC / high-NI -->` 小节内按该物种标准大小写书写（如人 `FOXP3`、鼠 `Foxp3`）；
   - 单跳继承：次级上下文可用 `*inherits <baseline>*` 写增量，**严格限最多 1 跳**。
4. **`## References` 与三源权重规范**（页内短 ID `r1, r2...` **Append-only 只增不重排**，正文中以 `[r1]` 或 `[r1,r3]` 引用）：
   - **期刊论文（标准 APA 完整引文）**：
     `- [r1] Author, A., & Author, B. (YYYY). Full title. Journal, Vol(Issue), Pages. | year: YYYY | if: XX | weight: YY`
     权重公式：`weight = max(α·if - β·(current_year - year), 0)`（默认 `α=1, β=1`）；预印本（bioRxiv 等）或无 IF 期刊记 `if: na | weight: 1`。
   - **网页信息**：`- [r2] https://... | year: na | if: na | weight: 20`
   - **本地非期刊一手资料**：`- [r3] /abs/path/to/file.ext | year: na | if: na | weight: 40`

---

## 增量合页与冲突规则

多篇文献顺序入库时必须遵循以下 6 条规则（避免重复建页、引用断链与上帝页膨胀）：

1. **先查后建（Entity Deduplication）**：新建 `cell_identity` / `assay` / `feature` 前，先核对工作区现有目录与 `lineage_tree.md`；生物学等价实体一律 `UPDATE` 复用已有 `id`（把新论文的簇名记入 `aliases`），严禁为同一细胞或平台新建兄弟重复页。
2. **`[rN]` 只增不改（Append-only References）**：更新已有页面时，严禁删除、修改或重排既有 `[r1]..[rK]` 及其正文引用；新文献追加为下一顺位 `[r(K+1)]`。
3. **上下文槽位严格分工**：`### Species · Tissue (Condition)` 第二槽位只填**解剖组织/器官**（如 `Pancreas`、`Lung`、`PBMC`、`Pan-cancer`），**禁止**把疾病名（如 `PDAC`）填入 Tissue 槽；疾病与亚状态统一写入括号内，采用 `Primary / Substate` 格式（如 `### Human · Pancreas (PDAC / high-NI)`）。
4. **`parent` 谱系约束**：`cell_identity` 的 `parent` 必须指向另一个 `cell_identity`（谱系或上级细胞类型 `id`）或 `null`，**禁止**指向 `context` 页面。
5. **冲突双保留 + 台账登记**：若新文献与既有 `[r1]` 在 marker 极性、富集方向或功能程序上存在矛盾，**同时保留**双方陈述与各自 `[rN]`，并在工作区根 `contradictions.md` 登记矛盾点、对照轴差异与消解路径。
6. **页面篇幅与拆分**：单页优先控制在 ~220 行以内；当同一页累计超过 4 个显著分化亚状态时，拆分为独立的 `cell_state` 子页并用 `parent` 挂接。

---

## 页面模板范例

```markdown cellwiki-template cell_identity
---
id: cd4_treg
type: cell_identity
granularity: cell_type
title: CD4+ Regulatory T Cell
aliases: [Treg, CD4+ Treg, Regulatory T cell]
cl_id: CL:0000815
parent: cd4_t_cell
confused_with: [cd4_tconv_activated, tr1_cell]
core_signature:
  rna:       { pos: [CD3D, CD3E, CD4, FOXP3, IL2RA, IKZF2], lo: [IL7R], neg: [CD8A, CD8B] }
  protein:   { pos: [CD45, CD3, CD4, CD25], lo: [CD127] }
  chromatin: { motifs: [FOXP3, RUNX1], open: [FOXP3_CNS2] }
---

# CD4+ Regulatory T Cell

> 免疫抑制性 CD4+ T 细胞亚群；核心门控：`CD3+ CD4+ FOXP3+ IL2RA(CD25)hi IL7R(CD127)lo`。

## Contexts

### Homo sapiens · PBMC (normal)
- **RNA** (`scRNA`): +CD3D[r1], +CD3E[r1], +CD4[r1], +FOXP3[r1], +IL2RA[r1], +IKZF2[r1], +CTLA4[r2], lo:IL7R[r1], -CD8A[r2], -CD8B[r2]
- **Protein** (`CITE-seq`): +CD45[r2], +CD3[r2], +CD4[r2], hi:CD25[r2], lo:CD127[r2]
- **Chromatin** (`scATAC`): motif:FOXP3[r3], motif:RUNX1[r3], open:FOXP3_CNS2[r3]

### Homo sapiens · Lung (normal)
- **RNA** (`scRNA`): *inherits PBMC (normal)* + +CCR8[r4], +BATF[r4]
- **RNA** (`snRNA` diff): 核内 FOXP3 易 dropout，优先依赖 +IKZF2[r4], +IL2RA[r4]
- **Spatial** (`Xenium/Visium`): niche:bronchus_associated_lymphoid_tissue[r4]

### Homo sapiens · Lung (LUAD)
- **RNA** (`scRNA`): *inherits Lung (normal)* + +TNFRSF9[r1], +LAYN[r1], hi:TIGIT[r1]

## Distinguishing

- **vs [[cd4_tconv_activated]]**: 人类活化常规 CD4 T 可短暂上调 `FOXP3`/`IL2RA`；优先用 `scATAC` 的 `open:FOXP3_CNS2`[r3] 或持久 `lo:IL7R/CD127` + `+IKZF2`[r1] 区分。
- **vs [[tr1_cell]]**: Tr1 为 `-FOXP3`、`+IL10`、`+LAG3`、`+ITGA2`[r1]。

## References

- [r1] Zheng, L., Qin, S., Si, W., Wang, A., Xing, B., Gao, R., ... & Zhang, Z. (2021). Pan-cancer single-cell landscape of tumor-infiltrating T cells. Science, 374(6574), abe6474. | year: 2021 | if: 44.7 | weight: 40.7
- [r2] https://www.proteinatlas.org/ENSG00000049768-FOXP3 | year: na | if: na | weight: 20
- [r3] /home/xinqi/notes/lung_treg_gating_2026.md | year: na | if: na | weight: 40
- [r4] Author, A. (2025). Example preprint title. bioRxiv. | year: 2025 | if: na | weight: 1

## Notes

- **跨模态解耦**：`CD4` 在 10x 3' scRNA-seq 中 dropout 高，但蛋白信号稳健。
```

```markdown cellwiki-template context
---
id: human_lung
type: context
title: Human Lung
species: Homo sapiens
tissue: Lung
uberon_id: UBERON:0002048
aliases: [HLCA]
conditions: [normal, luad]
---

# Human Lung

> 人类肺组织多组学细胞注释先验池，覆盖正常稳态及肺腺癌（LUAD）主要重塑群体。

## Spatial Compartments

- **Alveolar parenchyma**: [[at1_cell]], [[at2_cell]], [[alveolar_macrophage]] [r1]
- **BALT / Peribronchial niche**: [[cd4_treg]], [[b_cell]], [[plasma_cell]] [r1]

## Cell Roster

### normal
- **Epithelial**: [[at1_cell]] (fragile in scRNA), [[at2_cell]], [[basal_cell]], [[ionocyte]] (rare) [r1]
- **Immune**: [[alveolar_macrophage]], [[cd4_t_cell]], [[cd4_treg]], [[cd8_t_cell]], [[nk_cell]] [r1]

### LUAD
- **Expanded / Emergent**: [[spp1_macrophage]], [[cd8_exhausted_t]], [[cd4_treg]] (TNFRSF9+) [r1]
- **Depleted / Remodeled**: [[at1_cell]] 显著减少；[[alveolar_macrophage]] 向 [[tumor_associated_macrophage]] 重编程 [r1]

## Annotation Pitfalls

- **AT1 捕获偏置**：[[at1_cell]] 体积大且脆弱，常规酶解 scRNA-seq 易丢失，snRNA-seq 中比例更高（见 [[snrna_seq]]）[r1]。

## References

- [r1] Sikkema, L., Ramírez-Suástegui, C., Strobl, D. C., Gillett, T. E., Zappia, L., Madissoon, E., ... & Theis, F. J. (2023). An integrated cell atlas of the lung in health and disease. Nature Medicine, 29(6), 1563-1577. | year: 2023 | if: 58.7 | weight: 56.7

## Notes

- 胎儿肺暂未录入。
```

```markdown cellwiki-template feature
---
id: cd45_isoforms
type: feature
feature_kind: protein
title: CD45 Isoforms (CD45RA / CD45RO)
aliases: [PTPRC, CD45, CD45RA, CD45RO]
modalities: [rna, protein]
key_cells: [cd4_naive_t, cd4_memory_t, cd8_temra]
---

# CD45 Isoforms (CD45RA / CD45RO)

> 区分 Naive 与 Memory T 细胞的核心表面蛋白异构体；典型 RNA-蛋白能力解耦特征。

## Composition / Mapping

- `CD45RA` 与 `CD45RO` 均由 `PTPRC` 可变剪接产生[r1]。

## Cross-modal Behavior

- **RNA (`10x 3' / 5' scRNA`)**：标准短读长定量只能给出 `PTPRC` 总表达量，无法分辨异构体[r1]。
- **Protein (`CITE-seq / FACS`)**：表位抗体可稳定区分 `CD45RA` 与 `CD45RO`[r1]。

## Specificity & Pitfalls

- **TEMRA 陷阱**：[[cd8_temra]] 会重新高表达 `CD45RA+`，不可仅凭 `CD45RA+` 判为 Naive T，须联合 `-CCR7`, `-SELL`, `+GZMB` 排除[r1]。

## References

- [r1] Hao, Y., Hao, S., Andersen-Nissen, E., Mauck, W. M., Zheng, S., Butler, A., ... & Satija, R. (2021). Integrated analysis of multimodal single-cell data. Cell, 184(13), 3573-3587. | year: 2021 | if: 45.5 | weight: 41.5

## Notes

- 纯 10x 3' scRNA-seq 改用 `CCR7/SELL/TCF7` 与 `S100A4/ANXA1/IL7R` 组合替代。
```

```markdown cellwiki-template assay
---
id: snrna_seq
type: assay
title: Single-nucleus RNA-seq (snRNA-seq)
modality: rna
aliases: [snRNA, Single-nucleus RNA sequencing]
---

# Single-nucleus RNA-seq (snRNA-seq)

> 对细胞核内 pre-mRNA 与核内 RNA 测序，适用于冷冻组织及大体积/脆弱细胞。

## Detection Biases

- **核内富集**：富集长非编码 RNA（`MALAT1`, `NEAT1`）与长内含子基因，比对须开启 include-introns[r1]。
- **胞浆缺失**：线粒体、核糖体及部分胞浆短寿命免疫 mRNA 检出显著低于 scRNA-seq[r1]。

## QC & Artifact Signals

- **线粒体阈值更严**：正常细胞核线粒体比例通常极低（常 < 1%–5%）[r1]。

## Cross-modal Alignment

- 套用 scRNA-seq 标准注释 snRNA-seq 时，经典胞浆 marker 缺失不应直接作阴性排除，优先查对应 `cell_identity` 页的 `snRNA diff`[r1]。

## References

- [r1] Slyper, M., Porter, C. B. M., Ashenberg, O., Waldman, J., Drokhlyansky, E., Wakiro, I., ... & Regev, A. (2020). A single-cell and single-nucleus RNA-Seq toolbox for fresh and frozen human tumors. Nature Medicine, 26(5), 792-802. | year: 2020 | if: 58.7 | weight: 53.7

## Notes

- 与 `10x Multiome` 的 RNA 模态共享上述偏置规律。
```
