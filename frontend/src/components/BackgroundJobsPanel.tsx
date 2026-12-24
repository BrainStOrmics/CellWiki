import { useEffect, useState, type FormEvent } from "react";
import {
  AlertTriangle,
  CheckCircle2,
  Clock,
  FileScan,
  LoaderCircle,
  Play,
  RefreshCw,
  RotateCcw,
  UploadCloud,
  X,
  XCircle,
} from "lucide-react";
import { useI18n, type MessageKey } from "../i18n";
import {
  cancelJob,
  PDF2MD_STAGES,
  publishPartialJob,
  retryJob,
  startPdf2MdJob,
} from "../lib/jobs-api";
import { useBackgroundJobs } from "../lib/use-background-jobs";
import type { BackgroundJob, BackgroundJobStatus } from "../types";

export type BackgroundJobsPanelProps = {
  onClose?: () => void;
  onOpenSettings?: () => void;
  rawSources?: string[];
  jobs?: BackgroundJob[];
  loading?: boolean;
  error?: string | null;
  onRefresh?: () => Promise<void> | void;
  onJobUpdated?: (job: BackgroundJob) => void;
};

const ACTIONABLE_KINDS = new Set(["pdf2md", "literature_download"]);
const STAGE_KEYS: Record<string, MessageKey> = {
  queued: "jobs.stage.queued",
  parse: "jobs.stage.parse",
  filter: "jobs.stage.filter",
  panels: "jobs.stage.panels",
  descriptions: "jobs.stage.descriptions",
  tables: "jobs.stage.tables",
  prepare: "jobs.stage.prepare",
  extract: "jobs.stage.extract",
  assemble: "jobs.stage.assemble",
};

const STATUS_KEYS: Record<BackgroundJobStatus, MessageKey> = {
  queued: "jobs.status.queued",
  running: "jobs.status.running",
  partial_failed: "jobs.status.partial_failed",
  succeeded: "jobs.status.succeeded",
  failed: "jobs.status.failed",
  cancelled: "jobs.status.cancelled",
};

function stageIndexFor(job: BackgroundJob): number {
  const fromName = PDF2MD_STAGES.indexOf(job.stage as (typeof PDF2MD_STAGES)[number]);
  if (fromName >= 0) return fromName;
  if (typeof job.progress?.stage_index === "number" && job.progress.stage_index > 0) {
    return Math.min(PDF2MD_STAGES.length - 1, job.progress.stage_index - 1);
  }
  return -1;
}

