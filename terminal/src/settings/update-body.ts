import type { AppSettings, SettingsScope } from "../api/types";

export const EDITABLE_SETTING_KEYS = [
  "log_level",
  "app_language",
  "agent_context_max_tokens",
  "auto_accept_pending_diffs",
  "agent_memory_enabled",
  "ui_theme",
  "ui_editor",
] as const;

export type EditableSettingKey = (typeof EDITABLE_SETTING_KEYS)[number];

export const GLOBAL_ONLY_SETTING_KEYS = new Set<EditableSettingKey>([
  "app_language",
  "ui_theme",
  "ui_editor",
]);

export interface SettingsUpdateOptions {
  scope?: SettingsScope;
  resetKeys?: string[];
}

export function buildSettingsUpdateBody(
  _current: AppSettings | null | undefined,
  changes: Partial<Record<EditableSettingKey, unknown>>,
  options: SettingsUpdateOptions = {},
): Record<string, unknown> {
  const scope: SettingsScope = options.scope ?? "global";
  const body: Record<string, unknown> = {
    scope,
    ...changes,
  };
  if (options.resetKeys && options.resetKeys.length > 0) {
    body.reset_keys = options.resetKeys;
  }
  return body;
}
