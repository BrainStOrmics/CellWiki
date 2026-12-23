import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { LanguageProvider } from "../../i18n";
import { getText, postJson } from "../../lib/product-api";
import { WorkspaceFileViewer } from "./WorkspaceFileViewer";

vi.mock("../../lib/product-api", () => ({
  getText: vi.fn(),
  postJson: vi.fn(),
}));

afterEach(() => {
  cleanup();
  vi.clearAllMocks();
});

const ENTRY = {
  name: "microglia.md",
  path: "wiki/cell_identities/microglia.md",
  kind: "file" as const,
  type: "md" as const,
  size: 120,
};

describe("WorkspaceFileViewer", () => {
  it("stays in preview mode and preserves the submitted notice after parent refresh", async () => {
    vi.mocked(getText).mockResolvedValue("# Microglia\n\nOriginal");
    vi.mocked(postJson).mockResolvedValue({ pending_diff_id: "diff_1" });

    const { rerender } = render(
      <LanguageProvider initialLanguage="zh-CN">
        <WorkspaceFileViewer entry={ENTRY} refreshSignal={0} initialEditing={true} />
      </LanguageProvider>,
    );

    const textarea = await screen.findByRole("textbox");
    fireEvent.change(textarea, { target: { value: "# Microglia\n\nEdited" } });
    fireEvent.click(screen.getByRole("button", { name: /保存并提交审批/ }));

    await waitFor(() => expect(screen.getByText(/已提交审批 \(diff_1\)/)).toBeTruthy());
    expect(screen.queryByRole("textbox")).toBeNull();

    // 父组件刷新 workspace 后不应跳回编辑态，也不应吞掉成功提示
    rerender(
      <LanguageProvider initialLanguage="zh-CN">
        <WorkspaceFileViewer entry={ENTRY} refreshSignal={1} initialEditing={false} />
      </LanguageProvider>,
    );

    await waitFor(() => expect(vi.mocked(getText)).toHaveBeenCalledTimes(2));
    expect(screen.queryByRole("textbox")).toBeNull();
    expect(screen.getByText(/已提交审批 \(diff_1\)/)).toBeTruthy();
  });

  it("asks for inline confirmation before discarding unsaved edits", async () => {
    vi.mocked(getText).mockResolvedValue("# Microglia\n\nOriginal");
    const onCancel = vi.fn();

    render(
      <LanguageProvider initialLanguage="zh-CN">
        <WorkspaceFileViewer entry={ENTRY} initialEditing={true} onCancelEdit={onCancel} />
      </LanguageProvider>,
    );

    const textarea = await screen.findByRole("textbox");
    fireEvent.change(textarea, { target: { value: "# Microglia\n\nUnsaved" } });
    fireEvent.click(screen.getByRole("button", { name: /取消/ }));

    expect(onCancel).not.toHaveBeenCalled();
    expect(screen.getByText(/有未保存的修改/)).toBeTruthy();

    fireEvent.click(screen.getByRole("button", { name: /放弃修改/ }));
    expect(onCancel).toHaveBeenCalledTimes(1);
  });
});
