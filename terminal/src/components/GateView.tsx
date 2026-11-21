import { Box, Text, useInput } from "ink";
import { useState } from "react";

import type { Gate } from "../controller";
import { redactSecrets } from "../redact";
import { parseDiffFiles } from "../render/diff";
import { truncateToWidth } from "../render/text";
import type { Theme } from "../theme/themes";

export interface GateViewProps {
  gate: Gate;
  width?: number;
  previewLines?: number;
  maxOptions?: number;
  marginTop?: number;
  allowSelect?: boolean;
  onSelect?: (index: number) => void;
  theme: Theme;
}

export function GateView({
  gate,
  width = 80,
  previewLines = 24,
  maxOptions = Number.MAX_SAFE_INTEGER,
  marginTop = 1,
  allowSelect = true,
  onSelect,
  theme,
}: GateViewProps) {
  const options = gate.kind === "question" ? gate.question.options ?? [] : [];
  const [cursor, setCursor] = useState(0);
  const activeCursor =
    options.length > 0 ? Math.min(cursor, options.length - 1) : 0;

  useInput(
    (_input, key) => {
      if (options.length === 0) {
        return;
      }
      if (key.upArrow) {
        setCursor((value) => (value - 1 + options.length) % options.length);
      } else if (key.downArrow) {
        setCursor((value) => (value + 1) % options.length);
      } else if (key.return && allowSelect) {
        onSelect?.(activeCursor);
      }
    },
    { isActive: gate.kind === "question" && options.length > 0 },
  );

  if (gate.kind === "question") {
    const shown = options.slice(0, Math.max(0, maxOptions));
    const hidden = options.length - shown.length;
    return (
      <Box flexDirection="column" marginTop={marginTop}>
        <Text bold color={theme.tokens.claude}>
          CellWiki needs your decision
        </Text>
        <Text>{truncateToWidth(gate.question.question ?? "", width)}</Text>
        {shown.map((option, index) => (
          <Text
            key={`${index}-${option.label ?? "option"}`}
            color={
              index === activeCursor
                ? theme.tokens.suggestion
                : option.recommended
                  ? theme.tokens.claude
                  : undefined
            }
          >
            {truncateToWidth(
              `${index === activeCursor ? "❯" : " "} ${index + 1}. ${
                option.label ?? ""
              }${
                option.description ? ` — ${option.description}` : ""
              }`,
              width,
            )}
          </Text>
        ))}
        {hidden > 0 ? (
          <Text color={theme.tokens.inactive}>
            {`… ${hidden} more options`}
          </Text>
        ) : null}
        <Text color={theme.tokens.inactive}>
          ↑/↓ choose · Enter select · or type an answer · Esc skips
        </Text>
      </Box>
    );
  }

  const safePatch = redactSecrets(gate.patch);
  const lines = safePatch.split("\n");
  const blocks = parseDiffFiles(safePatch);
  const scaffoldBlocks = blocks.filter((block) => block.isScaffold);
  const contentBlocks = blocks.filter((block) => !block.isScaffold);
  const orderedLines = blocks.length
    ? contentBlocks.flatMap((block) => block.lines)
    : lines;
  const preview = orderedLines.slice(0, Math.max(0, previewLines));
  const files = blocks.map((block) => block.path);
  const added = blocks.reduce((total, block) => total + block.added, 0);
  const removed = blocks.reduce((total, block) => total + block.removed, 0);
  const scaffoldNote =
    scaffoldBlocks.length > 0
      ? ` · scaffold ${scaffoldBlocks.length} file${
          scaffoldBlocks.length === 1 ? "" : "s"
        } hidden from preview`
      : "";
  return (
    <Box flexDirection="column" marginTop={marginTop}>
      <Text bold color={theme.tokens.claude}>
        Pending diff {gate.diffId}
      </Text>
      {files.length > 0 ? (
        <Text color={theme.tokens.inactive}>
          {truncateToWidth(
            `files: ${files.slice(0, 6).join(", ")}${
              files.length > 6 ? ` … (+${files.length - 6})` : ""
            }${scaffoldNote}`,
            width,
          )}
        </Text>
      ) : null}
      <Text color={theme.tokens.inactive}>
        changes: +{added} -{removed}
      </Text>
      {preview.map((line, index) => (
        <Text
          key={`${index}-${line}`}
          color={diffColor(line, theme)}
          dimColor={diffMeta(line)}
        >
          {truncateToWidth(line, width)}
        </Text>
      ))}
      {lines.length > preview.length ? (
        <Text color={theme.tokens.inactive}>
          … {lines.length - preview.length} more lines — press 3 to view full diff
        </Text>
      ) : null}
      <Text bold>1 accept · 2 reject · 3 view full diff · Esc later</Text>
    </Box>
  );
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
    line.startsWith("+++")
  );
}
