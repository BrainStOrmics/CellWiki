export type Page = { page_id: string; title?: string; path?: string };

export type PageDetail = {
  page_id: string;
  frontmatter: Record<string, unknown>;
  markdown: string;
};

export type Citation = {
  page_id?: string | null;
  source_id?: string | null;
  locator?: string | null;
  evidence_id?: string | null;
  attachment_id?: string | null;
  original_name?: string | null;
  section_locator?: string | null;
  type?: "thread_attachment" | null;
};

export type AgentAnswer = {
  answer: string;
  citations: Citation[];
  confidence: "low" | "medium" | "high";
  declared_confidence?: "low" | "medium" | "high" | null;
  missing_evidence: string[];
  verification_level?: "evidence" | "page" | "unvalidated";
  knowledge_scope?: "formal" | "general" | "attachment" | "unvalidated";
  knowledge_version?: string | null;
  validation_issues?: ValidationIssue[];
  validation_warnings?: string[];
};

export type ValidationIssue = {
  code:
    | "missing_citation"
    | "unread_page"
    | "version_mismatch"
    | "source_mismatch"
    | "locator_missing"
    | "unsupported_evidence_id";
  message: string;
  page_id?: string | null;
  source_id?: string | null;
  locator?: string | null;
};

export type AgentAttachmentReference = {
  attachment_id: string;
  original_name?: string;
  media_type?: string;
  content_hash?: string;
  size_bytes?: number;
};

export type AgentMessage = {
  message_id: string;
  thread_id: string;
  run_id: string;
  sequence: number;
  role: "user" | "assistant";
  content: string;
  data: Record<string, unknown>;
  created_at: string;
};

export type AgentProcessPhase = "running" | "completed" | "failed" | "cancelled";

export type AgentProcessStep = {
  event_id: string;
  run_id: string;
  thread_id: string;
  sequence: number;
  type: AgentEventType;
  message: string;
  progress?: number | null;
  data: Record<string, unknown>;
  created_at: string;
  phase: AgentProcessPhase;
};

export type ChatMessage = {
  role: "user" | "agent";
  text: string;
  attachments?: AgentAttachmentReference[];
  meta?: string;
  citations?: Citation[];
  confidence?: "low" | "medium" | "high";
  declaredConfidence?: "low" | "medium" | "high" | null;
  verificationLevel?: "evidence" | "page" | "unvalidated";
  knowledgeScope?: "formal" | "general" | "attachment" | "unvalidated";
  validationIssues?: ValidationIssue[];
  missingEvidence?: string[];
  process?: AgentProcessStep[];
  reasoning?: string;
  timeline?: AgentTimelineNode[];
  runId?: string;
  runStatus?: AgentRunStatus;
  waitingJob?: WaitingJobState | null;
  streaming?: boolean;
  /** 提问时刻 / 回答定局时刻（ISO）。提问来自消息行，回答来自终态事件。 */
  at?: string;
  /** 每段流的用量。只喂给 AgentRunDiagnostics，
   *  绝不进聊天气泡的 text / timeline。 */
  usageSegments?: AgentUsageSegment[];
  /** 消息附带的快捷入口（如待审 Diff 拦截时直达审批面板）。 */
  action?: "open_diff";
};

export type AgentTimelineStatusTone = "info" | "success" | "warning" | "danger";

/** Bounded whitelisted tool-argument projection carried on tool_started events. */
export type AgentToolArgsDisplay = {
  title?: string;
  command?: string;
  path?: string;
  pattern?: string;
  args?: string[];
  [key: string]: unknown;
};

/** Head+tail bounded tool-output preview carried on tool_completed events. */
export type AgentToolResultPreview = {
  head: string;
  tail: string;
  total_chars: number;
  total_lines?: number;
  truncated: boolean;
  kind: "text" | "error" | "results";
  count?: number;
  /** lint_knowledge_base 的结论摘要：报告本体总被截断，结论单独摘出。 */
  summary?: {
    status: string;
    page_count: number;
    error_count: number;
    warning_count: number;
  };
};

