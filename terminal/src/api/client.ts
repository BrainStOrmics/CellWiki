import { readFile } from "node:fs/promises";
import { basename } from "node:path";

import { SseParser } from "./sse";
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
  Pdf2MdEnvStatus,
  PendingDiffSummary,
  PendingQuestion,
  ThreadAttachment,
  ThreadRecord,
  WorkspaceEditResult,
  WorkspaceSearchHit,
  KnowledgeBaseListResponse,
  KnowledgeBaseSwitchResponse,
  WorkspaceTreeEntry,
} from "./types";

const REQUEST_TIMEOUT_MS = 60_000;

export class DaemonRequestError extends Error {
  constructor(
    message: string,
    readonly status?: number,
  ) {
    super(message);
    this.name = "DaemonRequestError";
  }
}

export class DaemonClient {
  constructor(
    readonly baseUrl: string,
    readonly token: string,
  ) {}

  async listThreads(): Promise<ThreadRecord[]> {
    return this.request<ThreadRecord[]>("GET", "/api/agent/threads");
  }

  async createThread(): Promise<string> {
    const payload = await this.request<{ thread_id: string }>(
      "POST",
      "/api/agent/threads",
    );
    return payload.thread_id;
  }

  async deleteThread(threadId: string): Promise<DeleteThreadResult> {
    return this.request<DeleteThreadResult>(
      "DELETE",
      `/api/agent/threads/${encodeURIComponent(threadId)}`,
    );
  }

  async listMessages(threadId: string): Promise<MessageRecord[]> {
    return this.request<MessageRecord[]>(
      "GET",
      `/api/agent/threads/${encodeURIComponent(threadId)}/messages`,
    );
  }

  async startRun(
    threadId: string,
    message: string,
    requestId: string,
    model?: ModelSelection | null,
    attachmentIds?: string[],
  ): Promise<AgentRun> {
    return this.request<AgentRun>("POST", "/api/agent/runs", {
      thread_id: threadId,
      message,
      request_id: requestId,
      ...(model?.provider_id && model.model_id ? { model } : {}),
      ...(attachmentIds && attachmentIds.length > 0
        ? { attachment_ids: attachmentIds }
        : {}),
    });
  }

  async uploadAttachment(
    threadId: string,
    filePath: string,
  ): Promise<ThreadAttachment[]> {
    const buffer = await readFile(filePath);
    const form = new FormData();
    form.append("files", new Blob([buffer]), basename(filePath));
    const response = await fetch(
      `${this.baseUrl}/api/agent/threads/${encodeURIComponent(threadId)}/attachments`,
      {
        method: "POST",
        headers: this.headers(),
        body: form,
        signal: AbortSignal.timeout(REQUEST_TIMEOUT_MS),
      },
    );
    if (!response.ok) {
      throw await this.toError(response);
    }
    return (await response.json()) as ThreadAttachment[];
  }

  async listAttachments(threadId: string): Promise<ThreadAttachment[]> {
    return this.request<ThreadAttachment[]>(
      "GET",
      `/api/agent/threads/${encodeURIComponent(threadId)}/attachments`,
    );
  }

  async deleteAttachment(
    threadId: string,
    attachmentId: string,
  ): Promise<{ deleted: boolean }> {
    return this.request<{ deleted: boolean }>(
      "DELETE",
      `/api/agent/threads/${encodeURIComponent(threadId)}/attachments/${encodeURIComponent(attachmentId)}`,
    );
  }

  async getRun(runId: string): Promise<AgentRun> {
    return this.request<AgentRun>(
      "GET",
      `/api/agent/runs/${encodeURIComponent(runId)}`,
    );
  }

  async listRuns(limit = 20): Promise<AgentRun[]> {
    return this.request<AgentRun[]>("GET", `/api/agent/runs?limit=${limit}`);
  }

  async listEvents(runId: string, after = 0): Promise<AgentEvent[]> {
    return this.request<AgentEvent[]>(
      "GET",
      `/api/agent/runs/${encodeURIComponent(runId)}/events?after=${after}`,
    );
  }

  async getQuestion(runId: string): Promise<PendingQuestion | null> {
    try {
      return await this.request<PendingQuestion>(
        "GET",
        `/api/agent/runs/${encodeURIComponent(runId)}/question`,
      );
    } catch (error) {
      if (error instanceof DaemonRequestError && error.status === 404) {
        return null;
      }
      throw error;
    }
  }

  async answerQuestion(
    runId: string,
    answers: string | string[] | null,
    timedOut = false,
  ): Promise<AgentRun> {
    return this.request<AgentRun>(
      "POST",
      `/api/agent/runs/${encodeURIComponent(runId)}/question`,
      timedOut ? { timed_out: true } : { answers },
    );
  }

  async cancelRun(runId: string): Promise<AgentRun> {
    return this.request<AgentRun>(
      "POST",
      `/api/agent/runs/${encodeURIComponent(runId)}/cancel`,
    );
  }

  async retryRun(runId: string): Promise<AgentRun> {
    return this.request<AgentRun>(
      "POST",
      `/api/agent/runs/${encodeURIComponent(runId)}/retry`,
    );
  }

