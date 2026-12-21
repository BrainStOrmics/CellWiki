export interface ThreadRecord {
  thread_id: string;
  title?: string | null;
  latest_status?: string | null;
  latest_run_id?: string | null;
  run_count?: number;
  created_at?: string | null;
  updated_at?: string | null;
}

export interface DeleteThreadResult {
  thread_id: string;
  deleted_runs: number;
}

export interface MessageRecord {
  role?: string;
  content?: string;
}

export interface ThreadAttachment {
  attachment_id: string;
  thread_id: string;
  original_name: string;
  media_type?: string;
  size_bytes?: number;
  text_available?: boolean;
  est_tokens?: number;
  preview?: string | null;
  path?: string | null;
  promoted_source_id?: string | null;
  created_at?: string;
}

export interface WorkspaceTreeEntry {
  name: string;
  path: string;
  kind: "dir" | "file";
  type: string;
  size?: number | null;
}

export interface WorkspaceSearchHit {
  document_id: string;
  type: string;
  title: string;
  snippet: string;
  score: number;
  page_id?: string | null;
  source_id?: string | null;
  locator?: string | null;
}

export interface WorkspaceEditResult {
  run_id: string;
  status: string;
  pending_diff_id?: string | null;
}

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

export interface AgentEvent {
  event_id?: string;
  run_id: string;
  thread_id?: string;
  sequence: number;
  type: AgentEventType | (string & {});
  message?: string;
  progress?: number | null;
  data?: Record<string, unknown>;
  created_at?: string;
}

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
  | "unfinished"
  | "cancelling"
  | "cancelled";

export type BackgroundJobKind = "pdf2md" | "pdf2md_setup" | "literature_download";

export type BackgroundJobStatus =
  | "queued"
  | "running"
  | "partial_failed"
  | "succeeded"
  | "failed"
  | "cancelled";

export interface BackgroundJobProgress {
  stage: string;
  stage_index: number;
  stage_total: number;
  panels_done: number;
  panels_total: number;
  failed_panels: string[];
  message: string;
  percent: number;
}

export interface BackgroundJob {
  job_id: string;
  kind: BackgroundJobKind;
  status: BackgroundJobStatus;
  source_id?: string | null;
  thread_id?: string | null;
  run_id?: string | null;
  stage: string;
  progress: BackgroundJobProgress;
  manifest_path?: string | null;
  result?: Record<string, unknown>;
  error_message?: string | null;
  resume?: boolean;
  params?: Record<string, unknown>;
  created_at?: string;
  updated_at?: string;
  started_at?: string | null;
  finished_at?: string | null;
}

export interface VlmModelRef {
  provider_id: string;
  model_id: string;
}

export interface Pdf2MdConverterSettings {
  enabled: boolean;
  python_path: string;
  pipeline_path: string;
  retry_path: string;
  filter_size_kb: number;
  offline: boolean;
  use_hf_mirror?: boolean;
  timeout_seconds: number;
}

export interface Pdf2MdEnvStatus {
  state: "not_installed" | "installing" | "ready" | "broken";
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
  error?: string | null;
  resolved: {
    python_path: string;
    pipeline_path: string;
    retry_path: string;
    python_source: "custom" | "managed" | "none";
    pipeline_source: "custom" | "bundled" | "none";
    retry_source: "custom" | "bundled" | "inferred" | "none";
  };
}

export interface ConvertersSettings {
  pdf2md: Pdf2MdConverterSettings;
}

export interface ResearchSettings {
  unpaywall_email: string;
  semantic_scholar_api_key_env?: string | null;
  default_max_results: number;
}

export interface ConverterPathCheck {
  ok: boolean;
  path: string;
  error?: string | null;
  inferred?: boolean;
}

export interface ConverterTestResult {
  ok: boolean;
  enabled: boolean;
  python_path: string;
  pipeline_path: string;
  retry_path: string;
  retry_inferred: boolean;
  python_source?: "custom" | "managed" | "none";
  pipeline_source?: "custom" | "bundled" | "none";
  checks: {
    python: ConverterPathCheck;
    pipeline: ConverterPathCheck;
    retry: ConverterPathCheck;
  };
  errors: string[];
  warnings: string[];
  message: string;
}

export interface RunUsage {
  model_calls?: number;
  input_tokens?: number;
  output_tokens?: number;
  cached_input_tokens?: number;
  cache_creation_input_tokens?: number;
  estimated_cost_usd?: number;
  tool_calls?: number;
  elapsed_seconds?: number;
}

export interface AgentRun {
  run_id: string;
  thread_id: string;
  status: AgentRunStatus | (string & {});
  waiting_job_id?: string | null;
  pending_diff_id?: string | null;
  error_message?: string | null;
  retryable?: boolean;
  resumable?: boolean;
  cancellable?: boolean;
  usage?: RunUsage;
  answer?: string;
}

