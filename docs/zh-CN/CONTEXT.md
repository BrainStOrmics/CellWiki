# CellWiki Domain Context

本文件定义产品领域的术语与不变式，是领域模型与测试的入口。实现模块、测试与
架构决策以本文档为准。代码或测试与本文档冲突时必须停止并报告，而不是静默改写。

## 术语表

- **工作目录（workspace）**：用户选定并交给 CellWiki 管理的知识库目录。选定后
  CellWiki 自动 `git init` 并创建 `wiki/`、`raw/`、六个根级 md、`.gitignore` 与
  默认 `schema.md`（首次初始化时补齐，不覆盖用户已有契约，也不在已初始化工作区中静默恢复已删除的 `schema.md`）；它是 Agent 的
  唯一操作域，所有路径解析必须落在其中。
- **raw/**：论文等原始资料目录，用户与 Agent 均可读写。`raw/<source_id>/` 实行文本/元数据入 Git、二进制留本地分层：`meta.json`（含 `source_pdf_sha256`、`converter`、DOI/质检摘要等）与 `*_complete.md` / `*.extracted.txt` 纳入 Git；原始 `.pdf` 与转换提取图块 `images/`（及图片文件）留在本地供预览但由 `.gitignore` 排除；转换中间产物隔离在 `data/runtime/conversions/<source_id>/`。
- **wiki/**：Agent 维护的知识条目目录（`cell_identities/`、`contexts/`、`features/`、`assays/`）。
- **根级文件**：
  - `index.md`：Agent 维护导航正文；统计由系统重建注入。
  - `contradictions.md`：Agent 维护矛盾台账。
  - `overview.md`、`statistics.md`、`lineage_tree.md`、`feature_index.json`：系统确定性重建，Agent 不可手写。
  - `log.md`、`audit_report.md`：系统 append-only，Agent 不可写。
  - `.gitignore`：系统初始化创建的运行时产物与本机配置边界（忽略 `data/runtime/`、
    `.cellwiki/`、`.env`、`.env.*`，以及 `raw/**/*.pdf`、`raw/**/*.png`、`raw/**/*.jpg`、
    `raw/**/*.jpeg`、`raw/**/*.webp`、`raw/**/*.tiff`、`raw/**/images/`）；已存在则原样保留、
    不改写。它不是四个系统维护文件之一，Agent 可读写。之所以由系统创建：运行库与检查点里是
    消息正文和工具输出原文，而不变式 2 规定历史永不改写，一次误提交就无法撤回；`raw/` 二进制
    忽略规则防止大体积 PDF 与裁剪图片膨胀仓库历史。
- **Run**：桌面端一条消息触发的一次 Agent 执行。每个 run 有独立的迭代预算、
  超时、事件流、checkpoint 与终态；可以 unfinished 收尾并续跑。图状态键是 **run
  作用域**的 `{thread_id}::{run_id}`，所以同一会话里连续两个 run 不会
  读到对方的状态；checkpoint 无 TTL、无体积上限，只随线程删除级联回收。
  `resume`（"继续"）= 同一 run 回到 RUNNING、在自己的 checkpoint 上续跑，非新
  run；`retry` 仍是同一 run，但**先删掉该 run 的状态键**再从有界 transcript 重放
  ——两者不同义。
- **待确认 diff（审批单元）**：run 发布提交时系统生成的 git 差异审批单元，
  id 形如 `diff_<run_id>_<n>`；一个 run 可产生一串单元，**一行一次判定、不可
  回退**。接受 = 审计生效；拒绝 = 系统 revert **本单元**的 commit。单元边界 =
  判定而非发布：上一单元未判定时同一 run 重发布就地刷新该 pending 行。
  首单元基线 = `run.snapshot_commit`（retry 时重锚为重放段起点，resume 刻意
  不重锚以保住未判定工作与工程侧修复）；其后单元基线取"上一单元 head 与段
  起始快照中较新者"。删除会话时已判定单元的摘要以 tombstone
  （`pending_diff_tombstones` 表）留存。判定来源（自动/人工）随单元落库
  （`data.resolved_by`），删除会话时随 tombstone 留存。
- **审批**：用户对未判定审批单元的接受或拒绝；阻断式、一次一个。用户可在
  设置页开启**自动接受策略**：run 以 `succeeded` 或 `unfinished` 收尾后的
  发布由系统代发接受，`failed` 与其他终态不自动判定，仍留给人看。代判失败
  时单元保持未判定并留可操作 error 事件，人工作为兜底。
- **待审 diff 面板**：APP 侧边栏入口，展示当前未判定审批单元的 git 补丁并接受/拒绝；已判定单元以只读历史折叠区呈现。卡片主行是单元标题（见下），
  没有 LLM 标题的单元挂"未命名"徽章；详情栏给出一句话摘要与"重新生成标题"。
- **单元标题（unit title）**：审批单元的展示名与一句话摘要，发布后由系统用
  当前默认模型做一次性命名（≤30 字 / ≤200 字），或由面板"重新生成"触发。
  它是展示性元数据：写 `PendingDiff.data`，不参与判定、不进 `log.md` 与
  tombstone、不计入 run 用量，**永不作为审计依据**。命名失败或无可用模型时
  回退确定性标题（最新提交 subject → 会话标题 → 变更面 → run id），失败
  原因留在单元数据里。
- **查询 run**：只读且不产生 diff 的 run；Agent 直接读 md 回答，引用即文件路径。
- **会话（thread）**：点 `+` 或发出首条消息时登记的多轮对话身份，是 APP 历史
  列表的主体；一个会话含 0..N 个 run，零 run 会话同样可见、可回访。
- **会话标题（thread title）**：会话的用户可见标签。首个 run 收尾后由同一次
  命名服务用当前默认模型命名一次（幂等，此后不再改名）；未命名或命名失败时
  回退首条消息的确定性派生（折叠空白后截 40 字）或会话 ID 后缀，尚未开始的
  会话显示"新会话"占位。标题来源（`llm` / `derived`）随行落库，LLM 命名只对
  仍为确定性派生的会话触发。
- **lint_knowledge_base**：schema 驱动的确定性页面检查器（路径、frontmatter、
  Markdown 模板、受控词表、Evidence Tier、来源绑定与 wikilink），只报告不修复；
runtime 在 pending diff 前调用同一入口，旧页面在被本次 run 修改前不参与模板检查。
- **ask_user_question**：运行中向用户提问的工具，契约含 5+1 修订。
- **附件（attachment）**：用户上传到线程的 pdf/md/txt（单文件 <100MB、单次 <=20、
  每线程 <=500MB），仅作为线程临时 Agent 上下文，上传时服务端提取文本（PDF pdfplumber，
  v1 无 OCR），24h 兜底清理 + promote 即删。
- **附件清单（attachment manifest）**：run 启动时注入当前 Turn Context 的附件
  元数据与预览，模型据此决定读取哪些附件。
- **Turn Context**：当前 run 的 git status、打开页面元数据+大纲、选中文本、
  附件清单与 intent hint；作为当前 user 消息的尾部 context 注入，不再使用
  第二个 system message。
- **模型 transcript（model transcript）**：`agent_model_messages` 中按顺序追加的
  模型可见消息（user、run_context、assistant、tool_call、tool_result、
  compaction）；与 UI `agent_messages` 分离，是 v2 prompt 的唯一历史来源。
- **模型输入窗口（declared model input window）**：供应商模型条目的
  `maxInputTokens`（或临时环境变量 `OPENAI_MAX_INPUT_TOKENS`）；不按模型名、URL
  或历史成功请求推断。未声明时使用单一兜底 `262_144`（`256K`），实际有效窗口取
  `min(agent.contextMaxTokens, 声明窗口或 fallback)`，并记录来源
  `configured|fallback`。`agent.contextMaxTokens` 是全局/工作区上限，不得在模型
  未声明窗口时被显示成模型真实窗口；设置页与 TUI 提供
  `200K / 400K / 512K / 1M` 四档，保存后免重启、对下一次 run 生效（每个 run 启动
  时锁定一份不可变配置快照）。
- **prompt 消息组（message group）**：一条非 tool 消息及紧邻其后的全部
  `ToolMessage` 是不可拆分的压缩单元；assistant `tool_calls` 不得与其结果分离。
  保留尾部的切点只能落在完整消息组之前，尾部可以以 assistant 消息开始，但
  绝不能以孤立的 `ToolMessage` 开始。
- **compaction boundary**：最新一条 `kind=compaction` 的模型消息；prompt loader
  只加载该 boundary 及其后的消息，之前的记录保留用于审计但不进入当前 prompt。
- **上下文压缩事件**：`context_compaction_started` 与
  `context_compaction_completed` 持久化事件，供 Agent 时间线显示“正在压缩”
  和“已压缩”；事件带 `reason`（threshold/overflow）、`summary_source`
  （llm/deterministic/none）、`generation`、`summary_usage`、`pre_tokens`、
  `post_tokens`、`tail_tokens`、`retained_groups`、`boundary_type`、`forced`、
  `window_source` 与 `ptl_attempts`，仍不暴露摘要正文、保留尾部正文或 provider
  opaque item。
- **压缩预算与计量（compaction accounting）**：触发判定优先 provider 实测
  prompt token，固定估算兜底且计入 assistant `tool_calls` 参数 JSON；消息组代价
  按实测/估算比值（钳制 0.5–4.0）折算。压缩阈值 =
  `有效窗口 − 33_000`（摘要输出 20K + 缓冲 13K，绝对值，不随窗口缩放）。
  实际 retained 由
  `min(配置 retained, 阈值 − 20K 摘要输出 − 4K 安全缓冲)` 派生，因此 256K fallback
  窗口下阈值 `229_144`、retained `32_768`、摘要输入 `242_144`（若显式声明较小窗口如
  `65_536`，仍自动钳制至阈值 `32_536` / retained `8_536`，不会出现 retained 大于阈值）；
  摘要输入预算为有效窗口扣除摘要输出预算。以上阈值、retained、有效窗口和来源由
  `PromptCachePolicy` 单点解析，API/UI 不重复计算。
- **压缩决策者与写入者**：`CellWikiCompactionMiddleware` 是压缩**决策**的
  唯一所有者（每次模型调用前检查水位，run 内可多次压缩）；runtime 是模型
  转录的唯一**写入者**。达到阈值时先尝试批量 microcompact 最近 5 条之外的旧
  工具结果；若已降到阈值以下，只静默持久化内容替换，不创建 transcript epoch，
  也不调用摘要模型。仍需压缩时按完整消息组生成摘要；无可用 tail 时允许
  summary-only。摘要输入超限时按完整组丢弃最旧输入并有限重试；压缩后重新计量，
  仍超限时继续裁 tail group 或缩短摘要。受控摘要调用带 `cellwiki:summarizer`
  标签，不进旁白、最终回答、事件与转录。
- **工具输出剪枝（tool-output pruning）**：①写入时预览化——单条工具结果超过
  50,000 字符（或一轮合计超过 200,000 字符）时，全文落
  `data/runtime/tool-results/<run_id>/`，转录只留约 2,000 字符预览与取回路径，
  从第一次发送起生效；②冷点剪枝——run 开始距最近一次实际模型请求超过 60
  分钟时，把最近 5 条之外的旧结果替换为恒定占位符
  `[Old tool result content cleared]`；③压力 microcompact——run 内 watermark
  达到压缩阈值且至少有 20 条可清理结果时，先执行同一内容替换。三条路径都保护
  `ask_user_question`、跳过 ≤100 字符结果、保持消息数量/顺序/配对 ID，并不得
  频繁改写热缓存前缀。
- **promote**：用户经 ask_user_question 同意后，把附件提升为 `raw/<source_id>/` 正式源
  （原件 + 提取文本 + 含 `source_pdf_sha256` 与 `converter` 的 `meta.json`），登记
  `data/runtime/sources/<source_id>.json`；`promote_attachment` 仅对非忽略的文本/元数据文件
  （如 `meta.json`、`*.md`、`*.extracted.txt`、`*.csv`）执行 `git add` 并提交，不因 `.pdf`
  或 `images/` 被 `.gitignore` 排除而失败。
- **schema.md**：用户拥有的工作区页面契约（v3）；Agent 只读。lint 解析
  `yaml cellwiki-schema` 元数据块（四类页面 `cell_identity`/`context`/`feature`/`assay` 的 Frontmatter 规则与推荐章节），模板块为无隐藏指令注释的所见即所得范例。缺失或无效时不发布新的 `wiki/` 变更，不回退内置 schema。
- **工作区编辑（workspace edit）**：APP 对 md/txt 的受控修改，走合成 run 提交与
  pending diff 审批，不绕过“Run -> 待确认 diff -> 用户接受”。
- **系统维护 commit**：accept diff 后，系统把 overview/statistics 重建、index 统计注入与 log/audit 追加合并为一个确定性 commit（`chore(system): maintenance after run <id> (<verdict>)`），不在拒绝 revert 范围。
- **子 Agent 扩展点**：spec 注册表 + 独立工具白名单；v1 注册表为空。
- **应用根 / 工作区根**：应用根是代码仓库（含 .venv 与 frontend 工具链），固定由代码位置推断；工作区根是用户选择的知识库目录，桌面端持久化在 `~/.cellwiki/state.json` 的 `lastWorkspace`（可用进程环境变量 `PROJECT_ROOT` 覆写），未选择时回退应用根或打包默认项目目录。`wiki/`、`data/`、`raw/` 与 Agent 工作区都基于工作区根。
- **统一配置（settings.json）**：采用两层 JSON 配置 + 进程环境变量覆盖，桌面端、TUI 与本地 daemon 三端共用同一用户配置目录 `~/.cellwiki/`（可由 `CELLWIKI_CONFIG_DIR` 重定向）：
  - `~/.cellwiki/settings.json`（用户全局）：存放供应商目录（`providers`）、默认模型（`defaultModel`）、视觉转换模型（`vlmModel`）、转换器配置（`converters.pdf2md`，含 `useHfMirror`；支持 `CELLWIKI_PDF2MD_PYTHON` / `CELLWIKI_PDF2MD_PIPELINE` 环境变量覆盖，留空时走「自定义覆盖 > `~/.cellwiki/venvs/pdf2md` 受管 venv 与内置 `pdf2md_bundle/` > 未安装」三级自动发现）、文献检索配置（`research`：`unpaywallEmail`、`semanticScholarApiKeyEnv`、`defaultMaxResults`）、界面与编辑器偏好（`ui`）及全局默认运行/记忆策略；
  - `<workspace>/.cellwiki/settings.json`（可选工作区覆盖）：仅允许覆写策略与 `defaultModel`，严格禁止 `providers`、`ui`、`vlmModel`、`converters`、`research` 及任何明文 `apiKey`；整目录加入 `.gitignore` 并纳入 `path_guard` 的 Agent 禁区；
  - 密钥解析按 `provider_id` 跨库共享，优先级为 `apiKeyEnv` 进程环境变量 > 系统 Keyring（打包态）/ `~/.cellwiki/credentials.json`（非打包态） > 全局手写 inline `apiKey`；
  - 所有配置变更经 `SettingsStore` 热加载并在每次 run 启动时拍不可变快照，除切换工作区目录外一律免重启生效。
- **后台任务（`background_jobs`）与内置/受管 `pdf2md` Worker**：持久化在 `cellwiki.db` `background_jobs` 表的异步任务（`pdf2md` / `pdf2md_setup` / `literature_download`），独立于 Run 串行锁。`pdf2md` 转换脚本（`pipeline.py`、`retry_failures.py` 等）作为静态资源收编在 `src/cellwiki/converters/pdf2md_bundle/`（PyInstaller 打包态按指纹释放在 `~/.cellwiki/converters/pdf2md/`），主 `.venv` 与 Sidecar 绝不导入或打包 `docling`/`torch`/`figpanel`/`cv2`/`fitz`；运行时由 `Pdf2MdEnvironmentManager`（`cellwiki converter status|install|uninstall` 及设置页一键安装）在 `~/.cellwiki/venvs/pdf2md` 创建隔离 Python 3.12 环境（默认 CPU PyTorch，可选 CUDA / `hf-mirror.com`）与 `~/.cellwiki/models/pdf2md` 缓存。`pdf2md` 与 `pdf2md_setup` 共享 `max_workers=1` 池互斥调度，转换中间产物隔离在 `data/runtime/conversions/<source_id>/`；调度时动态生成 `0600` 临时 VLM 配置文件并在 `finally` 与启动清理中删除（未配 `vlmModel` 时回退 `pdf2md` 同目录 `config.yaml`）。服务重启时依据 `run_manifest.json` 自动恢复中断的 `pdf2md` 任务，`pdf2md_setup` 标 `failed` 待重装；`quality_report.json` 检出坏 panel 时自动执行 1 次 `retry_failures.py`，仍存在坏 panel 时置 `partial_failed` 暂停发布，由用户或 Agent 显式触发重试或强制发布（`publish_partial`）。纯后台任务仅原子发布产物与更新 `data/runtime/sources/<source_id>.json`，不自行执行 `git commit` 与活跃 Run 争抢 `.git/index.lock`。
- **WAITING_JOB（零 token 挂起等待）**：Run 调用 `wait=True` 的后台任务工具时进入的挂起态（在 `AgentRun` 记录 `waiting_job_id`，与 `WAITING_CONFIRMATION` 同属活动/串行占用态）。挂起复用 `checkpoints.sqlite` 并释放模型连接与流式空闲看门狗，不累计 `model_calls` 与 `elapsed_seconds`。绑定的后台任务进入终态（`succeeded` / `partial_failed` / `failed`）时，运行时在串行锁保护下自动唤醒该 checkpoint 续跑；用户亦可随时经 `/detach` 或「转为后台继续聊」立即解除等待并恢复对话，后台任务继续运行不中断。停止 `WAITING_JOB` 态的 Run 落入 `unfinished` 且不破坏正在运行的后台任务。
- **Agent 工具面与条件研究工具**：单一事实源位于 `src/cellwiki/domain/agent_tools.py`，由边界中间件 allowlist 唯一强制执行。基础工具共 14 个（含 `convert_source_to_markdown` 与 `background_jobs`）；工作区记忆工具组仅在开启记忆时注册；外部文献研究工具组（`search_literature`、`acquire_literature`）仅在 `enableExternalResearch=true` 时注册，关闭时完全不进入请求工具面与提示词。检索聚合 Europe PMC / bioRxiv / medRxiv / Crossref 及可选 Unpaywall / Semantic Scholar；下载强制 HTTPS、DNS 与重定向私网/环回/保留 IP 拦截、`Content-Type`/`%PDF-` 魔数校验与 `<100MB` 体积上限，遇付费墙或非 OA 论文只返回元数据、摘要与手动上传指引，绝不绕过付费墙或验证码。
- **保留术语（品牌与兼容）**：CewiPilot、`WikiAgentContext`、
  `build_wiki_agent`、`cellwiki-agent`。
- **工作区记忆（workspace memory）**：工作区级的协作记忆，保存用户偏好、
  项目约定、操作经验与决策指针；跨线程可召回，默认关闭。Markdown 真相源位于
  `data/runtime/memory/`（`memory_summary.md` + `MEMORY.md` + 话题文件），
  候选与索引在 `cellwiki.db`。它不是知识权威：提供不了 Evidence Tier 1–4 需要的
  `raw/<paper_id>/` 绑定，也不能绕过待确认 diff。
- **记忆摘要（memory summary）**：`memory_summary.md` 截断后的注入结果，上限
  2,500 tokens。它只在"新线程第一次 run"注入一次，随该线程的 Turn Context 快照
  持久化；同线程后续 run 复用快照，不重读文件。
- **记忆候选（memory candidate）**：run 终态后由信号门 + 去抖窗口提取、尚未合并的
  记忆条目；用户明确 remember/forget/correct 时写出的 append-only note 也落在
  候选队列里，由单写方合并消费。

## 不变式

1. 知识库是 git 承载的 md 工作区；正式内容变更只能经 `Run -> 待确认 diff ->
   用户接受`（或用户显式授权策略下的系统代判）。
2. git 历史永不改写；撤销只用 revert；禁止 `reset --hard` / `clean` / `rm` /
   `rebase` / `amend` / `push` / `fetch` / `checkout --`。
3. Agent 可读写整个工作目录；`.git/` 与 `.cellwiki/` 为路径守卫禁区，不可读写；`schema.md`、`log.md` 与 `audit_report.md` 只读，`overview.md`、`statistics.md`、`lineage_tree.md` 与 `feature_index.json` 系统重建。
4. run 严格串行：同一时刻最多一个进行中的 run 与一个未判定审批单元。
5. 查询 run 只读、不产生 diff。
6. lint 门禁：run 结束对本次变更页面按工作区 schema v3 执行极简确定性 lint：
   L0 仅守 Frontmatter 合法性、路径与 id 一致性、有效内置 `cl_id`（或 `null`）及 `[rN]` / `## References` 引用元数据完整性；允许正文自由扩展小节与软 `[[wikilink]]`（缺失推荐章节、软链接、未落正文 `core_signature` 归 L1 警告不阻断）。L0 失败不发布待确认 diff、不撤销已有 commit，run 落 unfinished 供继续修复。未修改的历史页面不参与检查。
