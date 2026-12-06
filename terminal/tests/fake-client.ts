import { basename } from "node:path";

import { DaemonRequestError } from "../src/api/client";
import type {
  AgentEvent,
  AgentRun,
  AppSettings,
  BackgroundJob,
  BackgroundJobStatus,
  ContextUsage,
  ConverterTestResult,
  DeleteThreadResult,
  MemoryEntryDetail,
  MemoryOverview,
  MemoryViewContent,
  MessageRecord,
  ModelCatalog,
  ModelSelection,
  PendingDiffSummary,
  PendingQuestion,
  ThreadAttachment,
  ThreadRecord,
  WorkspaceEditResult,
  WorkspaceSearchHit,
  WorkspaceTreeEntry,
} from "../src/api/types";
import type { ClientLike } from "../src/controller";

export interface FakeClientOptions {
  events?: Record<string, AgentEvent[]>;
  question?: PendingQuestion | null;
  patch?: string;
  pendingDiffs?: PendingDiffSummary[];
  /** When set, listPendingDiffs returns this instead of pendingDiffs
   * (models a lagging list while getPendingDiff sees the real record). */
  pendingDiffListOverride?: PendingDiffSummary[];
  /** Hides pendingDiffs from listPendingDiffs until this many list calls have
   * happened (models the runtime publishing a diff after the run settles). */
  pendingDiffVisibleAfter?: number;
  failStreamOnce?: boolean;
  threads?: ThreadRecord[];
  attachments?: Record<string, ThreadAttachment[]>;
  workspaceTreeEntries?: WorkspaceTreeEntry[];
  workspaceFileContents?: Record<string, string>;
  workspaceSearchHits?: WorkspaceSearchHit[];
  workspaceFileErrors?: Record<string, Error>;
  workspaceEditResult?: WorkspaceEditResult;
  workspaceEditError?: Error;
  /** Runs the daemon would report as occupying the workspace's serial gate. */
  blockingRuns?: AgentRun[];
  settings?: Partial<AppSettings>;
  getSettingsError?: Error;
  updateSettingsError?: Error;
  updateSettingsRestartRequired?: boolean;
  memory?: MemoryOverview;
  memoryViewContents?: Record<string, string>;
  memoryBodies?: Record<string, string>;
  jobs?: BackgroundJob[];
  converterTestResult?: ConverterTestResult;
  converterTestError?: Error;
  detachJobWaitError?: Error;
  streamEventsHook?: (runId: string, after: number) => AsyncGenerator<AgentEvent>;
}

export class FakeClient implements ClientLike {
  private runs: AgentRun[];
  private current: AgentRun;
  private events: Record<string, AgentEvent[]>;
  private question: PendingQuestion | null;
  patch: string;
  pendingDiffs: PendingDiffSummary[];
  private pendingDiffListOverride: PendingDiffSummary[] | undefined;
  private pendingDiffVisibleAfter: number | undefined;
  private pendingDiffListCalls = 0;
  private failStreamOnce: boolean;
  threads: ThreadRecord[];
  blockingRuns: AgentRun[];
  messages: Record<string, MessageRecord[]>;
  started: Array<[string, string]> = [];
  startedAttachmentIds: string[][] = [];
  uploadedAttachments: Array<[string, string]> = [];
  deletedAttachments: string[] = [];
  deletedThreads: string[] = [];
  attachmentLists: Record<string, ThreadAttachment[]>;
  models: Array<ModelSelection | null> = [];
  answers: Array<[unknown, boolean]> = [];
  accepted: string[] = [];
  rejected: string[] = [];
  cancelled: string[] = [];
  retried: string[] = [];
  resumed: string[] = [];
  detachedRuns: string[] = [];
  jobs: BackgroundJob[];
  startedPdf2MdJobs: Array<{ sourceId: string; resume: boolean }> = [];
  retriedJobs: string[] = [];
  publishedJobs: string[] = [];
  cancelledJobs: string[] = [];
  converterTestCalls = 0;
  private converterTestResult: ConverterTestResult;
  private converterTestError: Error | undefined;
  private detachJobWaitError: Error | undefined;
  private streamEventsHook:
    | ((runId: string, after: number) => AsyncGenerator<AgentEvent>)
    | undefined;
  workspaceTreeCalls = 0;
  workspaceFileCalls: string[] = [];
  workspaceEdits: Array<[string, string]> = [];
  searchWorkspaceCalls: Array<{ query: string; limit: number }> = [];
  streamCalls = 0;
  createdThreads = 0;
  private workspaceTreeEntries: WorkspaceTreeEntry[];
  private workspaceFileContents: Record<string, string>;
  private workspaceSearchHits: WorkspaceSearchHit[];
  private workspaceFileErrors: Record<string, Error>;
  private workspaceEditResult: WorkspaceEditResult;
  private workspaceEditError: Error | undefined;
  private getSettingsError: Error | undefined;
  private updateSettingsError: Error | undefined;
  private updateSettingsRestartRequired: boolean;
  settings: AppSettings;
  memory: MemoryOverview | null;
  private memoryViewContents: Record<string, string>;
  private memoryBodies: Record<string, string>;
  memoryListCalls = 0;
  memoryViewCalls: string[] = [];
  memoryEntryCalls: string[] = [];
  deletedMemory: string[] = [];
  settingsGetCalls = 0;
  settingsUpdates: Record<string, unknown>[] = [];
  private nextAttachmentId = 1;

