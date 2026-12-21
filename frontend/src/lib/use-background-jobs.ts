import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { isJobBadgeCandidate, jobsStreamUrl, listJobs } from "./jobs-api";
import type { BackgroundJob, BackgroundJobEvent } from "../types";

export function upsertBackgroundJob(
  jobs: BackgroundJob[],
  incoming: BackgroundJob,
): BackgroundJob[] {
  const index = jobs.findIndex((item) => item.job_id === incoming.job_id);
  if (index < 0) return [incoming, ...jobs];
  const next = [...jobs];
  next[index] = incoming;
  return next;
}

export function mergeBackgroundJobEvent(
  jobs: BackgroundJob[],
  event: BackgroundJobEvent,
): BackgroundJob[] {
  if (event.job) {
    return upsertBackgroundJob(jobs, event.job);
  }
  const index = jobs.findIndex((item) => item.job_id === event.job_id);
  if (index >= 0) {
    const existing = jobs[index];
    const updated: BackgroundJob = {
      ...existing,
      status: event.status ?? existing.status,
      stage: event.stage ?? existing.stage,
      progress: event.progress ?? existing.progress,
      source_id: event.source_id !== undefined ? event.source_id : existing.source_id,
      thread_id: event.thread_id !== undefined ? event.thread_id : existing.thread_id,
      run_id: event.run_id !== undefined ? event.run_id : existing.run_id,
      error_message: event.error_message !== undefined ? event.error_message : existing.error_message,
      updated_at: event.timestamp ?? new Date().toISOString(),
    };
    const next = [...jobs];
    next[index] = updated;
    return next;
  }
  const created: BackgroundJob = {
    job_id: event.job_id,
    kind: event.kind ?? "pdf2md",
    status: event.status ?? "queued",
    source_id: event.source_id ?? null,
    thread_id: event.thread_id ?? null,
    run_id: event.run_id ?? null,
    stage: event.stage ?? "queued",
    progress: event.progress ?? {
      stage: event.stage ?? "queued",
      stage_index: 0,
      stage_total: 8,
      panels_done: 0,
      panels_total: 0,
      failed_panels: [],
      message: "",
      percent: 0,
    },
    manifest_path: null,
    result: {},
    error_message: event.error_message ?? null,
    resume: false,
    params: {},
    created_at: event.timestamp ?? new Date().toISOString(),
    updated_at: event.timestamp ?? new Date().toISOString(),
    started_at: null,
    finished_at: null,
  };
  return [created, ...jobs];
}

export function useBackgroundJobs(options?: { enabled?: boolean; reconnectKey?: number }) {
  const enabled = options?.enabled ?? true;
  const reconnectKey = options?.reconnectKey ?? 0;
  const [jobs, setJobs] = useState<BackgroundJob[]>([]);
  const [loading, setLoading] = useState(enabled);
  const [error, setError] = useState<string | null>(null);
  const mountedRef = useRef(true);

  const refresh = useCallback(async () => {
    if (!enabled) return;
    setLoading(true);
    try {
      const response = await listJobs({ limit: 50 });
      if (!mountedRef.current) return;
      setJobs(Array.isArray(response.jobs) ? response.jobs : []);
      setError(null);
    } catch (err) {
      if (!mountedRef.current) return;
      setError(err instanceof Error ? err.message : "failed to load jobs");
    } finally {
      if (mountedRef.current) setLoading(false);
    }
  }, [enabled]);

  const upsertJob = useCallback((job: BackgroundJob) => {
    setJobs((current) => upsertBackgroundJob(current, job));
  }, []);

  useEffect(() => {
    mountedRef.current = true;
    if (!enabled) return () => { mountedRef.current = false; };
    setJobs([]);
    void refresh();

    if (typeof EventSource === "undefined") {
      return () => {
        mountedRef.current = false;
      };
    }

    let source: EventSource | null = null;
    let reconnectTimer: number | undefined;
    let disposed = false;

    const connect = () => {
      if (disposed) return;
      source = new EventSource(jobsStreamUrl());
      const onUpdate = (message: MessageEvent<string>) => {
        try {
          const payload = JSON.parse(message.data) as BackgroundJobEvent;
          if (!payload?.job_id) return;
          setJobs((current) => mergeBackgroundJobEvent(current, payload));
        } catch {
          // Ignore malformed job SSE frames.
        }
      };
      source.addEventListener("background_job_updated", onUpdate as EventListener);
      source.onerror = () => {
        source?.close();
        source = null;
        if (!disposed) {
          reconnectTimer = window.setTimeout(() => {
            void refresh();
            connect();
          }, 2500);
        }
      };
    };

    connect();

    return () => {
      disposed = true;
      mountedRef.current = false;
      if (reconnectTimer !== undefined) window.clearTimeout(reconnectTimer);
      source?.close();
    };
  }, [enabled, refresh, reconnectKey]);

  const badgeCount = useMemo(
    () => jobs.filter((job) => isJobBadgeCandidate(job.status)).length,
    [jobs],
  );

  return { jobs, loading, error, badgeCount, refresh, upsertJob };
}