export interface QuestionOption {
  label?: string;
  description?: string;
  recommended?: boolean;
}

export interface PendingQuestion {
  question_id?: string;
  run_id: string;
  thread_id?: string;
  question?: string;
  options?: QuestionOption[];
  required?: boolean;
}

export interface PendingDiffSummary {
  diff_id: string;
  run_id?: string;
  status?: string;
  title?: string;
}

export interface ModelSelection {
  provider_id?: string;
  model_id?: string;
}

export interface ProviderModelRecord {
  id: string;
  display_name?: string | null;
  enabled?: boolean;
}

export type ConfigSource = "default" | "global" | "workspace" | "env";
export type SettingsScope = "global" | "workspace";

export interface ModelProviderRecord {
  id: string;
  name?: string | null;
  base_url?: string;
  protocol?: string;
  enabled?: boolean;
  api_key_env?: string | null;
  api_key_configured?: boolean;
  api_key_hint?: string | null;
  secret_source?: "env" | "system" | "credentials" | "inline" | "none";
  source?: string;
  models?: ProviderModelRecord[];
}

export interface ModelCatalog {
  default_selection?: ModelSelection | null;
  global_default_selection?: ModelSelection | null;
  workspace_default_selection?: ModelSelection | null;
  default_selection_source?: ConfigSource;
  providers?: ModelProviderRecord[];
}

export interface ContextUsage {
  thread_id: string;
  used_tokens?: number;
  last_input_tokens?: number;
  last_output_tokens?: number;
  estimated_tokens?: number;
  model_input_tokens?: number;
  input_window_source?: "configured" | "fallback";
  effective_context_limit?: number;
  compaction_threshold?: number;
  retained_tokens?: number;
}

export interface AppSettings {
  schema_version?: number;
  paths?: {
    config_dir?: string;
    global_settings?: string;
    workspace_settings?: string | null;
    credentials?: string;
    state?: string;
  };
  sources?: Record<string, ConfigSource>;
  default_model?: string | null;
  vlm_model?: VlmModelRef | null;
  ui_theme?: string;
  ui_editor?: string;
  fallback_model_input_tokens?: number;
  openai_base_url?: string;
  openai_model?: string;
  openai_api_protocol?: string | null;
  openai_max_input_tokens?: number | null;
  agent_context_max_tokens?: number | null;
  agent_context_max_token_presets: number[];
  openai_api_key_configured?: boolean;
  openai_api_key_hint?: string;
  secret_storage?: string;
  log_level?: string;
  app_language?: string;
  enable_external_research?: boolean;
  converters?: ConvertersSettings;
  research?: ResearchSettings;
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
  auto_accept_pending_diffs?: boolean;
}

export interface MemoryEntryRecord {
  memory_id: string;
  kind: string;
  topic_family: string;
  title: string;
  file_name: string;
  origin_thread_id?: string | null;
  origin_run_id?: string | null;
  source_refs: string[];
  user_edited: boolean;
  auto_update: boolean;
  updated_at: string;
}

export interface MemoryViewRecord {
  file_name: string;
  read_only: true;
  exists: boolean;
  updated_at: string | null;
}

export interface MemoryStatus {
  enabled: boolean;
  auto_extract: boolean;
  min_idle_hours: number;
  debounce_minutes: number;
  daily_extractions: number;
  pending_candidates: number;
  jobs_pending: number;
  jobs_leased: number;
  jobs_failed: number;
  next_job_at: string | null;
  last_job_status: string | null;
  last_job_error: string | null;
  last_job_updated_at: string | null;
  last_consolidated_at: string | null;
}

export interface MemoryOverview {
  entries: MemoryEntryRecord[];
  count: number;
  views: MemoryViewRecord[];
  status: MemoryStatus;
}

export interface MemoryViewContent {
  file_name: string;
  read_only: true;
  exists: boolean;
  updated_at: string | null;
  content: string;
}

export interface MemoryEntryDetail extends MemoryEntryRecord {
  body: string;
}

export interface KnowledgeBaseInfo {
  name: string;
  path: string;
  description: string;
  is_active: boolean;
  is_current: boolean;
  exists: boolean;
  git_ready: boolean;
  schema_present: boolean;
  git_head: string | null;
  page_counts: Record<string, number>;
  total_pages: number;
}

export interface KnowledgeBaseListResponse {
  registry_path: string;
  active: string | null;
  current_workspace: string | null;
  databases: KnowledgeBaseInfo[];
}

export interface KnowledgeBaseSwitchResponse {
  status: string;
  requires_restart: boolean;
  active: string | null;
  path: string;
  wiki_page_count: number;
}