  constructor(runs: AgentRun[], options: FakeClientOptions = {}) {
    this.runs = runs.map((run) => ({ ...run }));
    this.current = { ...this.runs[0]! };
    this.events = options.events ?? {};
    this.question = options.question ?? null;
    this.patch =
      options.patch ??
      [
        "diff --git a/wiki/x.md b/wiki/x.md",
        "--- a/wiki/x.md",
        "+++ b/wiki/x.md",
        "@@ -1 +1 @@",
        "-old",
        "+new",
        "",
      ].join("\n");
    this.pendingDiffs = options.pendingDiffs ?? [];
    this.pendingDiffListOverride = options.pendingDiffListOverride;
    this.pendingDiffVisibleAfter = options.pendingDiffVisibleAfter;
    this.failStreamOnce = options.failStreamOnce ?? false;
    this.threads = options.threads ?? [
      {
        thread_id: "thread_1",
        title: "First",
        latest_status: "succeeded",
        updated_at: "2026-10-16T10:00:00",
      },
    ];
    this.blockingRuns = options.blockingRuns ?? [];
    this.messages = {
      thread_1: [
        { role: "user", content: "hello" },
        { role: "assistant", content: "hi" },
      ],
    };
    this.attachmentLists = Object.fromEntries(
      Object.entries(options.attachments ?? {}).map(([threadId, attachments]) => [
        threadId,
        attachments.map((attachment) => ({ ...attachment })),
      ]),
    );
    this.workspaceTreeEntries = (options.workspaceTreeEntries ?? []).map(
      (entry) => ({ ...entry }),
    );
    this.workspaceFileContents = { ...(options.workspaceFileContents ?? {}) };
    this.workspaceSearchHits = (options.workspaceSearchHits ?? []).map((hit) => ({
      ...hit,
    }));
    this.workspaceFileErrors = { ...(options.workspaceFileErrors ?? {}) };
    this.workspaceEditResult = options.workspaceEditResult ?? {
      run_id: "run_edit",
      status: "waiting_approval",
      pending_diff_id: "diff_edit",
    };
    this.workspaceEditError = options.workspaceEditError;
    this.getSettingsError = options.getSettingsError;
    this.updateSettingsError = options.updateSettingsError;
    this.updateSettingsRestartRequired =
      options.updateSettingsRestartRequired ?? false;
    this.memory = options.memory ? cloneMemory(options.memory) : emptyMemory();
    this.memoryViewContents = { ...(options.memoryViewContents ?? {}) };
    this.memoryBodies = { ...(options.memoryBodies ?? {}) };
    this.jobs = (options.jobs ?? []).map((job) => cloneJob(job));
    this.converterTestResult = options.converterTestResult ?? {
      ok: true,
      enabled: true,
      python_path: "/usr/bin/python3",
      pipeline_path: "/opt/pdf2md/pipeline.py",
      retry_path: "/opt/pdf2md/retry_failures.py",
      retry_inferred: true,
      checks: {
        python: { ok: true, path: "/usr/bin/python3", error: null },
        pipeline: { ok: true, path: "/opt/pdf2md/pipeline.py", error: null },
        retry: {
          ok: true,
          path: "/opt/pdf2md/retry_failures.py",
          inferred: true,
          error: null,
        },
      },
      errors: [],
      warnings: [],
      message: "pdf2md converter paths are valid",
    };
    this.converterTestError = options.converterTestError;
    this.detachJobWaitError = options.detachJobWaitError;
    this.streamEventsHook = options.streamEventsHook;
    this.settings = {
      openai_base_url: "",
      openai_model: "gpt-5",
      openai_api_protocol: "chat_completions",
      openai_max_input_tokens: null,
      agent_context_max_tokens: 512_000,
      agent_context_max_token_presets: [200_000, 400_000, 512_000, 1_000_000],
      openai_api_key_configured: true,
      openai_api_key_hint: "sk-...abcd",
      secret_storage: "env",
      log_level: "INFO",
      app_language: "zh-CN",
      agent_memory_enabled: false,
      agent_memory_generate: true,
      agent_memory_use: true,
      agent_memory_auto_extract: true,
      agent_memory_debounce_minutes: 10,
      agent_memory_min_idle_hours: 4,
      agent_memory_max_age_days: 30,
      agent_memory_max_threads_per_scan: 5,
      agent_memory_extract_concurrency: 2,
      agent_memory_daily_extractions: 24,
      auto_accept_pending_diffs: false,
      enable_external_research: false,
      vlm_model: null,
      converters: {
        pdf2md: {
          enabled: false,
          python_path: "",
          pipeline_path: "",
          retry_path: "",
          filter_size_kb: 30,
          offline: false,
          timeout_seconds: 1800,
        },
      },
      research: {
        unpaywall_email: "",
        semantic_scholar_api_key_env: null,
        default_max_results: 10,
      },
      ...(options.settings ?? {}),
    };
  }