  async resumeRun(runId: string): Promise<AgentRun> {
    return this.request<AgentRun>(
      "POST",
      `/api/agent/runs/${encodeURIComponent(runId)}/resume`,
    );
  }

  async detachJobWait(runId: string): Promise<AgentRun> {
    return this.request<AgentRun>(
      "POST",
      `/api/agent/runs/${encodeURIComponent(runId)}/detach-job-wait`,
    );
  }

  async listJobs(options?: {
    status?: BackgroundJobStatus | string;
    sourceId?: string;
    limit?: number;
  }): Promise<BackgroundJob[]> {
    const params = new URLSearchParams();
    if (options?.status) {
      params.set("status", options.status);
    }
    if (options?.sourceId) {
      params.set("source_id", options.sourceId);
    }
    if (options?.limit !== undefined) {
      params.set("limit", String(options.limit));
    }
    const query = params.toString();
    const payload = await this.request<{ jobs: BackgroundJob[]; count?: number }>(
      "GET",
      `/api/jobs${query ? `?${query}` : ""}`,
    );
    return payload.jobs;
  }

  async getJob(jobId: string): Promise<BackgroundJob> {
    return this.request<BackgroundJob>(
      "GET",
      `/api/jobs/${encodeURIComponent(jobId)}`,
    );
  }

  async startPdf2MdJob(sourceId: string, resume = false): Promise<BackgroundJob> {
    return this.request<BackgroundJob>("POST", "/api/jobs/pdf2md", {
      source_id: sourceId,
      resume,
    });
  }

  async retryJob(jobId: string): Promise<BackgroundJob> {
    return this.request<BackgroundJob>(
      "POST",
      `/api/jobs/${encodeURIComponent(jobId)}/retry`,
    );
  }

  async publishPartialJob(jobId: string): Promise<BackgroundJob> {
    return this.request<BackgroundJob>(
      "POST",
      `/api/jobs/${encodeURIComponent(jobId)}/publish-partial`,
    );
  }

  async cancelJob(jobId: string): Promise<BackgroundJob> {
    return this.request<BackgroundJob>(
      "POST",
      `/api/jobs/${encodeURIComponent(jobId)}/cancel`,
    );
  }

  async getPdf2MdEnvStatus(): Promise<Pdf2MdEnvStatus> {
    return this.request<Pdf2MdEnvStatus>("GET", "/api/converters/pdf2md/status");
  }

  async listPendingDiffs(): Promise<PendingDiffSummary[]> {
    const payload = await this.request<{ pending_diffs: PendingDiffSummary[] }>(
      "GET",
      "/api/pending-diffs",
    );
    return payload.pending_diffs;
  }

  async getPendingDiff(diffId: string): Promise<PendingDiffSummary | null> {
    try {
      return await this.request<PendingDiffSummary>(
        "GET",
        `/api/pending-diffs/${encodeURIComponent(diffId)}`,
      );
    } catch (error) {
      if (error instanceof DaemonRequestError && error.status === 404) {
        return null;
      }
      throw error;
    }
  }

  async pendingDiffPatch(diffId: string): Promise<string> {
    const response = await fetch(
      `${this.baseUrl}/api/pending-diffs/${encodeURIComponent(diffId)}/patch`,
      { headers: this.headers() },
    );
    if (!response.ok) {
      throw await this.toError(response);
    }
    const text = await response.text();
    try {
      const payload = JSON.parse(text) as { patch?: unknown };
      if (typeof payload.patch === "string") {
        return payload.patch;
      }
    } catch {
      // fall back to the raw body
    }
    return text;
  }

  async acceptPendingDiff(diffId: string): Promise<Record<string, unknown>> {
    return this.request<Record<string, unknown>>(
      "POST",
      `/api/pending-diffs/${encodeURIComponent(diffId)}/accept`,
    );
  }

  async rejectPendingDiff(diffId: string): Promise<Record<string, unknown>> {
    return this.request<Record<string, unknown>>(
      "POST",
      `/api/pending-diffs/${encodeURIComponent(diffId)}/reject`,
    );
  }

  async listModelProviders(): Promise<ModelCatalog> {
    return this.request<ModelCatalog>("GET", "/api/model-providers");
  }

  async setDefaultModel(
    selection: ModelSelection | null,
    scope: "global" | "workspace" = "global",
  ): Promise<ModelCatalog> {
    return this.request<ModelCatalog>(
      "PUT",
      "/api/model-providers/default-selection",
      {
        provider_id: selection?.provider_id ?? null,
        model_id: selection?.model_id ?? null,
        scope,
      },
    );
  }

  async getSettings(): Promise<AppSettings> {
    return this.request<AppSettings>("GET", "/api/settings");
  }

  async updateSettings(
    body: Record<string, unknown>,
  ): Promise<AppSettings & { restart_required?: boolean }> {
    return this.request<AppSettings & { restart_required?: boolean }>(
      "POST",
      "/api/settings",
      body,
    );
  }

