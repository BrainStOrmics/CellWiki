import { Box, Text, useInput } from "ink";

import type { TuiController, TuiState } from "../controller";
import { parseDiffFiles } from "../render/diff";
import { displayWidth, truncateToWidth } from "../render/text";
import type { TerminalSize } from "../render/use-terminal-size";
import type { Theme } from "../theme/themes";

export interface DiffViewerProps {
  controller: TuiController;
  state: TuiState;
  size: TerminalSize;
  fullscreen: boolean;
  theme: Theme;
}

export function DiffViewer({
  controller,
  state,
  size,
  fullscreen,
  theme,
}: DiffViewerProps) {
  const picker = state.picker;
  const files = picker?.kind === "diff" ? parseDiffFiles(picker.patch) : [];
  const fileIndex =
    picker?.kind === "diff" && files.length > 0
      ? Math.min(picker.fileIndex, files.length - 1)
      : 0;
  const file = files[fileIndex];
  const totalAdded = files.reduce((total, item) => total + item.added, 0);
  const totalRemoved = files.reduce((total, item) => total + item.removed, 0);
  const width = Math.max(1, size.columns);
  const rows = Math.max(
    5,
    fullscreen ? size.rows : Math.min(size.rows, 20),
  );
  const viewportRows = Math.max(1, rows - 4);
  const maxOffset = Math.max(0, (file?.lines.length ?? 0) - viewportRows);
  const scrollOffset =
    picker?.kind === "diff"
      ? Math.min(Math.max(0, picker.scrollOffset), maxOffset)
      : 0;
  const visibleLines = (file?.lines ?? []).slice(
    scrollOffset,
    scrollOffset + viewportRows,
  );
  const pageSize = viewportRows;
  const rangeStart = visibleLines.length > 0 ? scrollOffset + 1 : 0;
  const rangeEnd = visibleLines.length > 0 ? scrollOffset + visibleLines.length : 0;
  const padding = Math.max(0, viewportRows - visibleLines.length);

  useInput(
    (input, key) => {
      if (picker?.kind !== "diff") {
        return;
      }
      if (key.leftArrow || input === "[") {
        controller.moveDiffFile(-1);
      } else if (key.rightArrow || input === "]" || key.tab) {
        controller.moveDiffFile(1);
      } else if (key.upArrow) {
        controller.scrollDiffViewer(-1);
      } else if (key.downArrow) {
        controller.scrollDiffViewer(1, maxOffset);
      } else if (key.pageUp) {
        controller.scrollDiffViewer(-pageSize);
      } else if (key.pageDown) {
        controller.scrollDiffViewer(pageSize, maxOffset);
      } else if (input === "1" || input === "2") {
        void controller.submit(input);
      } else if (key.escape || input === "q") {
        controller.closePicker();
      }
    },
    { isActive: picker?.kind === "diff" },
  );

  if (picker?.kind !== "diff") {
    return null;
  }

  const title = picker.title ? ` - ${picker.title}` : "";
  const fileLabels = files.map((item, index) =>
    fileLabel(item, index === fileIndex),
  );
  const visibleFiles = visibleFileLabels(fileLabels, fileIndex, width);

  return (
    <Box flexDirection="column" height={rows} overflow="hidden">
      <Text bold color={theme.tokens.claude}>
        {truncateToWidth(
          `Diff ${picker.diffId}${title} - ${files.length} files - +${totalAdded} -${totalRemoved}`,
          width,
        )}
      </Text>
      <Box height={1} flexShrink={0} overflow="hidden">
        {files.length === 0 ? (
          <Text color={theme.tokens.inactive}>(empty patch)</Text>
        ) : (
          <Text>
            {visibleFiles.start > 0
              ? `[+${visibleFiles.start}] `
              : ""}
            {visibleFiles.indices.map((index) => (
              <Text
                key={`${files[index]?.path ?? "file"}-${index}`}
                color={
                  index === fileIndex
                    ? theme.tokens.suggestion
                    : theme.tokens.inactive
                }
              >
                {fileLabels[index]}
                {index < visibleFiles.end - 1 ? "   " : ""}
              </Text>
            ))}
            {visibleFiles.end < files.length
              ? ` [+${files.length - visibleFiles.end}]`
              : ""}
          </Text>
        )}
      </Box>
      <Box
        flexDirection="column"
        height={viewportRows}
        flexShrink={0}
        overflow="hidden"
      >
        {visibleLines.map((line, index) => (
          <Text
            key={`${scrollOffset + index}-${line}`}
            color={diffColor(line, theme)}
            dimColor={diffMeta(line)}
          >
            {truncateToWidth(line, width)}
          </Text>
        ))}
        {Array.from({ length: padding }, (_, index) => (
          <Text key={`padding-${index}`}> </Text>
        ))}
      </Box>
      <Text color={theme.tokens.inactive}>
        {truncateToWidth(
          `lines ${rangeStart}-${rangeEnd} of ${file?.lines.length ?? 0}`,
          width,
        )}
      </Text>
      <Text bold>
        {truncateToWidth(
          "←/→ or Tab switch file · ↑/↓/PgUp/PgDn scroll · 1 accept · 2 reject · Esc close",
          width,
        )}
      </Text>
    </Box>
  );
}

function fileLabel(
  file: ReturnType<typeof parseDiffFiles>[number],
  selected: boolean,
): string {
  const marker = selected ? "❯ " : "  ";
  const scaffold = file.isScaffold ? " [scaffold]" : "";
  return `${marker}${file.path} +${file.added}/-${file.removed}${scaffold}`;
}

function visibleFileLabels(
  labels: string[],
  selectedIndex: number,
  width: number,
): { start: number; end: number; indices: number[] } {
  if (labels.length === 0) {
    return { start: 0, end: 0, indices: [] };
  }
  const index = Math.min(selectedIndex, labels.length - 1);
  let start = index;
  let end = index + 1;
  let used = displayWidth(labels[index] ?? "");

  while (start > 0 || end < labels.length) {
    let expanded = false;
    const previous = labels[start - 1];
    if (
      previous !== undefined &&
      used + displayWidth(previous) + 3 <= width
    ) {
      start -= 1;
      used += displayWidth(previous) + 3;
      expanded = true;
    }
    const next = labels[end];
    if (next !== undefined && used + displayWidth(next) + 3 <= width) {
      end += 1;
      used += displayWidth(next) + 3;
      expanded = true;
    }
    if (!expanded) {
      break;
    }
  }

  return {
    start,
    end,
    indices: Array.from({ length: end - start }, (_, offset) => start + offset),
  };
}

function diffColor(line: string, theme: Theme): string | undefined {
  if (line.startsWith("+") && !line.startsWith("+++")) {
    return theme.tokens.diffAdded;
  }
  if (line.startsWith("-") && !line.startsWith("---")) {
    return theme.tokens.diffRemoved;
  }
  return undefined;
}

function diffMeta(line: string): boolean {
  return (
    line.startsWith("@@") ||
    line.startsWith("diff --git") ||
    line.startsWith("index ") ||
    line.startsWith("---") ||
    line.startsWith("+++") ||
    line.startsWith("\\")
  );
}
