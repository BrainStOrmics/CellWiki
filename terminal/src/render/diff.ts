export interface DiffFileBlock {
  path: string;
  added: number;
  removed: number;
  isScaffold: boolean;
  lines: string[];
}

const SCAFFOLD_FILES = new Set([
  ".gitignore",
  "audit_report.md",
  "log.md",
  "overview.md",
  "statistics.md",
]);

export function parseDiffFiles(patch: string): DiffFileBlock[] {
  const sourceLines = patch.split(/\r?\n/);
  const blocks: DiffFileBlock[] = [];
  let current: DiffFileBlock | null = null;

  for (const line of sourceLines) {
    if (line.startsWith("diff --git ")) {
      current = createBlock(parseDiffPath(line));
      blocks.push(current);
      current.lines.push(line);
      continue;
    }
    if (!current) {
      continue;
    }
    current.lines.push(line);
    if (isAddedLine(line)) {
      current.added += 1;
    } else if (isRemovedLine(line)) {
      current.removed += 1;
    }
  }

  if (blocks.length === 0) {
    if (!patch.trim()) {
      return [];
    }
    const fallback = createBlock("(patch)");
    fallback.lines = sourceLines;
    fallback.added = sourceLines.filter(isAddedLine).length;
    fallback.removed = sourceLines.filter(isRemovedLine).length;
    blocks.push(fallback);
  }

  return [
    ...blocks.filter((block) => !block.isScaffold),
    ...blocks.filter((block) => block.isScaffold),
  ];
}

function createBlock(path: string): DiffFileBlock {
  return {
    path,
    added: 0,
    removed: 0,
    isScaffold: SCAFFOLD_FILES.has(path),
    lines: [],
  };
}

function parseDiffPath(line: string): string {
  const match = /^diff --git a\/(.+) b\/(.+)$/.exec(line);
  if (match?.[2]) {
    return match[2];
  }
  const raw = line.split(" ")[3] ?? "(patch)";
  return raw.startsWith("b/") ? raw.slice(2) : raw;
}

function isAddedLine(line: string): boolean {
  return line.startsWith("+") && !line.startsWith("+++");
}

function isRemovedLine(line: string): boolean {
  return line.startsWith("-") && !line.startsWith("---");
}
