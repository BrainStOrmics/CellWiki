import { describe, expect, it } from "vitest";
import appShellSource from "./AppShell.tsx?raw";

describe("Diff review panel toggle and view restore", () => {
  it("captures the open page/file when opening and restores it on close", () => {
    const openStart = appShellSource.indexOf("function openDiffPanel()");
    const openEnd = appShellSource.indexOf("function closeDiffPanel()", openStart);
    const closeEnd = appShellSource.indexOf("return (", openEnd);
    expect(openStart).toBeGreaterThanOrEqual(0);
    expect(openEnd).toBeGreaterThan(openStart);
    expect(closeEnd).toBeGreaterThan(openEnd);

    const openSource = appShellSource.slice(openStart, openEnd);
    const closeSource = appShellSource.slice(openEnd, closeEnd);

    expect(openSource).toContain("diffReturnRef.current = { workspaceFile, selectedId }");
    expect(openSource).toContain("setDiffPanelOpen(true);");
    expect(openSource).toContain("setWorkspaceFile(null);");

    expect(closeSource).toContain("setDiffPanelOpen(false);");
    expect(closeSource).toContain("setWorkspaceFile(saved.workspaceFile);");
    expect(closeSource).toContain("setSelectedId(saved.selectedId);");
  });

  it("toggles from the topbar button and routes the diff close button through the same restore", () => {
    expect(appShellSource).toContain('data-testid="topbar-diff-button"');
    expect(appShellSource).not.toContain('className={diffPanelOpen ? "diff-entry active" : "diff-entry"}');
    expect(appShellSource).toContain("onClick={() => (diffPanelOpen ? closeDiffPanel() : openDiffPanel())}");
    expect(appShellSource).toContain("<DiffBrowser");
    expect(appShellSource).toContain("onExit={closeDiffPanel}");
    expect(appShellSource).toContain("onResolved={() => { void refreshWorkspaceState(); }}");
  });

  it("lets new navigation (including search rail) take over from an open diff panel instead of swallowing it", () => {
    // 工作区按 CRLF 检出，?raw 里带 \r\n；多行片段断言前先归一化。
    const source = appShellSource.replaceAll("\r\n", "\n");
    expect(source).toContain("function leaveDiffPanelForNavigation()");
    expect(source).toContain(
      "function openWorkspaceFile(entry: WorkspaceTreeEntry) {\n    if (diffPanelOpen) leaveDiffPanelForNavigation();",
    );
    expect(source).toContain(
      "async function openWikiTarget(pageId: string) {\n    if (diffPanelOpen) leaveDiffPanelForNavigation();",
    );
    expect(source).toContain(
      "if (result.page_id) {\n      if (diffPanelOpen) leaveDiffPanelForNavigation();",
    );
    expect(source).toContain(
      'if (diffPanelOpen) leaveDiffPanelForNavigation();\n                setActiveView("search");',
    );
  });

  it("guards composer draft on selection/navigation, resets session model across threads/KBs, and enforces narrow drawer mutual exclusion", () => {
    expect(appShellSource).toContain('data-testid="composer-pending-diff-banner"');
    expect(appShellSource).toContain("function openAgentForSelection(");
    expect(appShellSource).toContain("if (presetPrompt && !draftRef.current.trim())");
    expect(appShellSource).toContain("useUiStore.getState().setSelectedModel(null);");
    expect(appShellSource).toContain('data-testid="narrow-drawer-backdrop"');
  });
});
