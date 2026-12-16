import { readFileSync } from "node:fs";
import { homedir } from "node:os";
import { join } from "node:path";
import { render } from "ink";

import { App, type RenderMode } from "./components/App";
import { TuiController } from "./controller";
import {
  HELP,
  VERSION,
  classicFromEnv,
  hasClassicFlag,
  hasHelpFlag,
  hasVersionFlag,
  parseKbArg,
  parseWorkspaceArg,
} from "./cli-args";

export async function main(
  argv: string[] = process.argv.slice(2),
): Promise<number> {
  if (hasHelpFlag(argv)) {
    process.stdout.write(HELP);
    return 0;
  }
  if (hasVersionFlag(argv)) {
    process.stdout.write(`${VERSION}\n`);
    return 0;
  }
  const kbName = parseKbArg(argv) ?? (process.env.CELLWIKI_KB?.trim() || null);
  let kbWorkspace: string | null = null;
  if (kbName) {
    const regPath = process.env.CELLWIKI_KB_REGISTRY || join(homedir(), ".cellwiki", "databases.json");
    try {
      const reg = JSON.parse(readFileSync(regPath, "utf8")) as {
        databases?: Record<string, { path?: string }>;
      };
      const entry = reg.databases?.[kbName];
      if (entry?.path) {
        kbWorkspace = entry.path;
      }
    } catch {
      // fall through
    }
  }
  const workspace = kbWorkspace ?? parseWorkspaceArg(argv) ?? process.cwd();
  const mode: RenderMode =
    hasClassicFlag(argv) || classicFromEnv() || !process.stdout.isTTY
      ? "classic"
      : "fullscreen";
  const controller = new TuiController(workspace);
  const app = render(<App controller={controller} mode={mode} />, {
    alternateScreen: mode === "fullscreen",
  });
  await app.waitUntilExit();
  return 0;
}

void main()
  .then((code) => {
    process.exitCode = code;
  })
  .catch((error: unknown) => {
    process.stderr.write(
      `cellwiki-tui: ${error instanceof Error ? error.message : String(error)}\n`,
    );
    process.exitCode = 1;
  });
