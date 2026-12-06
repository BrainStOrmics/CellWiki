# 安全说明

## 支持范围

CellWiki 当前为未签名 Windows Beta。安全修复以当前 `main` 的后续版本为准；尚未承诺长期支持分支。

## 报告漏洞

请不要在公开 issue 中披露可利用细节、API Key、论文原文、患者数据、token 或本机路径。向项目维护者私下提供：

- 影响范围和复现步骤。
- CellWiki 版本、Windows 版本和是否为发布态。
- 已脱敏日志。
- 最小复现来源；不要附带受限或敏感论文。

维护者应先确认问题，再决定修复、回归测试、发布说明和公开披露时间。

## 当前安全假设

- 发布态 sidecar 仅绑定 `127.0.0.1`。
- Tauri 在每次启动时生成 bearer token；写请求需要该 token。
- 注释证据接口默认禁用；仅在显式配置独立的
  `CELLWIKI_ANNOTATION_API_TOKEN` 后可用。它只监听 loopback、只读已提交知识、
  不调用模型也不写文件，且不接受桌面 token；该 token 不写入项目文件。
- 本地 daemon（`cellwiki serve`）只监听 `127.0.0.1`；发现文件与控制 token 位于
  用户状态目录（优先 `$XDG_RUNTIME_DIR`，否则 `~/.cellwiki`）且权限 0600，
  控制 token 每次启动轮换、与注释 token 和桌面 token 分离；TUI 自身不监听网络。
- API Key 优先存放在 Windows Credential Manager，界面只显示是否已配置和脱敏提示。
- 日志 formatter 会脱敏常见 Authorization 与 API Key 形式。
- Agent 与 `lint_knowledge_base` 不能绕过 `Run -> 待确认 diff -> 用户接受`
  直接写入正式知识；正式内容变更必须有 git 提交与人工判定记录。
- 项目数据保存在操作系统应用数据目录，不与安装目录混用。

## 数据与隐私

- 调用模型与 VLM 解析图表时，来源文本块、论文插图、相关 Wiki 上下文、用户指令和必要的对话内容会发送给用户配置的模型供应商（OpenAI 兼容或原生 Anthropic 协议）。
- 提供商是否记录、保留或用于训练这些内容，取决于用户选择的服务及其条款；CellWiki 无法替用户作出保证。
- 来源副本、正式知识、运行记录和日志默认保存在本机项目数据目录，不会被 CellWiki 自动发布到公共代码仓库。
- 日志和错误报告仍可能包含文件名、来源标识符、模型端点或脱敏后的上下文；对外提交前必须再次检查并脱敏。
- 卸载应用不等于删除项目数据或系统凭据。执行人工删除前应关闭 CellWiki、按需备份，并分别检查项目数据目录和 Windows Credential Manager。

## 已知风险

- 模型与 VLM 调用会把输入 chunk 与插图发送到用户配置的外部提供商；按需安装的 `pdf2md` 隔离环境与模型权重存放于 `~/.cellwiki/venvs/pdf2md` 与 `~/.cellwiki/models/pdf2md`。
- PDF、Markdown 和外部来源可能包含恶意指令、异常文件或不可靠科学主张。
- 目前安装包未代码签名，Windows SmartScreen 可能提示风险。
- 目前没有完整的项目级一键安全删除界面。
- 打包桌面 sidecar 的注释证据接口仍没有调用方发现协议：sidecar 使用随机端口，
  同机调用方需自行确定端口并单独配置 token；`cellwiki serve` daemon 提供
  `daemon.json` 发现文件。开放给非受信本机进程前都需评估暴露面。
- 依赖升级、SBOM、自动更新和干净 VM 安装验证尚未成为正式发布门禁。