  async listThreads(): Promise<ThreadRecord[]> {
    return this.threads.map((thread) => ({ ...thread }));
  }

  async createThread(): Promise<string> {
    this.createdThreads += 1;
    return "thread_new";
  }

  async deleteThread(threadId: string): Promise<DeleteThreadResult> {
    this.deletedThreads.push(threadId);
    this.threads = this.threads.filter(
      (thread) => thread.thread_id !== threadId,
    );
    return { thread_id: threadId, deleted_runs: 1 };
  }

  async listMessages(threadId: string): Promise<MessageRecord[]> {
    return this.messages[threadId] ?? [];
  }

  async startRun(
    threadId: string,
    message: string,
    _requestId: string,
    model?: ModelSelection | null,
    attachmentIds?: string[],
  ): Promise<AgentRun> {
    this.started.push([threadId, message]);
    this.models.push(model ?? null);
    this.startedAttachmentIds.push([...(attachmentIds ?? [])]);
    return {
      run_id: `run_${this.started.length}`,
      thread_id: threadId,
      status: "running",
    };
  }

  async uploadAttachment(
    threadId: string,
    filePath: string,
  ): Promise<ThreadAttachment[]> {
    this.uploadedAttachments.push([threadId, filePath]);
    const attachment: ThreadAttachment = {
      attachment_id: `att_${this.nextAttachmentId++}`,
      thread_id: threadId,
      original_name: basename(filePath),
      media_type: "application/octet-stream",
      size_bytes: 0,
      text_available: true,
      est_tokens: 12,
      preview: null,
      path: null,
      promoted_source_id: null,
      created_at: "2026-11-22T00:00:00Z",
    };
    this.attachmentLists[threadId] = [
      attachment,
      ...(this.attachmentLists[threadId] ?? []),
    ];
    return [{ ...attachment }];
  }

