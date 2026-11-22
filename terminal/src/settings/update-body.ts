import type { AppSettings } from "../api/types";

export const EDITABLE_SETTING_KEYS = [
  "log_level",
  "app_language",
  "agent_context_max_tokens",
  "auto_accept_pending_diffs",
] as const;

export type EditableSettingKey = (typeof EDITABLE_SETTING_KEYS)[number];

// Mirrors the daemon defaults in cellwiki.services.environment._DEFAULTS so a
// partial GET response never blanks a field the backend expects to be present.
const SETTING_DEFAULTS = {
  openai_base_url: "",
  openai_model: "",
  openai_api_protocol: null as string | null,
  log_level: "INFO",
  app_language: "zh-CN",
  agent_context_max_tokens: 512_000,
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
};

export function buildSettingsUpdateBody(
  current: AppSettings,
  changes: Partial<Record<EditableSettingKey, unknown>>,
): Record<string, unknown> {
  const body: Record<string, unknown> = {
    openai_base_url: current.openai_base_url ?? SETTING_DEFAULTS.openai_base_url,
    openai_model: current.openai_model ?? SETTING_DEFAULTS.openai_model,
    openai_api_protocol:
      current.openai_api_protocol ?? SETTING_DEFAULTS.openai_api_protocol,
    log_level: current.log_level ?? SETTING_DEFAULTS.log_level,
    app_language: current.app_language ?? SETTING_DEFAULTS.app_language,
    agent_context_max_tokens:
      current.agent_context_max_tokens ??
      SETTING_DEFAULTS.agent_context_max_tokens,
    agent_memory_enabled:
      current.agent_memory_enabled ?? SETTING_DEFAULTS.agent_memory_enabled,
    agent_memory_generate:
      current.agent_memory_generate ?? SETTING_DEFAULTS.agent_memory_generate,
    agent_memory_use:
      current.agent_memory_use ?? SETTING_DEFAULTS.agent_memory_use,
    agent_memory_auto_extract:
      current.agent_memory_auto_extract ??
      SETTING_DEFAULTS.agent_memory_auto_extract,
    agent_memory_debounce_minutes:
      current.agent_memory_debounce_minutes ??
      SETTING_DEFAULTS.agent_memory_debounce_minutes,
    agent_memory_min_idle_hours:
      current.agent_memory_min_idle_hours ??
      SETTING_DEFAULTS.agent_memory_min_idle_hours,
    agent_memory_max_age_days:
      current.agent_memory_max_age_days ??
      SETTING_DEFAULTS.agent_memory_max_age_days,
    agent_memory_max_threads_per_scan:
      current.agent_memory_max_threads_per_scan ??
      SETTING_DEFAULTS.agent_memory_max_threads_per_scan,
    agent_memory_extract_concurrency:
      current.agent_memory_extract_concurrency ??
      SETTING_DEFAULTS.agent_memory_extract_concurrency,
    agent_memory_daily_extractions:
      current.agent_memory_daily_extractions ??
      SETTING_DEFAULTS.agent_memory_daily_extractions,
    auto_accept_pending_diffs:
      current.auto_accept_pending_diffs ??
      SETTING_DEFAULTS.auto_accept_pending_diffs,
    ...changes,
    // The public settings never expose the secret; null keeps it unchanged and
    // false prevents an accidental clear on every unrelated edit.
    openai_api_key: null,
    clear_openai_api_key: false,
  };
  if (typeof body.openai_model !== "string" || body.openai_model.length === 0) {
    throw new Error("cannot update settings: no model configured");
  }
  return body;
}