  async testPdf2MdConverter(overrides?: {
    python_path?: string;
    pipeline_path?: string;
    retry_path?: string;
  }): Promise<ConverterTestResult> {
    return this.request<ConverterTestResult>(
      "POST",
      "/api/settings/test-converter",
      overrides,
    );
  }

  async contextUsage(threadId: string): Promise<ContextUsage> {
    return this.request<ContextUsage>(
      "GET",
      `/api/agent/threads/${encodeURIComponent(threadId)}/context-usage`,
    );
  }

  async listMemory(): Promise<MemoryOverview> {
    return this.request<MemoryOverview>("GET", "/api/memory");
  }

  async readMemoryView(fileName: string): Promise<MemoryViewContent> {
    return this.request<MemoryViewContent>(
      "GET",
      `/api/memory/views/${encodeURIComponent(fileName)}`,
    );
  }

  async readMemoryEntry(memoryId: string): Promise<MemoryEntryDetail> {
    return this.request<MemoryEntryDetail>(
      "GET",
      `/api/memory/${encodeURIComponent(memoryId)}`,
    );
  }

  async deleteMemory(memoryId: string): Promise<{ deleted: string }> {
    return this.request<{ deleted: string }>(
      "DELETE",
      `/api/memory/${encodeURIComponent(memoryId)}`,
    );
  }

  async listKnowledgeBases(): Promise<KnowledgeBaseListResponse> {
    return this.request<KnowledgeBaseListResponse>("GET", "/api/kbs");
  }

  async switchKnowledgeBase(target: {
    name?: string;
    path?: string;
  }): Promise<KnowledgeBaseSwitchResponse> {
    return this.request<KnowledgeBaseSwitchResponse>("POST", "/api/kbs/switch", target);
  }

  async workspaceTree(): Promise<WorkspaceTreeEntry[]> {
    return this.request<WorkspaceTreeEntry[]>("GET", "/api/workspace/tree");
  }

  async workspaceFile(path: string): Promise<string> {
    const response = await fetch(
      `${this.baseUrl}/api/workspace/file?path=${encodeURIComponent(path)}`,
      {
        headers: this.headers(),
        signal: AbortSignal.timeout(REQUEST_TIMEOUT_MS),
      },
    );
    if (!response.ok) {
      throw await this.toError(response);
    }
    const contentType = response.headers.get("content-type")?.toLowerCase() ?? "";
    if (
      contentType.includes("application/pdf") ||
      contentType.includes("application/octet-stream")
    ) {
      throw new DaemonRequestError(
        "binary or PDF file cannot be opened as plain text in terminal",
        422,
      );
    }
    return response.text();
  }

  async workspaceEdit(
    path: string,
    content: string,
  ): Promise<WorkspaceEditResult> {
    return this.request<WorkspaceEditResult>("POST", "/api/workspace/edit", {
      path,
      content,
    });
  }

  async searchWorkspace(
    query: string,
    limit = 20,
  ): Promise<WorkspaceSearchHit[]> {
    return this.request<WorkspaceSearchHit[]>(
      "GET",
      `/api/search?q=${encodeURIComponent(query)}&limit=${limit}`,
    );
  }

  async *streamEvents(
    runId: string,
    after = 0,
    signal?: AbortSignal,
  ): AsyncGenerator<AgentEvent> {
    const response = await fetch(
      `${this.baseUrl}/api/agent/runs/${encodeURIComponent(runId)}/stream?after=${after}`,
      { headers: this.headers(), signal },
    );
    if (!response.ok || !response.body) {
      throw await this.toError(response);
    }
    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    const parser = new SseParser();
    try {
      while (true) {
        const { done, value } = await reader.read();
        if (done) {
          break;
        }
        for (const event of parser.push(decoder.decode(value, { stream: true }))) {
          yield event as AgentEvent;
        }
      }
      for (const event of parser.finish()) {
        yield event as AgentEvent;
      }
    } finally {
      reader.releaseLock();
    }
  }

  private headers(json = false): Record<string, string> {
    const headers: Record<string, string> = {
      Authorization: `Bearer ${this.token}`,
    };
    if (json) {
      headers["Content-Type"] = "application/json";
    }
    return headers;
  }

  private async request<T>(
    method: string,
    path: string,
    body?: unknown,
  ): Promise<T> {
    const response = await fetch(`${this.baseUrl}${path}`, {
      method,
      headers: this.headers(body !== undefined),
      body: body === undefined ? undefined : JSON.stringify(body),
      signal: AbortSignal.timeout(REQUEST_TIMEOUT_MS),
    });
    if (!response.ok) {
      throw await this.toError(response);
    }
    return (await response.json()) as T;
  }

  private async toError(response: Response): Promise<DaemonRequestError> {
    let detail = response.statusText;
    try {
      const payload = (await response.json()) as { detail?: unknown };
      if (payload.detail !== undefined) {
        detail =
          typeof payload.detail === "string"
            ? payload.detail
            : JSON.stringify(payload.detail);
      }
    } catch {
      // keep the status text
    }
    return new DaemonRequestError(
      `daemon request failed (${response.status}): ${detail}`,
      response.status,
    );
  }
}