  async listAttachments(threadId: string): Promise<ThreadAttachment[]> {
    return (this.attachmentLists[threadId] ?? []).map((attachment) => ({
      ...attachment,
    }));
  }

  async deleteAttachment(
    threadId: string,
    attachmentId: string,
  ): Promise<{ deleted: boolean }> {
    const attachments = this.attachmentLists[threadId] ?? [];
    const index = attachments.findIndex(
      (attachment) => attachment.attachment_id === attachmentId,
    );
    if (index < 0) {
      throw new DaemonRequestError(
        "daemon request failed (404): attachment not found",
        404,
      );
    }
    attachments.splice(index, 1);
    this.deletedAttachments.push(attachmentId);
    return { deleted: true };
  }

  async getRun(runId: string): Promise<AgentRun> {
    const blocking = this.blockingRuns.find((run) => run.run_id === runId);
    if (blocking) {
      return { ...blocking };
    }
    if (this.runs.length > 0) {
      this.current = { ...this.runs.shift()! };
    }
    return { ...this.current, run_id: runId };
  }

  async listRuns(limit = 20): Promise<AgentRun[]> {
    return this.blockingRuns.slice(0, limit).map((run) => ({ ...run }));
  }

  async listEvents(runId: string, after = 0): Promise<AgentEvent[]> {
    return (this.events[runId] ?? []).filter((event) => event.sequence > after);
  }

  async getQuestion(runId: string): Promise<PendingQuestion | null> {
    return this.question ? { ...this.question, run_id: runId } : null;
  }

  async answerQuestion(
    runId: string,
    answers: string | string[] | null,
    timedOut = false,
  ): Promise<AgentRun> {
    this.answers.push([answers, timedOut]);
    this.question = null;
    return { run_id: runId, thread_id: "thread_1", status: "running" };
  }

  async cancelRun(runId: string): Promise<AgentRun> {
    this.cancelled.push(runId);
    return { run_id: runId, thread_id: "thread_1", status: "cancelling" };
  }

  async retryRun(runId: string): Promise<AgentRun> {
    this.retried.push(runId);
    return { run_id: runId, thread_id: "thread_1", status: "retrying" };
  }

  async resumeRun(runId: string): Promise<AgentRun> {
    this.resumed.push(runId);
    return { run_id: runId, thread_id: "thread_1", status: "running" };
  }

  async detachJobWait(runId: string): Promise<AgentRun> {
    this.detachedRuns.push(runId);
    if (this.detachJobWaitError) {
      throw this.detachJobWaitError;
    }
    this.blockingRuns = this.blockingRuns.map((run) =>
      run.run_id === runId
        ? { ...run, status: "running", waiting_job_id: null }
        : run,
    );
    if (this.current.run_id === runId) {
      this.current = {
        ...this.current,
        status: "running",
        waiting_job_id: null,
      };
    }
    return {
      run_id: runId,
      thread_id: "thread_1",
      status: "running",
      waiting_job_id: null,
    };
  }

  async listJobs(options?: {
    status?: BackgroundJobStatus | string;
    sourceId?: string;
    limit?: number;
  }): Promise<BackgroundJob[]> {
    let items = this.jobs.map((job) => cloneJob(job));
    if (options?.status) {
      items = items.filter((job) => job.status === options.status);
    }
    if (options?.sourceId) {
      items = items.filter((job) => job.source_id === options.sourceId);
    }
    if (options?.limit !== undefined) {
      items = items.slice(0, options.limit);
    }
    return items;
  }

  async getJob(jobId: string): Promise<BackgroundJob> {
    const found = this.jobs.find((job) => job.job_id === jobId);
    if (!found) {
      throw new DaemonRequestError(
        "daemon request failed (404): background job not found",
        404,
      );
    }
    return cloneJob(found);
  }

