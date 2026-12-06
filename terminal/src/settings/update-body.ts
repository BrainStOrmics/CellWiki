import type { AppSettings, SettingsScope } from "../api/types";

export const EDITABLE_SETTING_KEYS = [
  "log_level",
  "app_language",
  "agent_context_max_tokens",
  "auto_accept_pending_diffs",
  "agent_memory_enabled",
  "ui_theme",
  "ui_editor",
  "enable_external_research",
  "vlm_model",
  "converters.pdf2md.enabled",
  "converters.pdf2md.python_path",
  "converters.pdf2md.pipeline_path",
  "converters.pdf2md.retry_path",
  "converters.pdf2md.filter_size_kb",
  "converters.pdf2md.offline",
  "converters.pdf2md.use_hf_mirror",
  "converters.pdf2md.timeout_seconds",
  "research.unpaywall_email",
  "research.semantic_scholar_api_key_env",
  "research.default_max_results",
] as const;

export type EditableSettingKey = (typeof EDITABLE_SETTING_KEYS)[number];

export const GLOBAL_ONLY_SETTING_KEYS = new Set<EditableSettingKey>([
  "app_language",
  "ui_theme",
  "ui_editor",
  "vlm_model",
  "converters.pdf2md.enabled",
  "converters.pdf2md.python_path",
  "converters.pdf2md.pipeline_path",
  "converters.pdf2md.retry_path",
  "converters.pdf2md.filter_size_kb",
  "converters.pdf2md.offline",
  "converters.pdf2md.use_hf_mirror",
  "converters.pdf2md.timeout_seconds",
  "research.unpaywall_email",
  "research.semantic_scholar_api_key_env",
  "research.default_max_results",
]);

export interface SettingsUpdateOptions {
  scope?: SettingsScope;
  resetKeys?: string[];
}

const PDF2MD_PREFIX = "converters.pdf2md.";
const RESEARCH_PREFIX = "research.";

export function buildSettingsUpdateBody(
  _current: AppSettings | null | undefined,
  changes: Partial<Record<EditableSettingKey, unknown>>,
  options: SettingsUpdateOptions = {},
): Record<string, unknown> {
  const scope: SettingsScope = options.scope ?? "global";
  const body: Record<string, unknown> = {
    scope,
  };
  const pdf2mdPatch: Record<string, unknown> = {};
  const researchPatch: Record<string, unknown> = {};

  for (const [key, value] of Object.entries(changes)) {
    if (key.startsWith(PDF2MD_PREFIX)) {
      pdf2mdPatch[key.slice(PDF2MD_PREFIX.length)] = value;
    } else if (key.startsWith(RESEARCH_PREFIX)) {
      researchPatch[key.slice(RESEARCH_PREFIX.length)] = value;
    } else {
      body[key] = value;
    }
  }

  if (Object.keys(pdf2mdPatch).length > 0) {
    body.converters = { pdf2md: pdf2mdPatch };
  }
  if (Object.keys(researchPatch).length > 0) {
    body.research = researchPatch;
  }
  if (options.resetKeys && options.resetKeys.length > 0) {
    body.reset_keys = options.resetKeys;
  }
  return body;
}