export type AgentToolEditDiffLine = {
  kind: "context" | "removed" | "added" | "gap";
  text: string;
  old_no?: number | null;
  new_no?: number | null;
  count?: number;
};

/** edit_file 的真行级 diff，独立有界字段，带截断标记。 */
export type AgentToolEditDiff = {
  lines: AgentToolEditDiffLine[];
  removed: number;
  added: number;
  truncated: boolean;
};

export type AgentTimelineNode =
  | { kind: "context"; label: string; detail?: string }
  | { kind: "thinking"; text: string }
  | {
      kind: "tool";
      phase: AgentProcessPhase;
      toolName: string;
      summary: string;
      step: AgentProcessStep;
      argsDisplay?: AgentToolArgsDisplay;
      resultPreview?: AgentToolResultPreview;
      /** edit_file 的真行级 diff（独立有界字段，带截断标记）。 */
      editDiff?: AgentToolEditDiff;
    }
  | {
      kind: "status";
      tone: AgentTimelineStatusTone;
      label: string;
      details?: string[];
      step?: AgentProcessStep;
      /** 上下文压缩这类"系统记事"行：渲染成文档图标而不是状态点（对齐参考稿）。 */
      glyph?: "document";
    }
  | { kind: "text"; text: string };

export type AgentRunStatus =
  | "queued"
  | "running"
  | "waiting_confirmation"
  | "waiting_job"
  | "waiting_approval"
  | "applying"
  | "verifying"
  | "succeeded"
  | "rejected"
  | "failed"
  | "retrying"
  | "cancelling"
  | "unfinished"
  | "cancelled";

export type AgentRun = {
  run_id: string;
  thread_id: string;
  project_id: string;
  attachment_ids?: string[];
  source_id?: string | null;
  page_id?: string | null;
  selected_text?: string | null;
  task_kind?: string;
  task_payload?: Record<string, unknown>;
  model_role?: string;
  model_name?: string;
  model_provider_id?: string;
  status: AgentRunStatus;
  waiting_job_id?: string | null;
  finished_at?: string | null;
  retry_count: number;
  retryable: boolean;
  cancellable: boolean;
  resumable: boolean;
  answer?: string;
  error_type?: string | null;
  error_message?: string | null;
  usage: {
    model_calls: number;
    input_tokens: number;
    output_tokens: number;
    cached_input_tokens?: number;
    cache_creation_input_tokens?: number;
    estimated_cost_usd: number;
    tool_calls: number;
    tool_calls_started?: number;
    tool_calls_completed?: number;
    tool_calls_failed?: number;
    tool_calls_cancelled?: number;
    elapsed_seconds: number;
  };
};

export type AttachmentRecord = {
  attachment_id: string;
  thread_id: string;
  original_name: string;
  media_type: string;
  size_bytes: number;
  content_hash: string;
  text_hash?: string | null;
  promoted_source_id?: string | null;
  created_at: string;
};

export type AgentEventType =
  | "run_status"
  | "message_delta"
  | "reasoning_delta"
  | "final_response"
  | "tool_started"
  | "tool_completed"
  | "tool_failed"
  | "subagent_started"
  | "subagent_completed"
  | "progress"
  | "context_compaction_started"
  | "context_compaction_completed"
  | "task_confirmation_required"
  | "job_wait_started"
  | "background_job_updated"
  | "review_required"
  | "changeset_ready"
  | "verification"
  | "usage_updated"
  | "error";

export type AgentEvent = {
  event_id: string;
  run_id: string;
  thread_id: string;
  sequence: number;
  type: AgentEventType;
  message: string;
  progress?: number | null;
  data: Record<string, unknown>;
  created_at: string;
};

export type AgentSpan = {
  span_id: string;
  run_id: string;
  kind: string;
  name: string;
  status: string;
  started_at: string;
  finished_at?: string | null;
  duration_ms?: number | null;
  input_tokens: number;
  output_tokens: number;
  cached_input_tokens?: number;
  cache_creation_input_tokens?: number;
  data: Record<string, unknown>;
};