  async startPdf2MdJob(sourceId: string, resume = false): Promise<BackgroundJob> {
    this.startedPdf2MdJobs.push({ sourceId, resume });
    const created: BackgroundJob = {
      job_id: `job_pdf2md_${this.startedPdf2MdJobs.length}`,
      kind: "pdf2md",
      status: "queued",
      source_id: sourceId,
      stage: "queued",
      resume,
      progress: {
        stage: "queued",
        stage_index: 0,
        stage_total: 8,
        panels_done: 0,
        panels_total: 0,
        failed_panels: [],
        message: "",
        percent: 0,
      },
    };
    this.jobs.unshift(created);
    return cloneJob(created);
  }

  async retryJob(jobId: string): Promise<BackgroundJob> {
    const found = this.jobs.find((job) => job.job_id === jobId);
    if (!found) {
      throw new DaemonRequestError(
        "daemon request failed (404): background job not found",
        404,
      );
    }
    this.retriedJobs.push(jobId);
    found.status = "queued";
    found.stage = "queued";
    found.error_message = null;
    return cloneJob(found);
  }

  async publishPartialJob(jobId: string): Promise<BackgroundJob> {
    const found = this.jobs.find((job) => job.job_id === jobId);
    if (!found) {
      throw new DaemonRequestError(
        "daemon request failed (404): background job not found",
        404,
      );
    }
    this.publishedJobs.push(jobId);
    found.status = "succeeded";
    found.stage = "assemble";
    return cloneJob(found);
  }

  async cancelJob(jobId: string): Promise<BackgroundJob> {
    const found = this.jobs.find((job) => job.job_id === jobId);
    if (!found) {
      throw new DaemonRequestError(
        "daemon request failed (404): background job not found",
        404,
      );
    }
    this.cancelledJobs.push(jobId);
    found.status = "cancelled";
    return cloneJob(found);
  }

  async pendingDiffPatch(_diffId: string): Promise<string> {
    return this.patch;
  }

  async listPendingDiffs(): Promise<PendingDiffSummary[]> {
    this.pendingDiffListCalls += 1;
    if (
      this.pendingDiffVisibleAfter !== undefined &&
      this.pendingDiffListCalls < this.pendingDiffVisibleAfter
    ) {
      return [];
    }
    return (this.pendingDiffListOverride ?? this.pendingDiffs).map((diff) => ({
      ...diff,
    }));
  }

  async getPendingDiff(diffId: string): Promise<PendingDiffSummary | null> {
    const record = this.pendingDiffs.find((diff) => diff.diff_id === diffId);
    if (!record) {
      throw new DaemonRequestError(
        "daemon request failed (404): pending diff not found",
        404,
      );
    }
    return { ...record };
  }

  async acceptPendingDiff(diffId: string): Promise<unknown> {
    this.accepted.push(diffId);
    this.pendingDiffs = this.pendingDiffs.map((diff) =>
      diff.diff_id === diffId ? { ...diff, status: "accepted" } : diff,
    );
    return { diff_id: diffId };
  }

  async rejectPendingDiff(diffId: string): Promise<unknown> {
    this.rejected.push(diffId);
    this.pendingDiffs = this.pendingDiffs.map((diff) =>
      diff.diff_id === diffId ? { ...diff, status: "rejected" } : diff,
    );
    return { diff_id: diffId };
  }

  async listModelProviders(): Promise<ModelCatalog> {
    return {
      default_selection: { provider_id: "openai", model_id: "gpt-5" },
      providers: [
        {
          id: "openai",
          name: "OpenAI",
          enabled: true,
          api_key_configured: true,
          models: [{ id: "gpt-5", display_name: "GPT-5", enabled: true }],
        },
        {
          id: "deepseek",
          name: "DeepSeek",
          enabled: true,
          api_key_configured: false,
          models: [
            {
              id: "deepseek-flash",
              display_name: "DeepSeek Flash",
              enabled: true,
            },
            { id: "deepseek-pro", enabled: false },
          ],
        },
      ],
    };
  }