export function BackgroundJobsPanel({
  onClose,
  onOpenSettings,
  rawSources,
  jobs: externalJobs,
  loading: externalLoading,
  error: externalError,
  onRefresh,
  onJobUpdated,
}: BackgroundJobsPanelProps) {
  const { t } = useI18n();
  const controlled = externalJobs !== undefined;
  const internal = useBackgroundJobs({ enabled: !controlled });

  const jobs = controlled ? externalJobs : internal.jobs;
  const loading = controlled ? Boolean(externalLoading) : internal.loading;
  const loadError = controlled ? (externalError ?? null) : internal.error;

  const [sourceIdInput, setSourceIdInput] = useState("");
  const [resumeFlag, setResumeFlag] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [actionBusyId, setActionBusyId] = useState<string | null>(null);
  const [actionError, setActionError] = useState<string | null>(null);

  useEffect(() => {
    if (!onClose) return;
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key !== "Escape") return;
      event.preventDefault();
      event.stopPropagation();
      onClose();
    };
    window.addEventListener("keydown", onKeyDown, { capture: true });
    return () => window.removeEventListener("keydown", onKeyDown, { capture: true });
  }, [onClose]);

  const handleRefresh = () => {
    setActionError(null);
    if (controlled) {
      void onRefresh?.();
    } else {
      void internal.refresh();
    }
  };

  const applyJobUpdate = (job: BackgroundJob) => {
    if (controlled) {
      onJobUpdated?.(job);
    } else {
      internal.upsertJob(job);
    }
  };

  async function handleStartPdf2Md(event: FormEvent) {
    event.preventDefault();
    const trimmed = sourceIdInput.trim();
    if (!trimmed || submitting) return;
    setSubmitting(true);
    setActionError(null);
    try {
      const created = await startPdf2MdJob(trimmed, { resume: resumeFlag });
      applyJobUpdate(created);
      setSourceIdInput("");
      setResumeFlag(false);
    } catch (err) {
      setActionError(err instanceof Error ? err.message : t("jobs.loadError"));
    } finally {
      setSubmitting(false);
    }
  }

  async function runJobAction(jobId: string, action: () => Promise<BackgroundJob>) {
    setActionBusyId(jobId);
    setActionError(null);
    try {
      const updated = await action();
      applyJobUpdate(updated);
    } catch (err) {
      setActionError(err instanceof Error ? err.message : t("jobs.loadError"));
    } finally {
      setActionBusyId(null);
    }
  }

  return (
    <section className="jobs-drawer" role="region" aria-label={t("jobs.title")} data-testid="background-jobs-panel">
      <header className="jobs-drawer-header">
        <div className="jobs-drawer-title">
          <strong><FileScan size={15} /> {t("jobs.title")}</strong>
          <small>{t("jobs.subtitle")}</small>
        </div>
        <div className="jobs-drawer-header-actions">
          <button
            type="button"
            className="icon-button"
            onClick={handleRefresh}
            disabled={loading}
            title={t("jobs.refresh")}
            aria-label={t("jobs.refresh")}
          >
            <RefreshCw size={14} className={loading ? "spinning" : undefined} />
          </button>
          {onClose && (
            <button
              type="button"
              className="icon-button"
              onClick={onClose}
              title={t("common.close")}
              aria-label={t("common.close")}
            >
              <X size={15} />
            </button>
          )}
        </div>
      </header>

      <form className="jobs-start-form" onSubmit={(event) => void handleStartPdf2Md(event)}>
        <div className="jobs-start-label">{t("jobs.startTitle")}</div>
        <div className="jobs-start-row">
          <input
            type="text"
            data-testid="pdf2md-source-id-input"
            list={rawSources && rawSources.length > 0 ? "pdf2md-raw-sources" : undefined}
            value={sourceIdInput}
            onChange={(event) => setSourceIdInput(event.target.value)}
            placeholder={t("jobs.sourceIdPlaceholder")}
            disabled={submitting}
          />
          {rawSources && rawSources.length > 0 && (
            <datalist id="pdf2md-raw-sources">
              {rawSources.map((sourceId) => (
                <option key={sourceId} value={sourceId} />
              ))}
            </datalist>
          )}
          <button
            type="submit"
            data-testid="pdf2md-submit-btn"
            className="jobs-start-submit"
            disabled={submitting || !sourceIdInput.trim()}
          >
            {submitting ? <LoaderCircle size={13} className="spin" /> : <Play size={13} />}
            {submitting ? t("jobs.starting") : t("jobs.startSubmit")}
          </button>
        </div>
        <label className="jobs-resume-toggle">
          <input
            type="checkbox"
            data-testid="pdf2md-resume-checkbox"
            checked={resumeFlag}
            onChange={(event) => setResumeFlag(event.target.checked)}
            disabled={submitting}
          />
          <span>{t("jobs.resumeOption")}</span>
        </label>
      </form>

      {(actionError || loadError) && (
        <div className="jobs-error-banner" role="alert" data-testid="jobs-error-banner">
          <XCircle size={14} />
          <span>{actionError || loadError}</span>
          {onOpenSettings && /pdf2md|converter|not enabled|not configured|未启用|未配置/i.test(actionError || loadError || "") && (
            <button
              type="button"
              className="inline-settings-jump"
              onClick={() => {
                onClose?.();
                onOpenSettings();
              }}
            >
              {t("jobs.openConverterSettings")}
            </button>
          )}
        </div>
      )}

      <div className="jobs-list">
        {loading && jobs.length === 0 ? (
          <div className="jobs-empty-state">
            <LoaderCircle size={15} className="spin" />
            <span>{t("jobs.loading")}</span>
          </div>
        ) : jobs.length === 0 ? (
          <div className="jobs-empty-state" data-testid="jobs-empty">
            <span>{t("jobs.empty")}</span>
          </div>
        ) : (
          jobs.map((job) => {
            const activeStageIndex = stageIndexFor(job);
            const busy = actionBusyId === job.job_id;
            const panelsTotal = job.progress?.panels_total ?? 0;
            const panelsDone = job.progress?.panels_done ?? 0;
            const failedPanels = job.progress?.failed_panels ?? [];
            const percent = Math.max(0, Math.min(100, job.progress?.percent ?? (job.status === "succeeded" ? 100 : 0)));
            const canRetry =
              ACTIONABLE_KINDS.has(job.kind)
              && (job.status === "partial_failed" || job.status === "failed" || job.status === "cancelled");
            const canPublishPartial = job.kind === "pdf2md" && job.status === "partial_failed";
            const canCancel = job.status === "queued" || job.status === "running";

            const kindLabel = job.kind === "literature_download"
              ? t("jobs.kind.literature_download")
              : job.kind === "pdf2md_setup"
                ? t("jobs.kind.pdf2md_setup")
                : t("jobs.kind.pdf2md");

            return (
              <article
                key={job.job_id}
                className={`job-card status-${job.status}`}
                data-testid={`job-card-${job.job_id}`}
              >
                <div className="job-card-head">
                  <div className="job-card-meta">
                    <span className="job-kind-badge">
                      {kindLabel}
                    </span>
                    <strong className="job-source-id">{job.source_id || job.job_id}</strong>
                    <code className="job-id-code">{job.job_id}</code>
                  </div>
                  <span className={`job-status-pill is-${job.status}`}>
                    {job.status === "running" && <LoaderCircle size={11} className="spin" />}
                    {job.status === "queued" && <Clock size={11} />}
                    {job.status === "succeeded" && <CheckCircle2 size={11} />}
                    {job.status === "partial_failed" && <AlertTriangle size={11} />}
                    {(job.status === "failed" || job.status === "cancelled") && <XCircle size={11} />}
                    {t(STATUS_KEYS[job.status])}
                  </span>
                </div>

                {job.status === "queued" && (
                  <div className="job-queue-hint">{t("jobs.queueHint")}</div>
                )}

                <div className="job-progress-wrap">
                  <div className="job-progress-bar" aria-label={`${percent}%`}>
                    <div className="job-progress-fill" style={{ width: `${percent}%` }} />
                  </div>
                  <span className="job-progress-percent">{percent}%</span>
                </div>

                {job.kind === "pdf2md" && (
                  <ol className="job-stages" aria-label="pdf2md stages">
                    {PDF2MD_STAGES.map((stage, index) => {
                      let stateClass = "pending";
                      if (job.status === "succeeded") {
                        stateClass = "done";
                      } else if (activeStageIndex >= 0) {
                        if (index < activeStageIndex) {
                          stateClass = "done";
                        } else if (index === activeStageIndex) {
                          stateClass = job.status === "failed" || job.status === "partial_failed"
                            ? "failed"
                            : "active";
                        }
                      }
                      const stageKey = STAGE_KEYS[stage];
                      return (
                        <li key={stage} className={`job-stage-step is-${stateClass}`} title={stage}>
                          <span>{stageKey ? t(stageKey) : stage}</span>
                        </li>
                      );
                    })}
                  </ol>
                )}

                {panelsTotal > 0 && (
                  <div className="job-panels-line" data-testid={`job-panels-${job.job_id}`}>
                    {t("jobs.panelsProgress")
                      .replace("{done}", String(panelsDone))
                      .replace("{total}", String(panelsTotal))}
                  </div>
                )}

                {job.progress?.message && (
                  <p className="job-progress-message">{job.progress.message}</p>
                )}

                {failedPanels.length > 0 && (
                  <div className="job-failed-panels" data-testid={`job-failed-panels-${job.job_id}`}>
                    <strong>
                      <AlertTriangle size={12} />{" "}
                      {t("jobs.failedPanels").replace("{count}", String(failedPanels.length))}
                    </strong>
                    <ul>
                      {failedPanels.map((panel) => (
                        <li key={panel}><code>{panel}</code></li>
                      ))}
                    </ul>
                  </div>
                )}

                {job.error_message && (
                  <div className="job-error-message" data-testid={`job-error-${job.job_id}`}>
                    {job.error_message}
                  </div>
                )}

                {(canRetry || canPublishPartial || canCancel) && (
                  <div className="job-card-actions">
                    {canRetry && (
                      <button
                        type="button"
                        data-testid={`job-retry-${job.job_id}`}
                        disabled={busy}
                        onClick={() => void runJobAction(job.job_id, () => retryJob(job.job_id))}
                      >
                        <RotateCcw size={12} /> {t("jobs.actionRetry")}
                      </button>
                    )}
                    {canPublishPartial && (
                      <button
                        type="button"
                        data-testid={`job-publish-partial-${job.job_id}`}
                        className="primary"
                        disabled={busy}
                        onClick={() => void runJobAction(job.job_id, () => publishPartialJob(job.job_id))}
                      >
                        <UploadCloud size={12} /> {t("jobs.actionPublishPartial")}
                      </button>
                    )}
                    {canCancel && (
                      <button
                        type="button"
                        data-testid={`job-cancel-${job.job_id}`}
                        className="danger"
                        disabled={busy}
                        onClick={() => void runJobAction(job.job_id, () => cancelJob(job.job_id))}
                      >
                        <XCircle size={12} /> {t("jobs.actionCancel")}
                      </button>
                    )}
                  </div>
                )}
              </article>
            );
          })
        )}
      </div>
    </section>
  );
}