/** 一段流结束时投递的用量（本段 + 累计）。 */
export type AgentUsageSegment = {
  event_id?: string;
  segment: AgentRun["usage"];
  cumulative: AgentRun["usage"];
};

export type AgentDiagnostics = {
  run_id: string;
  thread_id: string;
  status: AgentRunStatus;
  task_kind: string;
  model: string;
  model_role: string;
  error_type?: string | null;
  error_message?: string | null;
  usage: AgentRun["usage"];
  spans: AgentSpan[];
  thread_summary?: AgentThreadSummary;
  /** 该 run 的 checkpoint 标识、载体类型与 checkpoints.sqlite 体积。 */
  checkpoint?: {
    id: string | null;
    backend: string;
    file_bytes: number;
  };
};

export type AgentThreadSummary = {
  run_count: number;
  total_input_tokens: number;
  total_output_tokens: number;
  total_cached_input_tokens: number;
  avg_cache_hit_rate: number;
};

/**
 * 线程级上下文构成：总量 = 上一次模型调用的**输入 + 输出**（那条回答下一轮会被
 * 连同 prompt 一起重发），两者都是 provider 实测；分节是字符估算、按实测输入校准，
 * 所以分节只用来算**占比**；量与估算的差额由界面呈现为"其他"。
 */
export type AgentContextUsage = {
  thread_id: string;
  used_tokens: number;
  last_input_tokens: number;
  last_output_tokens: number;
  estimated_tokens: number;
  sections: {
    messages: number;
    injection: number;
    tools: number;
    system_prompt: number;
  };
  avg_cache_hit_rate: number;
  model_input_tokens: number;
  input_window_source: "configured" | "fallback";
  effective_context_limit: number;
  compaction_threshold: number;
  retained_tokens: number;
};

export type AgentThreadEntry = {
  thread_id: string;
  title: string | null;
  created_at: string;
  updated_at: string;
  run_count: number;
  latest_run_id: string | null;
  latest_status: AgentRunStatus | null;
};

export type BackgroundJobKind = "pdf2md" | "pdf2md_setup" | "literature_download";

export type BackgroundJobStatus =
  | "queued"
  | "running"
  | "partial_failed"
  | "succeeded"
  | "failed"
  | "cancelled";

export type BackgroundJobProgress = {
  stage: string;
  stage_index: number;
  stage_total: number;
  panels_done: number;
  panels_total: number;
  failed_panels: string[];
  message: string;
  percent: number;
};

export type BackgroundJob = {
  job_id: string;
  kind: BackgroundJobKind;
  status: BackgroundJobStatus;
  source_id?: string | null;
  thread_id?: string | null;
  run_id?: string | null;
  stage: string;
  progress: BackgroundJobProgress;
  manifest_path?: string | null;
  result: Record<string, unknown>;
  error_message?: string | null;
  resume: boolean;
  params: Record<string, unknown>;
  created_at: string;
  updated_at: string;
  started_at?: string | null;
  finished_at?: string | null;
};

export type BackgroundJobListResponse = {
  jobs: BackgroundJob[];
  count: number;
};

export type BackgroundJobEvent = {
  type: "background_job_updated";
  job_id: string;
  kind: BackgroundJobKind;
  status: BackgroundJobStatus;
  source_id?: string | null;
  thread_id?: string | null;
  run_id?: string | null;
  stage: string;
  progress: BackgroundJobProgress;
  error_message?: string | null;
  job?: BackgroundJob;
  timestamp?: string;
};

export type WaitingJobState = {
  job_id: string;
  source_id?: string | null;
  stage: string;
  status?: BackgroundJobStatus;
  progress?: BackgroundJobProgress;
  error_message?: string | null;
};

export type VlmModelRef = {
  provider_id: string;
  model_id: string;
};

export type Pdf2MdConverterSettings = {
  enabled: boolean;
  python_path: string;
  pipeline_path: string;
  retry_path: string;
  filter_size_kb: number;
  offline: boolean;
  use_hf_mirror?: boolean;
  timeout_seconds: number;
};

export type Pdf2MdEnvState = "not_installed" | "installing" | "ready" | "broken";