  async getSettings(): Promise<AppSettings> {
    this.settingsGetCalls += 1;
    if (this.getSettingsError) {
      throw this.getSettingsError;
    }
    return {
      ...this.settings,
      agent_context_max_token_presets: [
        ...this.settings.agent_context_max_token_presets,
      ],
    };
  }

  async updateSettings(
    body: Record<string, unknown>,
  ): Promise<AppSettings & { restart_required?: boolean }> {
    this.settingsUpdates.push({ ...body });
    if (this.updateSettingsError) {
      throw this.updateSettingsError;
    }
    const next: Record<string, unknown> = { ...this.settings };
    for (const [key, value] of Object.entries(body)) {
      if (key === "openai_api_key" || key === "clear_openai_api_key") {
        continue;
      }
      if (
        key === "converters" &&
        value &&
        typeof value === "object" &&
        "pdf2md" in value
      ) {
        const pdf2mdPatch = (value as { pdf2md?: Record<string, unknown> }).pdf2md ?? {};
        next.converters = {
          pdf2md: {
            ...(this.settings.converters?.pdf2md ?? {
              enabled: false,
              python_path: "",
              pipeline_path: "",
              retry_path: "",
              filter_size_kb: 30,
              offline: false,
              timeout_seconds: 1800,
            }),
            ...pdf2mdPatch,
          },
        };
      } else if (key === "research" && value && typeof value === "object") {
        next.research = {
          ...(this.settings.research ?? {
            unpaywall_email: "",
            semantic_scholar_api_key_env: null,
            default_max_results: 10,
          }),
          ...(value as Record<string, unknown>),
        };
      } else {
        next[key] = value;
      }
    }
    this.settings = next as unknown as AppSettings;
    return {
      ...this.settings,
      restart_required: this.updateSettingsRestartRequired,
    };
  }

  async testPdf2MdConverter(_overrides?: {
    python_path?: string;
    pipeline_path?: string;
    retry_path?: string;
  }): Promise<ConverterTestResult> {
    this.converterTestCalls += 1;
    if (this.converterTestError) {
      throw this.converterTestError;
    }
    return {
      ...this.converterTestResult,
      checks: {
        python: { ...this.converterTestResult.checks.python },
        pipeline: { ...this.converterTestResult.checks.pipeline },
        retry: { ...this.converterTestResult.checks.retry },
      },
      errors: [...this.converterTestResult.errors],
      warnings: [...this.converterTestResult.warnings],
    };
  }

  async contextUsage(threadId: string): Promise<ContextUsage> {
    return { thread_id: threadId, used_tokens: 12_000 };
  }

  async listMemory(): Promise<MemoryOverview> {
    this.memoryListCalls += 1;
    if (!this.memory) {
      throw new DaemonRequestError("daemon request failed (404): memory unavailable", 404);
    }
    return cloneMemory(this.memory);
  }

  async readMemoryView(fileName: string): Promise<MemoryViewContent> {
    this.memoryViewCalls.push(fileName);
    if (!Object.hasOwn(this.memoryViewContents, fileName)) {
      throw new DaemonRequestError(
        "daemon request failed (404): memory view not found",
        404,
      );
    }
    const view = this.memory?.views.find(
      (candidate) => candidate.file_name === fileName,
    );
    return {
      file_name: fileName,
      read_only: true,
      exists: true,
      updated_at: view?.updated_at ?? null,
      content: this.memoryViewContents[fileName]!,
    };
  }

  async readMemoryEntry(memoryId: string): Promise<MemoryEntryDetail> {
    this.memoryEntryCalls.push(memoryId);
    const entry = this.memory?.entries.find(
      (candidate) => candidate.memory_id === memoryId,
    );
    if (!entry) {
      throw new DaemonRequestError(
        "daemon request failed (404): memory entry not found",
        404,
      );
    }
    return { ...entry, body: this.memoryBodies[memoryId] ?? "" };
  }

