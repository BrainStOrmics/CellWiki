import { spawnSync } from "node:child_process";
import { statSync } from "node:fs";
import { delimiter, extname, isAbsolute, join } from "node:path";

export interface EditorCommand {
  command: string;
  args: string[];
}

function isFile(candidate: string): boolean {
  try {
    return statSync(candidate).isFile();
  } catch {
    return false;
  }
}

export function resolveWindowsExecutable(
  command: string,
  env: NodeJS.ProcessEnv,
): string {
  const pathExtRaw = env.PATHEXT ?? ".COM;.EXE;.BAT;.CMD";
  const extensions = pathExtRaw
    .split(";")
    .map((item) => item.trim().toLowerCase())
    .filter(Boolean);
  const hasKnownExt = extensions.includes(extname(command).toLowerCase());
  const candidatesFor = (base: string): string[] =>
    hasKnownExt ? [base] : [...extensions.map((ext) => `${base}${ext}`), base];

  if (isAbsolute(command) || command.includes("\\") || command.includes("/")) {
    for (const candidate of candidatesFor(command)) {
      if (isFile(candidate)) {
        return candidate;
      }
    }
    return command;
  }

  const pathVar = env.PATH ?? env.Path ?? "";
  for (const dir of pathVar.split(delimiter)) {
    const trimmed = dir.trim().replace(/^"(.*)"$/, "$1");
    if (!trimmed) {
      continue;
    }
    for (const candidate of candidatesFor(join(trimmed, command))) {
      if (isFile(candidate)) {
        return candidate;
      }
    }
  }
  return command;
}

function quoteCmdArgument(value: string): string {
  if (value.length === 0) {
    return '""';
  }
  const escaped = value.replace(/"/g, '""');
  return /[\s&|<>()^%!"]/.test(value) ? `"${escaped}"` : escaped;
}

export function buildEditorSpawn(
  editor: EditorCommand,
  filePath: string,
  env: NodeJS.ProcessEnv,
  platform: NodeJS.Platform = process.platform,
): {
  command: string;
  args: string[];
  windowsVerbatimArguments?: boolean;
} {
  if (platform === "win32") {
    const resolved = resolveWindowsExecutable(editor.command, env);
    if (/\.(?:cmd|bat)$/i.test(resolved)) {
      const line = [resolved, ...editor.args, filePath]
        .map(quoteCmdArgument)
        .join(" ");
      return {
        command: env.ComSpec ?? env.COMSPEC ?? "cmd.exe",
        // cmd.exe /s /c strips one outer quote pair when present.
        args: ["/d", "/s", "/c", `"${line}"`],
        windowsVerbatimArguments: true,
      };
    }
    return { command: resolved, args: [...editor.args, filePath] };
  }
  return { command: editor.command, args: [...editor.args, filePath] };
}

export function parseEditorCommand(raw: string): EditorCommand {
  const tokens: string[] = [];
  let current = "";
  let tokenStarted = false;
  let quote: '"' | "'" | null = null;

  for (let index = 0; index < raw.length; index += 1) {
    const character = raw[index]!;
    if (quote !== null) {
      if (character === quote) {
        quote = null;
        tokenStarted = true;
        continue;
      }
      if (
        character === "\\" &&
        quote === '"' &&
        (raw[index + 1] === '"' || raw[index + 1] === "\\")
      ) {
        current += raw[index + 1]!;
        tokenStarted = true;
        index += 1;
        continue;
      }
      current += character;
      tokenStarted = true;
      continue;
    }

    if (character === '"' || character === "'") {
      quote = character;
      tokenStarted = true;
      continue;
    }
    if (/\s/.test(character)) {
      if (tokenStarted) {
        tokens.push(current);
        current = "";
        tokenStarted = false;
      }
      continue;
    }
    current += character;
    tokenStarted = true;
  }

  if (quote !== null) {
    throw new Error("unterminated quote in editor command");
  }
  if (tokenStarted) {
    tokens.push(current);
  }

  const [command, ...args] = tokens;
  if (!command || !command.trim()) {
    throw new Error("editor command is empty");
  }
  return { command, args };
}

export function resolveEditorCommand(env: NodeJS.ProcessEnv): EditorCommand {
  const raw = env.VISUAL?.trim() || env.EDITOR?.trim();
  if (raw) {
    return parseEditorCommand(raw);
  }
  if (process.platform === "win32") {
    return { command: "notepad", args: [] };
  }
  throw new Error("no $VISUAL/$EDITOR configured");
}

export async function runExternalEditor(
  filePath: string,
  env: NodeJS.ProcessEnv,
): Promise<number> {
  const editor = resolveEditorCommand(env);
  const spec = buildEditorSpawn(editor, filePath, env);
  const result = spawnSync(spec.command, spec.args, {
    stdio: "inherit",
    env,
    ...(spec.windowsVerbatimArguments
      ? { windowsVerbatimArguments: true }
      : {}),
  });
  if (result.error) {
    const code = (result.error as NodeJS.ErrnoException).code;
    const suffix = code ? ` (${code})` : "";
    throw new Error(
      `failed to launch editor "${editor.command}"${suffix}: ${result.error.message}`,
    );
  }
  return result.status ?? 1;
}