export type Pdf2MdEnvStatus = {
  state: Pdf2MdEnvState;
  managed_venv_dir: string;
  managed_python_path: string;
  managed_models_dir: string;
  bundled_pipeline_path: string;
  uv_available: boolean;
  uv_path?: string | null;
  disk_usage_bytes: number;
  device?: string | null;
  use_hf_mirror?: boolean;
  models_downloaded?: boolean;
  active_job_id?: string | null;
  active_job?: BackgroundJob | null;
  error?: string | null;
  resolved: {
    python_path: string;
    pipeline_path: string;
    retry_path: string;
    python_source: "custom" | "managed" | "none";
    pipeline_source: "custom" | "bundled" | "none";
    retry_source: "custom" | "bundled" | "inferred" | "none";
  };
};

export type ConvertersSettings = {
  pdf2md: Pdf2MdConverterSettings;
};

export type ResearchSettings = {
  unpaywall_email: string;
  semantic_scholar_api_key_env: string | null;
  default_max_results: number;
};

export type ConverterCheckItem = {
  ok: boolean;
  path: string;
  error?: string | null;
  inferred?: boolean;
};

export type ConverterTestResult = {
  ok: boolean;
  enabled: boolean;
  python_path: string;
  pipeline_path: string;
  retry_path: string;
  retry_inferred: boolean;
  python_source?: "custom" | "managed" | "none";
  pipeline_source?: "custom" | "bundled" | "none";
  checks: {
    python: ConverterCheckItem;
    pipeline: ConverterCheckItem;
    retry: ConverterCheckItem;
  };
  errors: string[];
  warnings: string[];
  message: string;
};

export type ConfigSource = "default" | "global" | "workspace" | "env";
export type SettingsScope = "global" | "workspace";
export type SecretSource = "env" | "system" | "credentials" | "inline" | "none";

export type AppSettingsLayer = {
  default_model?: string | null;
  vlm_model?: VlmModelRef | null;
  ui?: {
    language: "zh-CN" | "en";
    theme: string;
    editor: string;
  };
  auto_accept_pending_diffs?: boolean;
  enable_external_research?: boolean;
  log_level?: "DEBUG" | "INFO" | "WARNING" | "ERROR" | "CRITICAL";
  agent?: {
    context_max_tokens?: number;
    context_retained_tokens?: number;
    max_model_calls?: number;
    run_max_seconds?: number;
  };
  memory?: {
    enabled?: boolean;
    generate?: boolean;
    use?: boolean;
    auto_extract?: boolean;
    debounce_minutes?: number;
    min_idle_hours?: number;
    max_age_days?: number;
    max_threads_per_scan?: number;
    extract_concurrency?: number;
    daily_extractions?: number;
  };
  converters?: {
    pdf2md?: Partial<Pdf2MdConverterSettings>;
  };
  research?: Partial<ResearchSettings>;
};

export type AppSettingsUpdatePayload = {
  scope?: SettingsScope;
  reset_keys?: string[];
  default_model?: string | null;
  vlm_model?: VlmModelRef | null;
  log_level?: AppSettings["log_level"];
  app_language?: AppSettings["app_language"];
  ui_theme?: string;
  enable_external_research?: boolean;
  auto_accept_pending_diffs?: boolean;
  agent_context_max_tokens?: number;
  agent_memory_enabled?: boolean;
  agent_memory_generate?: boolean;
  agent_memory_use?: boolean;
  agent_memory_auto_extract?: boolean;
  agent_memory_debounce_minutes?: number;
  agent_memory_min_idle_hours?: number;
  agent_memory_max_age_days?: number;
  agent_memory_max_threads_per_scan?: number;
  agent_memory_extract_concurrency?: number;
  agent_memory_daily_extractions?: number;
  converters?: {
    pdf2md?: Partial<Pdf2MdConverterSettings>;
  };
  research?: Partial<ResearchSettings>;
};

