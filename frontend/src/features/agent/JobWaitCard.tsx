import { useState } from "react";
import { ArrowUpRight, ExternalLink, LoaderCircle, Square } from "lucide-react";
import { useI18n, type MessageKey } from "../../i18n";
import { detachJobWait, PDF2MD_STAGES } from "../../lib/jobs-api";
import type { BackgroundJob, WaitingJobState } from "../../types";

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

export type JobWaitCardProps = {
  runId: string;
  waitingJob: WaitingJobState;
  liveJob?: BackgroundJob;
  onDetached?: (runId: string) => void;
  onStop?: () => void;
  onOpenJobs?: () => void;
};

export function JobWaitCard({
  runId,
  waitingJob,
  liveJob,
  onDetached,
  onStop,
  onOpenJobs,
}: JobWaitCardProps) {
  const { t } = useI18n();
  const [detaching, setDetaching] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const stage = liveJob?.stage || waitingJob.stage || "queued";
  const progress = liveJob?.progress ?? waitingJob.progress;
  const sourceId = liveJob?.source_id ?? waitingJob.source_id;
  const panelsDone = progress?.panels_done ?? 0;
  const panelsTotal = progress?.panels_total ?? 0;
  const stageIndex = Math.max(
    0,
    PDF2MD_STAGES.indexOf(stage as (typeof PDF2MD_STAGES)[number]) + 1
      || (progress?.stage_index ?? 0),
  );
  const stageTotal = progress?.stage_total || PDF2MD_STAGES.length;
  const percent = Math.max(0, Math.min(100, progress?.percent ?? 0));
  const stageLabel = STAGE_KEYS[stage] ? t(STAGE_KEYS[stage]) : stage;

  async function handleDetach() {
    if (detaching) return;
    setDetaching(true);
    setError(null);
    try {
      await detachJobWait(runId);
      onDetached?.(runId);
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    } finally {
      setDetaching(false);
    }
  }

  return (
    <div className="job-wait-card" role="region" data-testid="job-wait-card">
      <div className="job-wait-card-head">
        <span className="job-wait-card-title">
          <LoaderCircle size={14} className="spin" />
          <strong>{t("chat.waitingJobTitle")}</strong>
        </span>
        <span className="job-wait-card-badge">
          {t("chat.waitingJobStage")}: {stageLabel}
          {stageIndex > 0 && stageTotal > 0 ? ` (${stageIndex}/${stageTotal})` : ""}
        </span>
      </div>

      <p className="job-wait-card-hint">{t("chat.waitingJobHint")}</p>

      <div className="job-wait-card-meta">
        {sourceId && <span className="job-wait-source"><code>{sourceId}</code></span>}
        <span className="job-wait-id"><code>{waitingJob.job_id}</code></span>
        {panelsTotal > 0 && (
          <span className="job-wait-panels" data-testid="job-wait-panels">
            {t("jobs.panelsProgress")
              .replace("{done}", String(panelsDone))
              .replace("{total}", String(panelsTotal))}
          </span>
        )}
      </div>

      <div className="job-progress-wrap">
        <div className="job-progress-bar" aria-label={`${percent}%`}>
          <div className="job-progress-fill" style={{ width: `${percent}%` }} />
        </div>
        <span className="job-progress-percent">{percent}%</span>
      </div>

      {progress?.message && (
        <div className="job-wait-card-message">{progress.message}</div>
      )}

      {error && (
        <div className="job-wait-card-error" role="alert">{error}</div>
      )}

      <div className="job-wait-card-actions">
        <button
          type="button"
          className="job-wait-detach"
          data-testid="detach-job-wait-btn"
          disabled={detaching}
          onClick={() => void handleDetach()}
        >
          <ArrowUpRight size={13} />
          {detaching ? t("chat.waitingJobDetaching") : t("chat.waitingJobDetach")}
        </button>
        {onOpenJobs && (
          <button
            type="button"
            className="job-wait-open"
            onClick={onOpenJobs}
          >
            <ExternalLink size={12} />
            {t("chat.waitingJobOpenJobs")}
          </button>
        )}
        {onStop && (
          <button
            type="button"
            className="job-wait-stop"
            data-testid="stop-waiting-job-btn"
            disabled={detaching}
            onClick={onStop}
          >
            <Square size={12} />
            {t("chat.cancel")}
          </button>
        )}
      </div>
    </div>
  );
}
