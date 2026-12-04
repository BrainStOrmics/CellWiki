import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { homedir } from "node:os";
import { dirname, join } from "node:path";

import { DEFAULT_THEME_ID } from "./themes";

export interface ThemeStore {
  load(): string | null;
  save(themeId: string): void;
}

export function defaultConfigDir(
  env: NodeJS.ProcessEnv = process.env,
): string {
  const configured = (env.CELLWIKI_CONFIG_DIR ?? "").trim();
  if (configured) {
    return configured;
  }
  return join(homedir(), ".cellwiki");
}

export function defaultThemeConfigPath(
  env: NodeJS.ProcessEnv = process.env,
): string {
  return join(defaultConfigDir(env), "settings.json");
}

function readThemeFromFile(filePath: string): string | null {
  try {
    const payload = JSON.parse(readFileSync(filePath, "utf8")) as {
      ui?: { theme?: unknown };
      theme?: unknown;
    };
    const nested = payload.ui?.theme;
    if (typeof nested === "string" && nested.trim()) {
      return nested.trim();
    }
    if (typeof payload.theme === "string" && payload.theme.trim()) {
      return payload.theme.trim();
    }
    return null;
  } catch {
    return null;
  }
}

export function createThemeStore(
  filePath: string = defaultThemeConfigPath(),
): ThemeStore {
  return {
    load(): string | null {
      const primary = readThemeFromFile(filePath);
      if (primary) {
        return primary;
      }
      // One-way read fallback for legacy ~/.cellwiki/tui.json when settings.json does not exist yet.
      if (!existsSync(filePath) && filePath.endsWith("settings.json")) {
        const legacyPath = join(dirname(filePath), "tui.json");
        return readThemeFromFile(legacyPath);
      }
      return null;
    },
    save(themeId: string): void {
      try {
        mkdirSync(dirname(filePath), { recursive: true });
        let document: Record<string, unknown> = {};
        if (existsSync(filePath)) {
          try {
            const parsed = JSON.parse(readFileSync(filePath, "utf8"));
            if (parsed && typeof parsed === "object" && !Array.isArray(parsed)) {
              document = parsed as Record<string, unknown>;
            }
          } catch {
            document = {};
          }
        }
        const existingUi =
          document.ui &&
          typeof document.ui === "object" &&
          !Array.isArray(document.ui)
            ? (document.ui as Record<string, unknown>)
            : {};
        const next: Record<string, unknown> = {
          schemaVersion:
            typeof document.schemaVersion === "number"
              ? document.schemaVersion
              : 1,
          ...document,
          ui: {
            ...existingUi,
            theme: themeId,
          },
        };
        writeFileSync(filePath, `${JSON.stringify(next, null, 2)}\n`, "utf8");
      } catch {
        // Persisting the theme is best effort.
      }
    },
  };
}

export function initialThemeId(
  store: ThemeStore,
  env: NodeJS.ProcessEnv = process.env,
): string {
  const fromEnv = (env.CELLWIKI_TUI_THEME ?? "").trim();
  if (fromEnv) {
    return fromEnv;
  }
  return store.load() ?? DEFAULT_THEME_ID;
}
