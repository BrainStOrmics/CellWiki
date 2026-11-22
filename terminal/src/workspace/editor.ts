import { spawnSync } from "node:child_process";

export interface EditorCommand {
  command: string;
  args: string[];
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
  try {
    const editor = resolveEditorCommand(env);
    const result = spawnSync(editor.command, [...editor.args, filePath], {
      stdio: "inherit",
      env,
    });
    if (result.error) {
      return 1;
    }
    return result.status ?? 1;
  } catch {
    return 1;
  }
}