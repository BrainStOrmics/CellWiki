import { Box, Text, useInput } from "ink";

import {
  DEFAULT_CONTEXT_MAX_TOKEN_PRESETS,
  formatContextPresetLabel,
  type TuiController,
  type TuiState,
} from "../controller";
import { truncateToWidth } from "../render/text";
import type { TerminalSize } from "../render/use-terminal-size";

export interface ContextPresetPickerProps {
  controller: TuiController;
  state: TuiState;
  size: TerminalSize;
  fullscreen: boolean;
}

export function ContextPresetPicker({
  controller,
  state,
  size,
  fullscreen,
}: ContextPresetPickerProps) {
  const picker = state.picker;
  const presets = state.settings?.agent_context_max_token_presets?.length
    ? state.settings.agent_context_max_token_presets
    : DEFAULT_CONTEXT_MAX_TOKEN_PRESETS;
  const current = state.settings?.agent_context_max_tokens ?? null;

  useInput((_input, key) => {
    if (!picker || picker.kind !== "context-preset") {
      return;
    }
    if (key.escape) {
      controller.closePicker();
      return;
    }
    if (key.return) {
      void controller.confirmPicker();
      return;
    }
    if (key.upArrow) {
      controller.movePicker(-1);
      return;
    }
    if (key.downArrow) {
      controller.movePicker(1);
      return;
    }
  });

  if (!picker || picker.kind !== "context-preset") {
    return null;
  }

  const rows = fullscreen ? size.rows : Math.min(size.rows, 20);
  const width = size.columns;
  const index = Math.min(picker.index, Math.max(0, presets.length - 1));

  return (
    <Box flexDirection="column" height={fullscreen ? rows : undefined}>
      <Text bold color={state.theme.tokens.claude}>
        Context window
      </Text>
      {presets.map((value, itemIndex) => {
        const selected = itemIndex === index;
        const label = formatContextPresetLabel(value);
        return (
          <Text
            key={value}
            color={selected ? state.theme.tokens.suggestion : undefined}
          >
            {truncateToWidth(
              `${selected ? "\u276f" : "  "}${label} (${value} tokens)${
                value === current ? " (current)" : ""
              }`,
              width,
            )}
          </Text>
        );
      })}
      <Text color={state.theme.tokens.inactive}>
        {truncateToWidth(
          "\u2191/\u2193 choose \u00b7 Enter apply \u00b7 Esc cancel",
          width,
        )}
      </Text>
    </Box>
  );
}
