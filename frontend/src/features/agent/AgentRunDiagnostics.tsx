import { useEffect, useState } from "react";
import { getJson } from "../../lib/product-api";
import { useI18n, type MessageKey } from "../../i18n";
import type { AgentDiagnostics, AgentSpan, AgentUsageSegment } from "../../types";

type AgentRunDiagnosticsProps = {
  runId: string;
  /** 每段流的用量，唯一允许的展示位置就是本诊断面板。 */
  usageSegments?: AgentUsageSegment[];
};

/**
 * One compact stats line per settled run (model · model calls | LLM and tool
 * time | first-token average · throughput | cache hit | token totals). The
 * derived rates only appear on a succeeded run that accounted at least one
 * model call; the per-round table always shows the raw spans. The line wraps
 * freely with the sidebar width; clicking it expands that table.
 */
export function AgentRunDiagnostics({ runId, usageSegments }: AgentRunDiagnosticsProps) {
  const { language, t } = useI18n();
  const [diagnostics, setDiagnostics] = useState<AgentDiagnostics | null>(null);

  useEffect(() => {
    let active = true;
    void getJson<AgentDiagnostics>(
      `/api/agent/runs/${encodeURIComponent(runId)}/diagnostics`,
    )
      .then((value) => {
        if (active) setDiagnostics(value);
      })
      .catch(() => {
        // A run without diagnostics simply shows no stats line.
      });
    return () => {
      active = false;
    };
  }, [runId]);

  const usage = diagnostics?.usage;
  if (!diagnostics || !usage) return null;

  const modelSpans = diagnostics.spans.filter((span) => span.kind === "model");
  const toolSpans = diagnostics.spans.filter((span) => span.kind === "tool");
  const segments = summarySegments(diagnostics, modelSpans, toolSpans, usage, t);
  if (segments.length === 0) return null;

  const thread = diagnostics.thread_summary;
  const inLabel = t("diag.in");
  const outLabel = t("diag.out");
  const cachedLabel = t("diag.cached");
  const runsLabel = thread
    ? (language === "en" && thread.run_count === 1 ? "1 run" : `${thread.run_count} ${t("threads.runs")}`)
    : "";

  return (
    <details className="agent-run-diagnostics">
      <summary className="agent-run-summary">
        {segments.map((segment, index) => (
          <span className="agent-run-segment" key={`${segment}-${index}`}>
            {index > 0 && <span className="agent-run-sep">|</span>}
            {segment}
          </span>
        ))}
      </summary>
      <div className="agent-run-detail">
        <dl>
          <dt>{t("diag.model")}</dt><dd>{diagnostics.model || t("diag.noModelCall")}</dd>
          <dt>{t("diag.latency")}</dt><dd>{Math.round(usage.elapsed_seconds * 1000)} ms</dd>
          <dt>{t("diag.tokens")}</dt>
          <dd title={`${usage.input_tokens} ${inLabel} · ${usage.output_tokens} ${outLabel}${
            usage.cached_input_tokens ? ` · ${usage.cached_input_tokens} ${cachedLabel}` : ""
          }`}>
            {formatTokens(usage.input_tokens)} {inLabel} · {formatTokens(usage.output_tokens)} {outLabel}
            {usage.cached_input_tokens
              ? ` · ${formatTokens(usage.cached_input_tokens)} ${cachedLabel} (${hitRate(usage.cached_input_tokens, usage.input_tokens)})`
              : ""}
          </dd>
          <dt>{t("diag.tools")}</dt>
          <dd>
            {usage.tool_calls_started ?? usage.tool_calls} {t("diag.started")} ·{" "}
            {usage.tool_calls_completed ?? usage.tool_calls} {t("diag.completed")} ·{" "}
            {usage.tool_calls_failed ?? 0} {t("diag.failed")} ·{" "}
            {usage.tool_calls_cancelled ?? 0} {t("diag.cancelled")}
          </dd>
          {(usageSegments?.length ?? 0) > 0 && (
            <>
              <dt>{t("diag.segments")}</dt>
              <dd>
                {usageSegments?.map((entry, index) => (
                  <span
                    key={entry.event_id ?? `segment-${index}`}
                    title={`${entry.segment.input_tokens} ${inLabel} / ${entry.segment.output_tokens} ${outLabel}`}
                  >
                    {index > 0 && " · "}
                    #{index + 1} {formatTokens(entry.segment.input_tokens)} {inLabel} /{" "}
                    {formatTokens(entry.segment.output_tokens)} {outLabel} (
                    {formatSeconds(entry.segment.elapsed_seconds * 1000)})
                  </span>
                ))}
              </dd>
            </>
          )}
          {diagnostics.checkpoint && (
            <>
              <dt>{t("diag.checkpoint")}</dt>
              <dd>
                {diagnostics.checkpoint.backend} ·{" "}
                {diagnostics.checkpoint.id ?? t("diag.none")} ·{" "}
                {formatBytes(diagnostics.checkpoint.file_bytes)}
              </dd>
            </>
          )}
        </dl>
        {thread && (
          <p className="agent-run-thread-summary">
            {runsLabel} · {formatTokens(thread.total_input_tokens)} {inLabel} ·{" "}
            {formatTokens(thread.total_output_tokens)} {outLabel} ·{" "}
            {formatTokens(thread.total_cached_input_tokens)} {cachedLabel} ·{" "}
            {t("diag.avgHit")} {Math.round(thread.avg_cache_hit_rate * 100)}%
          </p>
        )}
        {modelSpans.length > 0 && (
          <table className="agent-run-spans">
            <thead>
              <tr>
                <th>{t("diag.round")}</th><th>{inLabel}</th><th>{outLabel}</th><th>{cachedLabel}</th><th>{t("diag.hit")}</th><th>{t("diag.duration")}</th>
              </tr>
            </thead>
            <tbody>
              {modelSpans.map((span, index) => (
                <tr key={span.span_id}>
                  <td>{index + 1}</td>
                  <td title={String(span.input_tokens)}>{formatTokens(span.input_tokens)}</td>
                  <td title={String(span.output_tokens)}>{formatTokens(span.output_tokens)}</td>
                  <td title={String(span.cached_input_tokens ?? 0)}>
                    {formatTokens(span.cached_input_tokens ?? 0)}
                  </td>
                  <td>{hitRate(span.cached_input_tokens ?? 0, span.input_tokens)}</td>
                  <td>{Math.round(span.duration_ms ?? 0)} ms</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </details>
  );
}

type Translate = (key: MessageKey) => string;

function summarySegments(
  diagnostics: AgentDiagnostics,
  modelSpans: AgentSpan[],
  toolSpans: AgentSpan[],
  usage: AgentDiagnostics["usage"],
  t: Translate,
): string[] {
  const segments: string[] = [];
  // 只数本 run 的模型调用 span（usage.model_calls 混着 LangGraph 超步，span 才是可靠
  // 计数）。会话轮次不进摘要头：thread_summary.run_count 是请求时对整条会话现算的，而
  // 本卡片每次挂载都重新取，会话恢复会把历史卡片整体重挂——昨天那个 run 的"7轮"今天
  // 就成了"11轮"。追溯性变化的数字不该钉在已落定的 run 上；展开详情里那次 runs 计数说
  // 的本来就是整条会话，是诚实的，保留。
  const steps = modelSpans.length;
  const head = [
    diagnostics.model,
    steps > 0 ? fill(t("chat.diagSteps"), steps) : "",
  ].filter(Boolean).join(" · ");
  if (head) segments.push(head);

  const llmMs = sumDuration(modelSpans);
  const toolMs = sumDuration(toolSpans);
  const timing = [
    llmMs > 0 ? fill(t("chat.diagLlm"), formatSeconds(llmMs)) : "",
    toolMs > 0 ? fill(t("chat.diagToolTime"), formatSeconds(toolMs)) : "",
  ].filter(Boolean).join(" · ");
  if (timing) segments.push(timing);

  // 派生比值只在"跑完且真的记到了模型调用"时才有意义。span 的 duration_ms 是观测窗口
  // （同一 model_call_id 首末 chunk 之间），一次爆发或中途断流只有几毫秒，除出来就是
  // 68k tok/s。失败 run 上可信的是状态、错误类型、工具计数与墙钟，不是这些比值。
  // 下面那张按轮的表照旧渲染缓存/命中两列，所以信息没丢，只是不在摘要里冒充结论。
  const derivedRates = usage.model_calls > 0 && diagnostics.status === "succeeded";
  const throughput = derivedRates && llmMs > 0 && usage.output_tokens > 0
    ? `${Math.round(usage.output_tokens / (llmMs / 1000))} tok/s`
    : "";
  const speed = [throughput].filter(Boolean).join(" · ");
  if (speed) segments.push(speed);

  if (derivedRates && usage.cached_input_tokens && usage.input_tokens > 0) {
    segments.push(fill(t("chat.diagCache"), hitRate(usage.cached_input_tokens, usage.input_tokens).replace("%", "")));
  }
  const totals = [
    usage.input_tokens > 0 ? fill(t("chat.diagInput"), formatTokens(usage.input_tokens)) : "",
    usage.output_tokens > 0 ? fill(t("chat.diagOutput"), formatTokens(usage.output_tokens)) : "",
  ].filter(Boolean).join(" · ");
  if (totals) segments.push(totals);
  return segments;
}

function fill(template: string, value: string | number): string {
  return template.replace("{n}", String(value)).replace("{t}", String(value)).replace("{p}", String(value));
}

function sumDuration(spans: AgentSpan[]): number {
  return spans.reduce((total, span) => total + (span.duration_ms ?? 0), 0);
}

/** 50s / 45.6s / 2.5s — one decimal, trailing .0 dropped. */
function formatSeconds(ms: number): string {
  const rounded = Math.round((ms / 1000) * 10) / 10;
  return `${Number.isInteger(rounded) ? rounded : rounded.toFixed(1)}s`;
}

/** 340 / 43.1K / 12M / 57.3M — K above 1000, M above 1M, one decimal below 100 units. */
export function formatTokens(value: number): string {
  if (value < 1000) return String(value);
  // 999,500 起四舍五入就是 1M，别显示成 1000K。
  const million = value >= 999_500;
  const scaled = million ? value / 1_000_000 : value / 1_000;
  const rounded = scaled >= 100 ? Math.round(scaled) : Math.round(scaled * 10) / 10;
  return `${Number.isInteger(rounded) ? rounded : rounded.toFixed(1)}${million ? "M" : "K"}`;
}

/** checkpoints.sqlite 体积：1 KB 以下按字节报，往上 KB/MB 各留一位小数。 */
function formatBytes(value: number): string {
  if (value < 1024) return `${value} B`;
  const kb = value / 1024;
  if (kb < 1024) return `${Math.round(kb * 10) / 10} KB`;
  return `${Math.round((kb / 1024) * 10) / 10} MB`;
}

function hitRate(part: number, whole: number): string {
  if (whole <= 0) return "—";
  return `${Math.round((part / whole) * 100)}%`;
}
