import { getJson, postJson, streamUrl } from "./product-api";
import type {
  AgentRun,
  BackgroundJob,
  BackgroundJobListResponse,
  BackgroundJobStatus,
  ConverterTestResult,
  Pdf2MdEnvStatus,
} from "../types";

export const PDF2MD_STAGES = [
  "parse",
  "filter",
  "panels",
  "descriptions",
  "tables",
  "prepare",
  "extract",
  "assemble",
] as const;

export function isJobBadgeCandidate(status: BackgroundJobStatus): boolean {
  return status === "queued" || status === "running" || status === "partial_failed";
}

export async function listJobs(params?: {
  status?: BackgroundJobStatus;
  source_id?: string;
  limit?: number;
}): Promise<BackgroundJobListResponse> {
  const search = new URLSearchParams();
  if (params?.status) search.set("status", params.status);
  if (params?.source_id) search.set("source_id", params.source_id);
  if (params?.limit !== undefined) search.set("limit", String(params.limit));
  const query = search.toString();
  return getJson<BackgroundJobListResponse>(query ? `/api/jobs?${query}` : "/api/jobs");
}

export async function getJob(jobId: string): Promise<BackgroundJob> {
  return getJson<BackgroundJob>(`/api/jobs/${encodeURIComponent(jobId)}`);
}

export async function startPdf2MdJob(
  sourceId: string,
  options?: { resume?: boolean },
): Promise<BackgroundJob> {
  return postJson<BackgroundJob>("/api/jobs/pdf2md", {
    source_id: sourceId,
    resume: options?.resume ?? false,
  });
}

export async function retryJob(jobId: string): Promise<BackgroundJob> {
  return postJson<BackgroundJob>(`/api/jobs/${encodeURIComponent(jobId)}/retry`, {});
}

export async function publishPartialJob(jobId: string): Promise<BackgroundJob> {
  return postJson<BackgroundJob>(`/api/jobs/${encodeURIComponent(jobId)}/publish-partial`, {});
}

export async function cancelJob(jobId: string): Promise<BackgroundJob> {
  return postJson<BackgroundJob>(`/api/jobs/${encodeURIComponent(jobId)}/cancel`, {});
}

export async function detachJobWait(runId: string): Promise<AgentRun> {
  return postJson<AgentRun>(
    `/api/agent/runs/${encodeURIComponent(runId)}/detach-job-wait`,
    {},
  );
}

export async function testPdf2MdConverter(body?: {
  python_path?: string;
  pipeline_path?: string;
  retry_path?: string;
}): Promise<ConverterTestResult> {
  return postJson<ConverterTestResult>("/api/settings/test-converter", body ?? {});
}

export async function getPdf2MdEnvStatus(): Promise<Pdf2MdEnvStatus> {
  return getJson<Pdf2MdEnvStatus>("/api/converters/pdf2md/status");
}

export async function installPdf2MdEnv(body?: {
  use_hf_mirror?: boolean;
  device?: "cpu" | "cuda";
  pre_download_models?: boolean;
  auto_enable?: boolean;
}): Promise<BackgroundJob> {
  return postJson<BackgroundJob>("/api/converters/pdf2md/install", body ?? {});
}

export async function uninstallPdf2MdEnv(): Promise<{
  uninstalled: boolean;
  freed_bytes: number;
  status: Pdf2MdEnvStatus;
}> {
  return postJson("/api/converters/pdf2md/uninstall", {});
}

export function jobsStreamUrl(): string {
  return streamUrl("/api/jobs/stream");
}