  async deleteMemory(memoryId: string): Promise<{ deleted: string }> {
    const memory = this.memory;
    const entry = memory?.entries.find(
      (candidate) => candidate.memory_id === memoryId,
    );
    if (!memory || !entry) {
      throw new DaemonRequestError(
        "daemon request failed (404): memory entry not found",
        404,
      );
    }
    memory.entries = memory.entries.filter(
      (candidate) => candidate.memory_id !== memoryId,
    );
    memory.count = memory.entries.length;
    this.deletedMemory.push(memoryId);
    return { deleted: memoryId };
  }

  async workspaceTree(): Promise<WorkspaceTreeEntry[]> {
    this.workspaceTreeCalls += 1;
    return this.workspaceTreeEntries.map((entry) => ({ ...entry }));
  }

  async workspaceFile(path: string): Promise<string> {
    this.workspaceFileCalls.push(path);
    const configuredError = this.workspaceFileErrors[path];
    if (configuredError) {
      throw configuredError;
    }
    if (!Object.hasOwn(this.workspaceFileContents, path)) {
      throw new DaemonRequestError(
        "daemon request failed (404): file not found",
        404,
      );
    }
    return this.workspaceFileContents[path]!;
  }

  async workspaceEdit(
    path: string,
    content: string,
  ): Promise<WorkspaceEditResult> {
    this.workspaceEdits.push([path, content]);
    if (this.workspaceEditError) {
      throw this.workspaceEditError;
    }
    this.workspaceFileContents[path] = content;
    const pendingDiffId = this.workspaceEditResult.pending_diff_id ?? null;
    if (
      pendingDiffId &&
      !this.pendingDiffs.some((diff) => diff.diff_id === pendingDiffId)
    ) {
      this.pendingDiffs.push({
        diff_id: pendingDiffId,
        run_id: this.workspaceEditResult.run_id,
        status: "pending",
      });
    }
    return { ...this.workspaceEditResult };
  }

  async searchWorkspace(
    query: string,
    limit = 20,
  ): Promise<WorkspaceSearchHit[]> {
    this.searchWorkspaceCalls.push({ query, limit });
    return this.workspaceSearchHits
      .slice(0, limit)
      .map((hit) => ({ ...hit }));
  }

  async *streamEvents(
    runId: string,
    after = 0,
    _signal?: AbortSignal,
  ): AsyncGenerator<AgentEvent> {
    this.streamCalls += 1;
    if (this.failStreamOnce && this.streamCalls === 1) {
      throw new DaemonRequestError("daemon unreachable");
    }
    if (this.streamEventsHook) {
      yield* this.streamEventsHook(runId, after);
      return;
    }
    for (const event of this.events[runId] ?? []) {
      if (event.sequence > after) {
        yield { ...event };
      }
    }
  }
}

function emptyMemory(): MemoryOverview {
  return {
    entries: [],
    count: 0,
    views: [
      {
        file_name: "memory_summary.md",
        read_only: true,
        exists: false,
        updated_at: null,
      },
      {
        file_name: "MEMORY.md",
        read_only: true,
        exists: false,
        updated_at: null,
      },
    ],
    status: {
      enabled: true,
      auto_extract: true,
      min_idle_hours: 4,
      debounce_minutes: 10,
      daily_extractions: 24,
      pending_candidates: 0,
      jobs_pending: 0,
      jobs_leased: 0,
      jobs_failed: 0,
      next_job_at: null,
      last_job_status: null,
      last_job_error: null,
      last_job_updated_at: null,
      last_consolidated_at: null,
    },
  };
}

function cloneMemory(memory: MemoryOverview): MemoryOverview {
  return {
    ...memory,
    entries: memory.entries.map((entry) => ({
      ...entry,
      source_refs: [...entry.source_refs],
    })),
    views: memory.views.map((view) => ({ ...view })),
    status: { ...memory.status },
  };
}

function cloneJob(job: BackgroundJob): BackgroundJob {
  return {
    ...job,
    progress: {
      ...job.progress,
      failed_panels: [...(job.progress?.failed_panels ?? [])],
    },
    ...(job.result ? { result: { ...job.result } } : {}),
    ...(job.params ? { params: { ...job.params } } : {}),
  };
}