7. 中断态 = `unfinished`：预算或时长耗尽、崩溃/重启恢复、以及**用户主动停止**都落
   这里，commit 保留、可续；"继续" = 同一 run 回到 RUNNING、从该 run 的 checkpoint
   续跑并继承剩余预算。
   `cancelled` 只表示"放弃一个已中断的 run"，不是停止的落点，因此停止不等于释放
   工作区（见不变量 4）。审批单元边界 = 判定而非发布（见术语"待确认 diff"）。
8. 内容归 Agent、派生与门禁归系统、人工负责接受/拒绝 diff（代判须由用户
   显式授权，判定来源可辨）。
9. 品牌与兼容术语不随重构改名。
10. 系统维护文件（`overview.md`/`statistics.md`/`lineage_tree.md`/`feature_index.json` 系统重建，`log.md`/`audit_report.md` append-only）只在 run 判定事件由系统维护；accept 后合并为系统维护 commit 提交；Agent 工具对系统维护文件的写操作一律拒绝。
11. 工作区记忆不进入正式知识的 git 与审批路径：它写在 `data/runtime/memory/`，
    不受 pending diff 管辖，也不能作为页面 claim 的证据。用户手动编辑过的记忆条目
    优先于自动合并，`consolidation` 只能追加或跳过，除非用户显式放行该条。