export type AppSettings = {
  schema_version?: number;
  paths?: {
    config_dir: string;
    global_settings: string;
    workspace_settings?: string | null;
    credentials: string;
    state: string;
  };
  effective?: AppSettingsLayer;
  global?: AppSettingsLayer;
  workspace?: AppSettingsLayer;
  sources?: Record<string, ConfigSource>;
  default_model?: string | null;
  vlm_model?: VlmModelRef | null;
  ui_theme?: string;
  ui_editor?: string;
  secret_storage?: "system" | "credentials";
  fallback_model_input_tokens?: number;
  log_level: "DEBUG" | "INFO" | "WARNING" | "ERROR" | "CRITICAL";
  app_language: "zh-CN" | "en";
  enable_external_research: boolean;
  // 工作区记忆：开关与提取参数
  agent_memory_enabled: boolean;
  agent_memory_generate: boolean;
  agent_memory_use: boolean;
  agent_memory_auto_extract: boolean;
  agent_memory_debounce_minutes: number;
  agent_memory_min_idle_hours: number;
  agent_memory_max_age_days: number;
  agent_memory_max_threads_per_scan: number;
  agent_memory_extract_concurrency: number;
  agent_memory_daily_extractions: number;
  auto_accept_pending_diffs: boolean;
  agent_context_max_tokens: number;
  agent_context_max_token_presets: number[];
  converters?: ConvertersSettings;
  research?: ResearchSettings;
  restart_required?: boolean;
};

export type ProviderTestResult = {
  ok: boolean;
  message: string;
  model?: string;
  protocol?: WireProtocol;
  structured_output?: boolean;
  latency_ms?: number;
};

// ---------------------------------------------------------------------------
// 供应商目录 —— 设置页管理与 composer 模型切换共用（key 永不下发，只有配置
// 标志与掩码 hint）
// ---------------------------------------------------------------------------
export type WireProtocol = "chat_completions" | "responses" | "anthropic";

export type ModelSelection = {
  provider_id: string;
  model_id: string;
};

export type ProviderModelInfo = {
  id: string;
  display_name?: string | null;
  enabled: boolean;
  max_input_tokens?: number | null;
};

export type ModelProviderInfo = {
  id: string;
  name: string;
  base_url: string;
  protocol: WireProtocol;
  enabled: boolean;
  models: ProviderModelInfo[];
  request_overrides: Record<string, unknown>;
  api_key_env?: string | null;
  source: "user" | "legacy";
  api_key_configured: boolean;
  api_key_hint?: string | null;
  secret_source?: SecretSource;
};

export type ModelProviderCatalog = {
  version: number;
  default_selection: ModelSelection | null;
  global_default_selection?: ModelSelection | null;
  workspace_default_selection?: ModelSelection | null;
  default_selection_source?: ConfigSource;
  providers: ModelProviderInfo[];
};

export type SearchDocumentType = "page" | "entity" | "source" | "claim" | "evidence" | "lint";

export type SearchResult = {
  document_id: string;
  type: SearchDocumentType;
  title: string;
  snippet: string;
  score: number;
  page_id?: string | null;
  source_id?: string | null;
  locator?: string | null;
  metadata: Record<string, unknown>;
};

export type GraphNodeType = "cell_type" | "marker" | "tissue" | "species" | "source" | "claim";
export type GraphEdgeType = "expresses" | "does_not_express" | "located_in" | "supported_by" | "contradicts" | "related_to";

export type GraphNode = {
  node_id: string;
  type: GraphNodeType;
  label: string;
  page_id?: string | null;
  source_id?: string | null;
  metadata: Record<string, unknown>;
};

export type GraphEdge = {
  edge_id: string;
  type: GraphEdgeType;
  source: string;
  target: string;
  claim_id?: string | null;
  source_id?: string | null;
  confidence: string;
  evidence_count: number;
  metadata: Record<string, unknown>;
};

export type KnowledgeGraph = {
  nodes: GraphNode[];
  edges: GraphEdge[];
  scope: string;
  truncated: boolean;
};

export type ResearchCandidate = {
  candidate_id: string;
  project_id: string;
  query: string;
  source_id: string;
  title: string;
  url: string;
  status: "peer_reviewed" | "preprint" | "retracted" | "unknown";
  warnings: string[];
  accessed_at: string;
};
