import { describe, expect, it, vi } from "vitest";
import { render, fireEvent } from "@testing-library/react";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { LanguageProvider } from "../../i18n";
import { useUiStore } from "../../stores/ui-store";
import { CommandPalette } from "./CommandPalette";

describe("CommandPalette Escape dismissal", () => {
  it("closes on Escape even when focus is outside the search input and stops propagation", () => {
    useUiStore.setState({ commandPaletteOpen: true });
    const bubbleListener = vi.fn();
    window.addEventListener("keydown", bubbleListener);

    const client = new QueryClient({ defaultOptions: { queries: { retry: false } } });
    render(
      <QueryClientProvider client={client}>
        <LanguageProvider>
          <CommandPalette onOpen={vi.fn()} />
        </LanguageProvider>
      </QueryClientProvider>,
    );

    try {
      // Simulate focus having moved outside the search input (e.g. clicking the dialog footer/scrollbar).
      document.body.focus();
      fireEvent.keyDown(document.body, { key: "Escape" });

      expect(useUiStore.getState().commandPaletteOpen).toBe(false);
      expect(bubbleListener).not.toHaveBeenCalled();
    } finally {
      window.removeEventListener("keydown", bubbleListener);
      useUiStore.setState({ commandPaletteOpen: false });
    }
  });
});
